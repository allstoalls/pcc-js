# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed = False
def fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed(state, local_t2p_l31_c45a39a612_0):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed"
    global _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.get()
                local_t2p_l32_adacdc6612_2 = value_2
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l32_adacdc6612_2
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke():
                        return unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04(state, capture0, capture1)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                        value_14 = _Cell(value_13)
                        return value_8(value_11, value_14)
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04), (state, capture0, capture1,))
                value_15 = _roots.keep(value_8(value_5, value_7))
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

_linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1 = False
def fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, local_t2p_l33_2273933e52_0):
    "Generated function: fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1"
    global _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                local_t2p_l34_ff37ecc8ca_2 = value_2
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l33_2273933e52_0.get()
                state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.value = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l34_ff37ecc8ca_2
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf = False
def fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, local_t2p_l69_b7c6e616fa_0):
    "Generated function: fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf"
    global _linked_fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l69_b7c6e616fa_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l69_b7c6e616fa_0, _leaf_result))

def fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, local_t2p_l339_697156627f_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0"
    with state._heap.frame(state, (local_t2p_l339_697156627f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l339_697156627f_0.get()
                value_3 = len(value_2)
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                local_t2p_l340_8671252379_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l340_8671252379_5
                value_8 = value_7 == 0.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l340_8671252379_5
                    value_11 = value_10 > 10.0
                    value_9 = value_11
                if value_9:
                    try:
                        value_12 = -(1.0)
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
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l339_697156627f_0.get()
                        value_14 = value_13.encode('utf-16-le')
                        def value_15(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_16 = value_15(value_14)
                        local_t2p_l341_e05c5baa67_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l341_e05c5baa67_16)
                    value_19 = value_18
                local_t2p_l342_b343c6b969_19 = value_19
                _roots.scopes[-1].append(local_t2p_l342_b343c6b969_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l342_b343c6b969_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = local_t2p_l340_8671252379_5
                value_27 = value_25 != value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l340_8671252379_5
                    value_30 = value_29 > 1.0
                    value_31 = value_30
                    if value_30:
                        value_32 = local_t2p_l342_b343c6b969_19
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = 0.0
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_36 = value_33.cells[value_35].get()
                        value_37 = value_36 == 48.0
                        value_31 = value_37
                    value_28 = value_31
                if value_28:
                    try:
                        value_38 = -(1.0)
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
            try:
                local_t2p_l343_a5205c3b57_38 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l344_14dfc5db96_39 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_41 = local_t2p_l344_14dfc5db96_39
                            value_42 = local_t2p_l340_8671252379_5
                            value_43 = value_41 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l342_b343c6b969_19
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l344_14dfc5db96_39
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
                                value_51 = value_50 - 48.0
                                local_t2p_l345_3f7dd99a61_51 = value_51
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l345_3f7dd99a61_51
                                value_54 = value_53 < 0.0
                                value_55 = value_54
                                if not value_54:
                                    value_56 = local_t2p_l345_3f7dd99a61_51
                                    value_57 = value_56 > 9.0
                                    value_55 = value_57
                                if value_55:
                                    try:
                                        value_58 = -(1.0)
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
                            try:
                                value_59 = local_t2p_l343_a5205c3b57_38
                                value_60 = value_59 * 10.0
                                value_61 = local_t2p_l345_3f7dd99a61_51
                                value_62 = value_60 + value_61
                                local_t2p_l343_a5205c3b57_38 = value_62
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
                                value_63 = local_t2p_l344_14dfc5db96_39
                                value_64 = value_63 + 1.0
                                local_t2p_l344_14dfc5db96_39 = value_64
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
                value_65 = local_t2p_l343_a5205c3b57_38
                value_66 = value_65 < 4294967295.0
                if value_66:
                    value_68 = local_t2p_l343_a5205c3b57_38
                    value_67 = value_68
                else:
                    value_69 = -(1.0)
                    value_67 = value_69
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

_linked_fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb = False
def fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb(state, local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1):
    "Generated function: fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb"
    global _linked_fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb = True
    with state._heap.frame(state, (local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l356_bd67c8ae33_1.get()
                value_4 = value_3 >= 0.0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l355_f589554cb5_0.get()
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
                        value_10 = local_t2p_l355_f589554cb5_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l356_bd67c8ae33_1.get()
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_wideRead_53708____b133122118(state, value_11, value_13)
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
                value_17 = local_t2p_l356_bd67c8ae33_1.get()
                value_18 = value_17 < 0.0
                if value_18:
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_20)
                    state._heap.poll()
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l355_f589554cb5_0.get()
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
                    value_27 = local_t2p_l355_f589554cb5_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                    value_30 = local_t2p_l356_bd67c8ae33_1.get()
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

def fn_t2p_rt_core_ts_speciesThis_66874____2022d6508f(state, local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1):
    "Generated function: fn_t2p_rt_core_ts_speciesThis_66874____2022d6508f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l494_ab787e6efb_0.get()
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_noScopeCompiler_76219____4cb1dcae92 = False
def fn_t2p_rt_core_ts_noScopeCompiler_76219____4cb1dcae92(state, local_t2p_l583_86a49d153c_0, local_t2p_l584_57f02854f9_1):
    "Generated function: fn_t2p_rt_core_ts_noScopeCompiler_76219____4cb1dcae92"
    global _linked_fn_t2p_rt_core_ts_noScopeCompiler_76219____4cb1dcae92, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_noScopeCompiler_76219____4cb1dcae92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_noScopeCompiler_76219____4cb1dcae92 = True
    with state._heap.frame(state, (local_t2p_l583_86a49d153c_0, local_t2p_l584_57f02854f9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9 = False
def fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9(state):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_ecd617f17c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68(state)
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(value_4)
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell("AsyncFunction")
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(8, [value_6])
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = value_9
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_10,))
                            _stmt_stack[-1].append(value_11)
                            local_t2p_l604_5c73495b6a_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l604_5c73495b6a_11
                            if value_13.tag != 7:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("AsyncFunction")
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(1.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_15, value_16, value_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l604_5c73495b6a_11
                            if value_19.tag != 7:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("prototype")
                            _stmt_stack[-1].append(value_22)
                            value_23 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = value_23
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_24,))
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_21, value_22, value_26, value_27, value_28, value_29)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_31 = local_t2p_l604_5c73495b6a_11
                            state.global_t2p_rt_core_ts_asyncFunctionConstructorC_ecd617f17c.value = value_31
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
                value_32 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_ecd617f17c.get()
                _roots.operands[0].append(value_32)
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

_linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780 = False
def fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780(state, local_t2p_l619_1075a75d17_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780"
    global _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780, unit_232313f05355, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_ca44c81780 = True
    with state._heap.frame(state, (local_t2p_l619_1075a75d17_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_generatorFunctionPrototyp_d26051c922(state, value_2)
                _stmt_stack[-1].append(value_3)
                local_t2p_l620_e3a4465859_3 = value_3
                _roots.scopes[-1].append(local_t2p_l620_e3a4465859_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l620_e3a4465859_3
                value_6 = value_5.tag
                value_7 = value_6 == 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l620_e3a4465859_3
                        if value_8.tag != 7:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("prototype")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l619_1075a75d17_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_10, value_11, value_13, value_14, value_15, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde = False
def fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde(state, local_t2p_l643_9b82357b6d_0, local_t2p_l644_1fb6468999_1):
    "Generated function: fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde"
    global _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_ed68a2bfde = True
    with state._heap.frame(state, (local_t2p_l643_9b82357b6d_0, local_t2p_l644_1fb6468999_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l643_9b82357b6d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l644_1fb6468999_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da = False
def fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da(state, local_t2p_l673_c96414d41c_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da"
    global _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da = True
    with state._heap.frame(state, (local_t2p_l673_c96414d41c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l673_c96414d41c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l673_c96414d41c_0.get()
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
                    value_11 = value_10 != 1
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l673_c96414d41c_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 7:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("prototype")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_14, value_15)
                        local_t2p_l674_d1ce2788bf_16 = value_16
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l674_d1ce2788bf_16
                        value_19 = value_18 >= 0.0
                        if value_19:
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l673_c96414d41c_0.get()
                                    if value_20.tag != 7:
                                        raise PortableFault(1, None)
                                    value_21 = value_20._read(0)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l674_d1ce2788bf_16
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
                                    local_t2p_l675_4094721b58_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l675_4094721b58_28)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l675_4094721b58_28
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                                    value_33 = not (value_32)
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l675_4094721b58_28
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = (value_36._fields[7].get() if value_36._addressed & (1 << 7) else value_36._fields[7])
                                        value_38 = not (value_37)
                                        value_34 = value_38
                                    value_39 = value_34
                                    if value_34:
                                        value_40 = local_t2p_l675_4094721b58_28
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                                        value_43 = not (value_42)
                                        value_39 = value_43
                                    value_44 = value_39
                                    if value_39:
                                        value_45 = local_t2p_l675_4094721b58_28
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[8].get() if value_46._addressed & (1 << 8) else value_46._fields[8])
                                        value_48 = value_47 == ""
                                        value_44 = value_48
                                    value_49 = value_44
                                    if value_44:
                                        value_50 = local_t2p_l675_4094721b58_28
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = value_52.tag
                                        value_54 = value_53 == 7
                                        value_49 = value_54
                                    if value_49:
                                        def value_55():
                                            nonlocal local_t2p_l674_d1ce2788bf_16
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_55()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_56 = _Cell("t2p: derived construction needs an immutable own newTarget prototype until delayed allocation is admitted")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470 = False
def fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470"
    global _linked_fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470 = True
    with state._heap.frame(state, (local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l870_1c97df3b8c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l871_93477ab4a2_1.get()
                value_6 = value_5
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_4, value_8)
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

def fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87(state, local_t2p_l874_6b05b47c9c_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l874_6b05b47c9c_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            value_5 = "Symbol(" + value_4
            value_6 = value_5 + ")"
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l874_6b05b47c9c_0, _leaf_result))

def fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6(state, local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6"
    with state._heap.frame(state, (local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                if value_5:
                    try:
                        value_6 = local_t2p_l877_419d30831f_1.get()
                        value_7 = value_6.tag
                        value_8 = value_7 == 0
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
                value_9 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 == 1
                if value_11:
                    try:
                        value_12 = local_t2p_l877_419d30831f_1.get()
                        value_13 = value_12.tag
                        value_14 = value_13 == 1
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
                value_15 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = value_15.tag
                value_17 = value_16 == 2
                if value_17:
                    try:
                        value_18 = local_t2p_l877_419d30831f_1.get()
                        value_19 = value_18.tag
                        value_20 = value_19 == 2
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l876_47a0f54ff9_0.get()
                            if value_22.tag != 2:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            value_24 = local_t2p_l877_419d30831f_1.get()
                            if value_24.tag != 2:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = value_23 == value_25
                            value_21 = value_26
                        return value_21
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
                value_27 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = value_27.tag
                value_29 = value_28 == 3
                if value_29:
                    try:
                        value_30 = local_t2p_l877_419d30831f_1.get()
                        value_31 = value_30.tag
                        value_32 = value_31 == 3
                        value_33 = value_32
                        if value_32:
                            value_34 = local_t2p_l876_47a0f54ff9_0.get()
                            if value_34.tag != 3:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            value_36 = local_t2p_l877_419d30831f_1.get()
                            if value_36.tag != 3:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            value_38 = value_35 == value_37
                            value_33 = value_38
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
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = value_39.tag
                value_41 = value_40 == 5
                if value_41:
                    try:
                        value_42 = local_t2p_l877_419d30831f_1.get()
                        value_43 = value_42.tag
                        value_44 = value_43 == 5
                        value_45 = value_44
                        if value_44:
                            value_46 = local_t2p_l876_47a0f54ff9_0.get()
                            if value_46.tag != 5:
                                raise PortableFault(1, None)
                            value_47 = value_46._read(0)
                            value_48 = local_t2p_l877_419d30831f_1.get()
                            if value_48.tag != 5:
                                raise PortableFault(1, None)
                            value_49 = value_48._read(0)
                            value_50 = value_47 == value_49
                            value_45 = value_50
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
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = value_51.tag
                value_53 = value_52 == 4
                if value_53:
                    try:
                        value_54 = local_t2p_l877_419d30831f_1.get()
                        value_55 = value_54.tag
                        value_56 = value_55 == 4
                        value_57 = value_56
                        if value_56:
                            value_58 = local_t2p_l876_47a0f54ff9_0.get()
                            if value_58.tag != 4:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            value_60 = local_t2p_l877_419d30831f_1.get()
                            if value_60.tag != 4:
                                raise PortableFault(1, None)
                            value_61 = value_60._read(0)
                            value_62 = value_59 == value_61
                            value_57 = value_62
                        return value_57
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
                value_63 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = value_63.tag
                value_65 = value_64 == 6
                if value_65:
                    try:
                        value_66 = local_t2p_l877_419d30831f_1.get()
                        value_67 = value_66.tag
                        value_68 = value_67 == 6
                        value_69 = value_68
                        if value_68:
                            value_70 = local_t2p_l876_47a0f54ff9_0.get()
                            if value_70.tag != 6:
                                raise PortableFault(1, None)
                            value_71 = value_70._read(0)
                            value_72 = local_t2p_l877_419d30831f_1.get()
                            if value_72.tag != 6:
                                raise PortableFault(1, None)
                            value_73 = value_72._read(0)
                            value_74 = _reference_identity(value_71) == _reference_identity(value_73)
                            value_69 = value_74
                        return value_69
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
                value_75 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_75)
                value_76 = value_75.tag
                value_77 = value_76 == 8
                if value_77:
                    try:
                        value_78 = local_t2p_l877_419d30831f_1.get()
                        value_79 = value_78.tag
                        value_80 = value_79 == 8
                        value_81 = value_80
                        if value_80:
                            value_82 = local_t2p_l876_47a0f54ff9_0.get()
                            if value_82.tag != 8:
                                raise PortableFault(1, None)
                            value_83 = value_82._read(0)
                            value_84 = local_t2p_l877_419d30831f_1.get()
                            if value_84.tag != 8:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            value_86 = value_83 == value_85
                            value_81 = value_86
                        return value_81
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
                value_87 = local_t2p_l877_419d30831f_1.get()
                value_88 = value_87.tag
                value_89 = value_88 == 7
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l876_47a0f54ff9_0.get()
                    if value_91.tag != 7:
                        raise PortableFault(1, None)
                    value_92 = value_91._read(0)
                    value_93 = local_t2p_l877_419d30831f_1.get()
                    if value_93.tag != 7:
                        raise PortableFault(1, None)
                    value_94 = value_93._read(0)
                    value_95 = _reference_identity(value_92) == _reference_identity(value_94)
                    value_90 = value_95
                return value_90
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

_linked_fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951 = False
def fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1):
    "Generated function: fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951"
    global _linked_fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolDescription_121967__20849ff951 = True
    with state._heap.frame(state, (local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l917_2f1829726b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("description")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l919_656cf0cafa_6 = value_6
                _roots.scopes[-1].append(local_t2p_l919_656cf0cafa_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l919_656cf0cafa_6
                value_9 = value_8.tag
                value_10 = value_9 == 6
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l919_656cf0cafa_6
                    if value_12.tag != 6:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                    value_11 = value_15
                if value_11:
                    value_17 = local_t2p_l919_656cf0cafa_6
                    if value_17.tag != 6:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = value_20
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                    _stmt_stack[-1].append(value_22)
                    state._heap.poll()
                    value_16 = value_22
                else:
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_23)
                    state._heap.poll()
                    value_16 = value_23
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

_linked_fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d = False
def fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d(state, local_t2p_l944_216d3a158f_0, local_t2p_l945_8ae1cd3c16_1, local_t2p_l946_98d75d0a2a_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d"
    global _linked_fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_createdNewProperty_126426_5a266ca64d = True
    with state._heap.frame(state, (local_t2p_l944_216d3a158f_0, local_t2p_l945_8ae1cd3c16_1, local_t2p_l946_98d75d0a2a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l944_216d3a158f_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                value_7 = _storage._copy_1ace6f09ebc9cd(value_6, False)
                local_t2p_l947_dfaeb78d22_7 = value_7
                _roots.scopes[-1].append(local_t2p_l947_dfaeb78d22_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l944_216d3a158f_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[8].get() if value_10._addressed & (1 << 8) else value_10._fields[8])
                value_12 = not (value_11)
                if value_12:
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
                value_13 = local_t2p_l947_dfaeb78d22_7
                value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                value_15 = value_14 == 3
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l947_dfaeb78d22_7
                            if value_16.tag != 3:
                                raise PortableFault(1, None)
                            value_17 = value_16.cells[2].get()
                            local_t2p_l948_6a49b6293e_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l948_6a49b6293e_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_19 = local_t2p_l948_6a49b6293e_17
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            local_t2p_l949_8b2ab5495f_21 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l945_8ae1cd3c16_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = value_23.tag
                            value_25 = value_24 != 4
                            value_26 = value_25
                            if not value_25:
                                value_27 = local_t2p_l948_6a49b6293e_17
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                value_26 = value_29
                            value_30 = value_26
                            if not value_26:
                                value_31 = local_t2p_l948_6a49b6293e_17
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                                value_30 = value_33
                            value_34 = value_30
                            if not value_30:
                                value_35 = local_t2p_l948_6a49b6293e_17
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                                value_38 = not (value_37)
                                value_34 = value_38
                            value_39 = value_34
                            if not value_34:
                                value_40 = local_t2p_l947_dfaeb78d22_7
                                if value_40.tag != 3:
                                    raise PortableFault(1, None)
                                value_41 = value_40.cells[0].get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = len(value_42.cells)
                                value_44 = int(value_43) & ((1 << 64) - 1)
                                value_45 = float(value_44)
                                value_46 = local_t2p_l949_8b2ab5495f_21
                                value_47 = value_45 != value_46
                                value_39 = value_47
                            value_48 = value_39
                            if not value_39:
                                value_49 = local_t2p_l947_dfaeb78d22_7
                                if value_49.tag != 3:
                                    raise PortableFault(1, None)
                                value_50 = value_49.cells[1].get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = len(value_51.cells)
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                value_54 = float(value_53)
                                value_55 = local_t2p_l949_8b2ab5495f_21
                                value_56 = value_54 != value_55
                                value_48 = value_56
                            value_57 = value_48
                            if not value_48:
                                value_58 = local_t2p_l945_8ae1cd3c16_1.get()
                                _stmt_stack[-1].append(value_58)
                                if value_58.tag != 4:
                                    raise PortableFault(1, None)
                                value_59 = value_58._read(0)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_60)
                                value_62 = local_t2p_l949_8b2ab5495f_21
                                value_63 = value_61 != value_62
                                value_57 = value_63
                            if value_57:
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
                            value_64 = local_t2p_l947_dfaeb78d22_7
                            if value_64.tag != 3:
                                raise PortableFault(1, None)
                            value_65 = value_64.cells[0].get()
                            _stmt_stack[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l946_98d75d0a2a_2.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = value_66.capacity
                            try:
                                value_66.cells.append(_Cell(value_67))
                                value_69 = len(value_66.cells)
                                value_66.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                if value_66.capacity != value_68:
                                    value_66.owner = object()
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
                            value_70 = local_t2p_l947_dfaeb78d22_7
                            if value_70.tag != 3:
                                raise PortableFault(1, None)
                            value_71 = value_70.cells[1].get()
                            _stmt_stack[-1].append(value_71)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = value_72.capacity
                            try:
                                value_72.cells.append(_Cell(True))
                                value_74 = len(value_72.cells)
                                value_72.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                                if value_72.capacity != value_73:
                                    value_72.owner = object()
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
                            value_75 = None
                            try:
                                value_77 = local_t2p_l948_6a49b6293e_17
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                value_76 = value_78
                            except PortableFault as value_79:
                                value_75 = value_79
                                value_76 = None
                            value_80 = local_t2p_l949_8b2ab5495f_21
                            value_81 = value_80 + 1.0
                            if value_75 is not None:
                                raise value_75
                            value_76._cell(0).value = value_81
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l947_dfaeb78d22_7
                value_83 = _storage._read_tag_1ace6f09ebc9cd(value_82, _roots.operands[-1])
                value_84 = value_83 != 0
                value_85 = value_84
                if not value_84:
                    value_86 = local_t2p_l944_216d3a158f_0.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l945_8ae1cd3c16_1.get()
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_87, value_89)
                    value_91 = value_90 >= 0.0
                    value_85 = value_91
                if value_85:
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
                value_92 = local_t2p_l944_216d3a158f_0.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l945_8ae1cd3c16_1.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l946_98d75d0a2a_2.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(True)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(True)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_93, value_95, value_97, value_98, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1 = False
def fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1(state, local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1):
    "Generated function: fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1"
    global _linked_fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1 = True
    with state._heap.frame(state, (local_t2p_l1024_b77f686448_0, local_t2p_l1025_d9659c70bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1024_b77f686448_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toString")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1026_e9986fd524_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1026_e9986fd524_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1026_e9986fd524_6
                value_9 = value_8.tag
                value_10 = value_9 == 2
                if value_10:
                    value_12 = local_t2p_l1026_e9986fd524_6
                    if value_12.tag != 2:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    if value_13:
                        value_14 = "true"
                    else:
                        value_14 = "false"
                    value_15 = value_14
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                    _stmt_stack[-1].append(value_16)
                    state._heap.poll()
                    value_11 = value_16
                else:
                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_17)
                    state._heap.poll()
                    value_11 = value_17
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

_linked_fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84 = False
def fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84(state, local_t2p_l1107_9cec19b6df_0, local_t2p_l1108_afe448de57_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84"
    global _linked_fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84 = True
    with state._heap.frame(state, (local_t2p_l1107_9cec19b6df_0, local_t2p_l1108_afe448de57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1107_9cec19b6df_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 8
                if value_5:
                    try:
                        value_6 = local_t2p_l1107_9cec19b6df_0.get()
                        if value_6.tag != 8:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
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
                value_8 = local_t2p_l1108_afe448de57_1.get()
                value_9 = value_8 + " requires that 'this' be a BigInt"
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
                _stmt_stack[-1].append(value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                return "0"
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

_linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390 = False
def fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390(state, local_t2p_l1127_4f25995696_0, local_t2p_l1128_a1f5f07b7e_1):
    "Generated function: fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390"
    global _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14683_39ae5bc390 = True
    with state._heap.frame(state, (local_t2p_l1127_4f25995696_0, local_t2p_l1128_a1f5f07b7e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1127_4f25995696_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("BigInt.prototype.valueOf")
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_thisBigIntValue_145374____cadb334d84(state, value_4, value_5)
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_7,))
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

_linked_fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44 = False
def fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, local_t2p_l1200_450631a926_0):
    "Generated function: fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44"
    global _linked_fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44 = True
    with state._heap.frame(state, (local_t2p_l1200_450631a926_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1200_450631a926_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    value_6 = local_t2p_l1200_450631a926_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell("number")
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_7, value_8)
                    _stmt_stack[-1].append(value_9)
                    value_5 = value_9
                else:
                    value_10 = local_t2p_l1200_450631a926_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_5 = value_10
                local_t2p_l1201_bfcf2f5176_10 = value_5
                _roots.scopes[-1].append(local_t2p_l1201_bfcf2f5176_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1201_bfcf2f5176_10
                value_13 = value_12.tag
                value_14 = value_13 == 8
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l1201_bfcf2f5176_10
                    value_17 = value_16.tag
                    value_18 = value_17 == 3
                    value_15 = value_18
                if value_15:
                    try:
                        value_19 = local_t2p_l1201_bfcf2f5176_10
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
                value_20 = local_t2p_l1201_bfcf2f5176_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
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

_linked_fn_t2p_rt_core_ts_jsExponentiate_157143____e0d1d6655a = False
def fn_t2p_rt_core_ts_jsExponentiate_157143____e0d1d6655a(state, local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1):
    "Generated function: fn_t2p_rt_core_ts_jsExponentiate_157143____e0d1d6655a"
    global _linked_fn_t2p_rt_core_ts_jsExponentiate_157143____e0d1d6655a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsExponentiate_157143____e0d1d6655a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsExponentiate_157143____e0d1d6655a = True
    with state._heap.frame(state, (local_t2p_l1213_2ffbcadcdd_0, local_t2p_l1214_d0c12f42cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1213_2ffbcadcdd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l1215_3a5ab4ce02_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1215_3a5ab4ce02_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1214_d0c12f42cc_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1216_857f50a0c3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1216_857f50a0c3_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1215_3a5ab4ce02_5
                value_12 = value_11.tag
                value_13 = value_12 == 8
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l1216_857f50a0c3_9
                    value_16 = value_15.tag
                    value_17 = value_16 == 8
                    value_14 = value_17
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("Exp")
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1215_3a5ab4ce02_5
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1216_857f50a0c3_9
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_18, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1215_3a5ab4ce02_5
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1216_857f50a0c3_9
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_29)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_power_382289____5def2a0508(state, value_27, value_31)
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

_linked_fn_t2p_rt_core_ts_stringMember_157552____925ab19c78 = False
def fn_t2p_rt_core_ts_stringMember_157552____925ab19c78(state, local_t2p_l1217_1b81d688bf_0, local_t2p_l1218_4fbac1cb27_1):
    "Generated function: fn_t2p_rt_core_ts_stringMember_157552____925ab19c78"
    global _linked_fn_t2p_rt_core_ts_stringMember_157552____925ab19c78, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringMember_157552____925ab19c78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringMember_157552____925ab19c78 = True
    with state._heap.frame(state, (local_t2p_l1217_1b81d688bf_0, local_t2p_l1218_4fbac1cb27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1218_4fbac1cb27_1.get()
                value_4 = value_3 == "length"
                if value_4:
                    try:
                        value_5 = local_t2p_l1217_1b81d688bf_0.get()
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
                value_11 = local_t2p_l1218_4fbac1cb27_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_12)
                local_t2p_l1219_c8cb06d6da_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1219_c8cb06d6da_13
                value_16 = value_15 >= 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l1219_c8cb06d6da_13
                    value_19 = local_t2p_l1217_1b81d688bf_0.get()
                    value_20 = _roots.keep(len(value_19.encode('utf-16-le')) // 2)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_18 < value_22
                    value_17 = value_23
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1217_1b81d688bf_0.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1219_c8cb06d6da_13
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396(state, value_25, value_27)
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
                value_29 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = value_29
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1218_4fbac1cb27_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1217_1b81d688bf_0.get()
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetFrom_37569____4ae7000bbd(state, value_32, value_34, value_38)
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

_linked_fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb = False
def fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb(state, local_t2p_l1249_20ebb28f4c_0, local_t2p_l1250_b33f2a40c3_1, local_t2p_l1251_5e5d7c8318_2):
    "Generated function: fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb"
    global _linked_fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringUnitRange_160506__37da3b20eb = True
    with state._heap.frame(state, (local_t2p_l1249_20ebb28f4c_0, local_t2p_l1250_b33f2a40c3_1, local_t2p_l1251_5e5d7c8318_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1249_20ebb28f4c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1250_b33f2a40c3_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1251_5e5d7c8318_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_5, value_7, value_9)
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

_linked_fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670 = False
def fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670(state, local_t2p_l1304_72c49bd72d_0, local_t2p_l1305_e2e8581b30_1):
    "Generated function: fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670"
    global _linked_fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCharCodeAt_165335___1fd9fd2670 = True
    with state._heap.frame(state, (local_t2p_l1304_72c49bd72d_0, local_t2p_l1305_e2e8581b30_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1304_72c49bd72d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("charCodeAt")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1306_3a991e7162_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1306_3a991e7162_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1305_e2e8581b30_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_12)
                local_t2p_l1307_19d812566a_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1307_19d812566a_13
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l1307_19d812566a_13
                    value_19 = local_t2p_l1306_3a991e7162_6
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = len(value_20.cells)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = value_18 >= value_23
                    value_17 = value_24
                if value_17:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_25 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_25 = 0.0 / 0.0
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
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
                value_28 = local_t2p_l1306_3a991e7162_6
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1307_19d812566a_13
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
                value_33 = value_29.cells[value_32].get()
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                _stmt_stack[-1].append(value_35)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246 = False
def fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1):
    "Generated function: fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246"
    global _linked_fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSlice_168123____5da81ec246 = True
    with state._heap.frame(state, (local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1346_ad29a86e6d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("slice")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1348_742556e8e3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1348_742556e8e3_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1347_9a48aa4f2f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1348_742556e8e3_6
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_12, value_18, value_19)
                local_t2p_l1349_ff749b0420_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1347_9a48aa4f2f_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1348_742556e8e3_6
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1348_742556e8e3_6
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_26, value_32, value_38)
                local_t2p_l1350_ddfdc68450_39 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1349_ff749b0420_20
                value_42 = local_t2p_l1350_ddfdc68450_39
                value_43 = value_41 >= value_42
                if value_43:
                    try:
                        value_44 = ""
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _roots.operands[0].append(value_45)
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
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l1348_742556e8e3_6
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l1349_ff749b0420_20
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l1350_ddfdc68450_39
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_47, value_49, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9 = False
def fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9(state, local_t2p_l1478_9de4f182bf_0, local_t2p_l1479_a540d97b25_1):
    "Generated function: fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9"
    global _linked_fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringReplace_176434____cbd3eb80b9 = True
    with state._heap.frame(state, (local_t2p_l1478_9de4f182bf_0, local_t2p_l1479_a540d97b25_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1478_9de4f182bf_0.get()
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
                value_6 = local_t2p_l1479_a540d97b25_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1480_981f205935_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1480_981f205935_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1480_981f205935_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("replace")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1481_4fb054f1df_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1481_4fb054f1df_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1481_4fb054f1df_14
                value_17 = value_16.tag
                value_18 = value_17 != 0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1481_4fb054f1df_14
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1480_981f205935_9
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1478_9de4f182bf_0.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1479_a540d97b25_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(1.0)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _roots.keep(_Vector([value_24, value_29], 2))
                                local_t2p_l1482_aa6db7a8dd_30 = _roots.bind(_Cell(value_30))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l1482_aa6db7a8dd_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_20, value_22, value_34)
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
                value_36 = local_t2p_l1478_9de4f182bf_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1479_a540d97b25_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("replace")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636(state, value_37, value_39, value_40, value_41)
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

_linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1 = False
def fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1(state, local_t2p_l1561_edcb7472f4_0):
    "Generated function: fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1"
    global _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1, unit_716063a2aab9
    if not _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1:
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1 = True
    with state._heap.frame(state, (local_t2p_l1561_edcb7472f4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1562_371ed14b4b_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l1562_371ed14b4b_1
                            value_4 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.get()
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = local_t2p_l1562_371ed14b4b_1
                                    value_14 = value_13
                                    if math.isnan(value_14):
                                        value_14 = 0
                                    elif math.isinf(value_14):
                                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                    else:
                                        value_14 = int(value_14)
                                    value_15 = int(value_14) & ((1 << 64) - 1)
                                    if value_15 < 0 or value_15 >= len(value_12.cells):
                                        raise PortableFault(1, None)
                                    value_16 = value_12.cells[value_15].get()
                                    value_17 = local_t2p_l1561_edcb7472f4_0.get()
                                    value_18 = value_16 != value_17
                                    if value_18:
                                        def value_19():
                                            nonlocal local_t2p_l1562_371ed14b4b_1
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
                                        value_19()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_20 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1.get()
                                            if value_20 is None:
                                                raise PortableFault(1, None)
                                            value_21 = value_20.get()
                                            value_22 = local_t2p_l1562_371ed14b4b_1
                                            value_23 = value_22 + 1.0
                                            value_24 = value_23
                                            if math.isnan(value_24):
                                                value_24 = 0
                                            elif math.isinf(value_24):
                                                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                            else:
                                                value_24 = int(value_24)
                                            value_25 = int(value_24) & ((1 << 64) - 1)
                                            if value_25 < 0 or value_25 >= len(value_21.cells):
                                                raise PortableFault(1, None)
                                            value_26 = value_21.cells[value_25].get()
                                            value_27 = value_26.encode('utf-16-le')
                                            def value_28(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_29 = value_28(value_27)
                                            local_t2p_l1563_0b31a137e5_29 = _roots.bind(_Cell(value_29))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_31 = _roots.keep(local_t2p_l1563_0b31a137e5_29)
                                        value_32 = value_31
                                    local_t2p_l1564_e5776ec7dd_32 = _roots.bind(_Cell(value_32))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_34 = _Vector([], 0)
                                            local_t2p_l1565_1c867710b4_34 = _roots.bind(_Cell(value_34))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = _roots.keep(local_t2p_l1565_1c867710b4_34)
                                        value_37 = value_36
                                    local_t2p_l1566_95039040d1_37 = _roots.bind(_Cell(value_37))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l1567_78e24b75a8_38 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l1568_1f96886123_39 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l1569_796877d639_40 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_42 = local_t2p_l1569_796877d639_40
                                                value_43 = local_t2p_l1564_e5776ec7dd_32.get()
                                                if value_43 is None:
                                                    raise PortableFault(1, None)
                                                value_44 = value_43.get()
                                                value_45 = len(value_44.cells)
                                                value_46 = int(value_45) & ((1 << 64) - 1)
                                                value_47 = float(value_46)
                                                value_48 = value_42 <= value_47
                                                value_49 = value_48
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_49:
                                                break
                                            try:
                                                def value_50():
                                                    nonlocal local_t2p_l1562_371ed14b4b_1, local_t2p_l1567_78e24b75a8_38, local_t2p_l1568_1f96886123_39, local_t2p_l1569_796877d639_40
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l1569_796877d639_40
                                                        value_52 = local_t2p_l1564_e5776ec7dd_32.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        if value_52 is None:
                                                            raise PortableFault(1, None)
                                                        value_53 = value_52.get()
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = len(value_53.cells)
                                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                                        value_56 = float(value_55)
                                                        value_57 = value_51 < value_56
                                                        value_58 = value_57
                                                        if value_57:
                                                            value_59 = local_t2p_l1564_e5776ec7dd_32.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            if value_59 is None:
                                                                raise PortableFault(1, None)
                                                            value_60 = value_59.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l1569_796877d639_40
                                                            value_62 = value_61
                                                            if math.isnan(value_62):
                                                                value_62 = 0
                                                            elif math.isinf(value_62):
                                                                value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                                            else:
                                                                value_62 = int(value_62)
                                                            value_63 = int(value_62) & ((1 << 64) - 1)
                                                            if value_63 < 0 or value_63 >= len(value_60.cells):
                                                                raise PortableFault(1, None)
                                                            value_64 = value_60.cells[value_63].get()
                                                            value_65 = value_64 != 32.0
                                                            value_58 = value_65
                                                        if value_58:
                                                            with _roots.heap.statement_context:
                                                                value_66 = local_t2p_l1568_1f96886123_39
                                                                value_67 = value_66 * 36.0
                                                                value_68 = local_t2p_l1564_e5776ec7dd_32.get()
                                                                _stmt_stack[-1].append(value_68)
                                                                if value_68 is None:
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_68.get()
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = local_t2p_l1569_796877d639_40
                                                                value_71 = value_70
                                                                if math.isnan(value_71):
                                                                    value_71 = 0
                                                                elif math.isinf(value_71):
                                                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                                                else:
                                                                    value_71 = int(value_71)
                                                                value_72 = int(value_71) & ((1 << 64) - 1)
                                                                if value_72 < 0 or value_72 >= len(value_69.cells):
                                                                    raise PortableFault(1, None)
                                                                value_73 = value_69.cells[value_72].get()
                                                                value_74 = value_73 >= 97.0
                                                                if value_74:
                                                                    value_76 = local_t2p_l1564_e5776ec7dd_32.get()
                                                                    _stmt_stack[-1].append(value_76)
                                                                    if value_76 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_77 = value_76.get()
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = local_t2p_l1569_796877d639_40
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
                                                                    value_82 = value_81 - 87.0
                                                                    value_75 = value_82
                                                                else:
                                                                    value_83 = local_t2p_l1564_e5776ec7dd_32.get()
                                                                    _stmt_stack[-1].append(value_83)
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = local_t2p_l1569_796877d639_40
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
                                                                    value_89 = value_88 - 48.0
                                                                    value_75 = value_89
                                                                value_90 = value_67 + value_75
                                                                local_t2p_l1568_1f96886123_39 = value_90
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    try:
                                                        value_91 = local_t2p_l1567_78e24b75a8_38
                                                        value_92 = local_t2p_l1568_1f96886123_39
                                                        value_93 = value_91 + value_92
                                                        local_t2p_l1567_78e24b75a8_38 = value_93
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l1568_1f96886123_39 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l1566_95039040d1_37.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l1566_95039040d1_37.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = len(value_97.cells)
                                                        value_99 = int(value_98) & ((1 << 64) - 1)
                                                        value_100 = float(value_99)
                                                        if 2.0 == 0.0:
                                                            value_101 = float('nan')
                                                        else:
                                                            try:
                                                                value_101 = math.fmod(value_100, 2.0)
                                                            except ValueError:
                                                                value_101 = float('nan')
                                                        value_102 = value_101 == 0.0
                                                        if value_102:
                                                            value_104 = local_t2p_l1567_78e24b75a8_38
                                                            value_103 = value_104
                                                        else:
                                                            value_105 = local_t2p_l1567_78e24b75a8_38
                                                            value_106 = value_105 - 1.0
                                                            value_103 = value_106
                                                        value_107 = value_95.capacity
                                                        try:
                                                            value_95.cells.append(_Cell(value_103))
                                                            value_108 = len(value_95.cells)
                                                            value_95.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                                                            if value_95.capacity != value_107:
                                                                value_95.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_50()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_109():
                                                    nonlocal local_t2p_l1562_371ed14b4b_1, local_t2p_l1567_78e24b75a8_38, local_t2p_l1568_1f96886123_39, local_t2p_l1569_796877d639_40
                                                    try:
                                                        value_110 = local_t2p_l1569_796877d639_40
                                                        value_111 = value_110 + 1.0
                                                        local_t2p_l1569_796877d639_40 = value_111
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_109()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_112 = local_t2p_l1566_95039040d1_37.get()
                                    _roots.operands[0].append(value_112)
                                    return value_112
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
                                value_113 = local_t2p_l1562_371ed14b4b_1
                                value_114 = value_113 + 2.0
                                local_t2p_l1562_371ed14b4b_1 = value_114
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
                with _roots.heap.scope_context:
                    try:
                        value_115 = _Vector([], 0)
                        local_t2p_l1570_7c3e50e5c3_115 = _roots.bind(_Cell(value_115))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = _roots.keep(local_t2p_l1570_7c3e50e5c3_115)
                    value_118 = value_117
                _roots.operands[0].append(value_118)
                return value_118
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_appendCase_189254____52d943adca = False
def fn_t2p_rt_core_ts_appendCase_189254____52d943adca(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendCase_189254____52d943adca"
    global _linked_fn_t2p_rt_core_ts_appendCase_189254____52d943adca, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_appendCase_189254____52d943adca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_appendCase_189254____52d943adca = True
    with state._heap.frame(state, (local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1589_cb5f17c588_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l1587_003c71ccc2_1.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                if 4.0 == 0.0:
                    value_10 = float('nan') if value_9 == 0.0 or math.isnan(value_9) else math.copysign(float('inf'), value_9 * math.copysign(1.0, 4.0))
                else:
                    value_10 = value_9 / 4.0
                local_t2p_l1590_bf43ab69f7_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_12 = local_t2p_l1589_cb5f17c588_3
                        value_13 = local_t2p_l1590_bf43ab69f7_10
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
                        try:
                            value_16 = local_t2p_l1589_cb5f17c588_3
                            value_17 = local_t2p_l1590_bf43ab69f7_10
                            value_18 = local_t2p_l1589_cb5f17c588_3
                            value_19 = value_17 - value_18
                            value_20 = local_t2p_l1590_bf43ab69f7_10
                            value_21 = local_t2p_l1589_cb5f17c588_3
                            value_22 = value_20 - value_21
                            if 2.0 == 0.0:
                                value_23 = float('nan')
                            else:
                                try:
                                    value_23 = math.fmod(value_22, 2.0)
                                except ValueError:
                                    value_23 = float('nan')
                            value_24 = value_19 - value_23
                            if 2.0 == 0.0:
                                value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 2.0))
                            else:
                                value_25 = value_24 / 2.0
                            value_26 = value_16 + value_25
                            local_t2p_l1591_6a01b3a610_26 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l1588_00f54d98b5_2.get()
                            value_29 = local_t2p_l1587_003c71ccc2_1.get()
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1591_6a01b3a610_26
                            value_32 = 4.0 * value_31
                            value_33 = value_32
                            if math.isnan(value_33):
                                value_33 = 0
                            elif math.isinf(value_33):
                                value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                            else:
                                value_33 = int(value_33)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            if value_34 < 0 or value_34 >= len(value_30.cells):
                                raise PortableFault(1, None)
                            value_35 = value_30.cells[value_34].get()
                            value_36 = value_28 < value_35
                            if value_36:
                                try:
                                    value_37 = local_t2p_l1591_6a01b3a610_26
                                    local_t2p_l1590_bf43ab69f7_10 = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_38 = local_t2p_l1588_00f54d98b5_2.get()
                                    value_39 = local_t2p_l1587_003c71ccc2_1.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l1591_6a01b3a610_26
                                    value_42 = 4.0 * value_41
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_40.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_40.cells[value_44].get()
                                    value_46 = value_38 > value_45
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_10, local_t2p_l1591_6a01b3a610_26
                                            try:
                                                value_48 = local_t2p_l1591_6a01b3a610_26
                                                value_49 = value_48 + 1.0
                                                local_t2p_l1589_cb5f17c588_3 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    else:
                                        def value_50():
                                            nonlocal local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_10, local_t2p_l1591_6a01b3a610_26
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l1592_e56ce52d78_50 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_52 = local_t2p_l1592_e56ce52d78_50
                                                            value_53 = value_52 < 4.0
                                                            value_54 = value_53
                                                            if value_53:
                                                                value_55 = local_t2p_l1587_003c71ccc2_1.get()
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                value_57 = local_t2p_l1591_6a01b3a610_26
                                                                value_58 = 4.0 * value_57
                                                                value_59 = local_t2p_l1592_e56ce52d78_50
                                                                value_60 = value_58 + value_59
                                                                value_61 = value_60
                                                                if math.isnan(value_61):
                                                                    value_61 = 0
                                                                elif math.isinf(value_61):
                                                                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                                else:
                                                                    value_61 = int(value_61)
                                                                value_62 = int(value_61) & ((1 << 64) - 1)
                                                                if value_62 < 0 or value_62 >= len(value_56.cells):
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_56.cells[value_62].get()
                                                                value_64 = value_63 != 0.0
                                                                value_54 = value_64
                                                            value_65 = value_54
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_65:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_66 = local_t2p_l1586_768e866e13_0.get()
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = _Cell(value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = local_t2p_l1587_003c71ccc2_1.get()
                                                                _stmt_stack[-1].append(value_68)
                                                                if value_68 is None:
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_68.get()
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = local_t2p_l1591_6a01b3a610_26
                                                                value_71 = 4.0 * value_70
                                                                value_72 = local_t2p_l1592_e56ce52d78_50
                                                                value_73 = value_71 + value_72
                                                                value_74 = value_73
                                                                if math.isnan(value_74):
                                                                    value_74 = 0
                                                                elif math.isinf(value_74):
                                                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                                                else:
                                                                    value_74 = int(value_74)
                                                                value_75 = int(value_74) & ((1 << 64) - 1)
                                                                if value_75 < 0 or value_75 >= len(value_69.cells):
                                                                    raise PortableFault(1, None)
                                                                value_76 = value_69.cells[value_75].get()
                                                                value_77 = _Cell(value_76)
                                                                _stmt_stack[-1].append(value_77)
                                                                value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_pushCodePoint_186455____fd64351b2c(state, value_67, value_77)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_79 = local_t2p_l1592_e56ce52d78_50
                                                                value_80 = value_79 + 1.0
                                                                local_t2p_l1592_e56ce52d78_50 = value_80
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
                                        value_50()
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
                value_81 = local_t2p_l1586_768e866e13_0.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l1588_00f54d98b5_2.get()
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_pushCodePoint_186455____fd64351b2c(state, value_82, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d = False
def fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d(state, local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1):
    "Generated function: fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d"
    global _linked_fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringCall_191160____1b1aab5f9d = True
    with state._heap.frame(state, (local_t2p_l1616_53e1bde191_0, local_t2p_l1617_f1611a09e7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1617_f1611a09e7_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                if value_8:
                    try:
                        value_9 = ""
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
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
            try:
                value_11 = local_t2p_l1617_f1611a09e7_1.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = 0.0
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_15 = value_12.cells[value_14].get()
                local_t2p_l1618_0b7ee226e5_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1618_0b7ee226e5_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1618_0b7ee226e5_15
                value_18 = value_17.tag
                value_19 = value_18 == 5
                if value_19:
                    try:
                        value_20 = local_t2p_l1618_0b7ee226e5_15
                        _roots.operands[0].append(value_20)
                        return value_20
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
                value_21 = local_t2p_l1618_0b7ee226e5_15
                value_22 = value_21.tag
                value_23 = value_22 == 6
                if value_23:
                    value_25 = local_t2p_l1618_0b7ee226e5_15
                    if value_25.tag != 6:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87(state, value_27)
                    value_24 = value_28
                else:
                    value_29 = local_t2p_l1618_0b7ee226e5_15
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_30)
                    value_24 = value_31
                value_32 = value_24
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                _stmt_stack[-1].append(value_33)
                state._heap.poll()
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb = False
def fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb(state, local_t2p_l1754_c6fa8987d4_0, local_t2p_l1755_fd2098fd46_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb"
    global _linked_fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb = True
    with state._heap.frame(state, (local_t2p_l1754_c6fa8987d4_0, local_t2p_l1755_fd2098fd46_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1754_c6fa8987d4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1756_25fbec2ec3_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1755_fd2098fd46_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1757_1d9acc1885_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1757_1d9acc1885_10)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1758_fe53652931_11 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1757_1d9acc1885_10
                value_14 = value_13.tag
                value_15 = value_14 != 0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1757_1d9acc1885_10
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_17)
                        local_t2p_l1758_fe53652931_11 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1758_fe53652931_11
                        value_20 = value_19 < 0.0
                        if value_20:
                            try:
                                local_t2p_l1758_fe53652931_11 = 0.0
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
                value_21 = local_t2p_l1754_c6fa8987d4_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(0.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1759_d77ab98d2b_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1759_d77ab98d2b_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1759_d77ab98d2b_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1754_c6fa8987d4_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1756_25fbec2ec3_5
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1758_fe53652931_11
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_arrayFlatInto_201631____902d2fbe3b(state, value_27, value_28, value_30, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l1759_d77ab98d2b_24
                _roots.operands[0].append(value_36)
                return value_36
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

_linked_fn_t2p_rt_core_ts_t2p_top_271060____54100570fc = False
def fn_t2p_rt_core_ts_t2p_top_271060____54100570fc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271060____54100570fc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271060____54100570fc, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271060____54100570fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271060____54100570fc = True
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
                value_3 = _Cell("pop")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayPop_194662____bad3293c68), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d = False
def fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273157____5cc7a8192d = True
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
                value_3 = _Cell("trim")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringTrim_169982____637f309952(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringTrim_169982____637f309952, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringTrim_169982____637f309952), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273817____ae01a50e7f = False
def fn_t2p_rt_core_ts_t2p_top_273817____ae01a50e7f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273817____ae01a50e7f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273817____ae01a50e7f, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273817____ae01a50e7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273817____ae01a50e7f = True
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
                value_3 = _Cell("matchAll")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61), (state, ))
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

_linked_fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49 = False
def fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, local_t2p_l2427_473be28c5c_0, local_t2p_l2428_80b17c7690_1, local_t2p_l2429_f0a598bf9f_2):
    "Generated function: fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49"
    global _linked_fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49 = True
    with state._heap.frame(state, (local_t2p_l2427_473be28c5c_0, local_t2p_l2428_80b17c7690_1, local_t2p_l2429_f0a598bf9f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2429_f0a598bf9f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l2427_473be28c5c_0.get()
                        value_9 = local_t2p_l2428_80b17c7690_1.get()
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10420__18922dac19(value_8, 0.0, value_9, False)
                        local_t2p_l2430_32489bd4f0_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l2430_32489bd4f0_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(27, [value_14])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_18)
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

_linked_fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2 = False
def fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2(state, local_t2p_l2475_4c16e8c6e2_0, local_t2p_l2476_09940a1f15_1):
    "Generated function: fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2"
    global _linked_fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2 = True
    with state._heap.frame(state, (local_t2p_l2475_4c16e8c6e2_0, local_t2p_l2476_09940a1f15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2475_4c16e8c6e2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Set")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_builtinNext_277215____beb146845e(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e = False
def fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e(state, local_t2p_l2481_fb58b9ced0_0, local_t2p_l2482_0eba94ae0f_1, local_t2p_l2483_0218ec63cd_2):
    "Generated function: fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e"
    global _linked_fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_acquireIterator_283016____cd4c74643e = True
    with state._heap.frame(state, (local_t2p_l2481_fb58b9ced0_0, local_t2p_l2482_0eba94ae0f_1, local_t2p_l2483_0218ec63cd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l2481_fb58b9ced0_0.get()
                value_5 = value_4.tag
                value_6 = value_5 == 0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l2481_fb58b9ced0_0.get()
                    value_9 = value_8.tag
                    value_10 = value_9 == 1
                    value_7 = value_10
                local_t2p_l2484_685fbd6362_10 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2484_685fbd6362_10
                value_13 = not (value_12)
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l2481_fb58b9ced0_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("iterator")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_18)
                            _stmt_stack[-1].append(value_19)
                            local_t2p_l2485_7e5f9709db_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l2485_7e5f9709db_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l2485_7e5f9709db_19
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_22)
                            if value_23:
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l2481_fb58b9ced0_0.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l2485_7e5f9709db_19
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7(state, value_25, value_27)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l2483_0218ec63cd_2.get()
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l2482_0eba94ae0f_1.get()
                        value_31 = value_30 == ""
                        if value_31:
                            _stmt_stack.append([])
                            try:
                                value_32 = _Cell("t2p: this non-iterable source expression needs its original for-of diagnostic")
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_32)
                                _stmt_stack[-1].append(value_33)
                                _roots.operands[0].append(value_33)
                                return value_33
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l2482_0eba94ae0f_1.get()
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_35)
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
                value_37 = local_t2p_l2484_685fbd6362_10
                if value_37:
                    value_39 = local_t2p_l2481_fb58b9ced0_0.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_40)
                    value_38 = value_41
                else:
                    value_42 = local_t2p_l2481_fb58b9ced0_0.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_43)
                    value_38 = value_44
                value_45 = value_38 + " is not iterable"
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_46)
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

_linked_fn_t2p_rt_core_ts_weakMapHas_295629____b620eee1ae = False
def fn_t2p_rt_core_ts_weakMapHas_295629____b620eee1ae(state, local_t2p_l2570_dcb02b1c23_0, local_t2p_l2571_ed79840e72_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapHas_295629____b620eee1ae"
    global _linked_fn_t2p_rt_core_ts_weakMapHas_295629____b620eee1ae, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_weakMapHas_295629____b620eee1ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_weakMapHas_295629____b620eee1ae = True
    with state._heap.frame(state, (local_t2p_l2570_dcb02b1c23_0, local_t2p_l2571_ed79840e72_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2570_dcb02b1c23_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2571_ed79840e72_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_weakPresence_295044____d542f4b284(state, value_4, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_newEntries_302190____71cb642750 = False
def fn_t2p_rt_core_ts_newEntries_302190____71cb642750(state):
    "Generated function: fn_t2p_rt_core_ts_newEntries_302190____71cb642750"
    global _linked_fn_t2p_rt_core_ts_newEntries_302190____71cb642750, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newEntries_302190____71cb642750:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newEntries_302190____71cb642750 = True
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
                                local_t2p_l2627_8f038299e1_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l2627_8f038299e1_1)
                            value_4 = value_3
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l2628_bf5bed9e6d_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l2628_bf5bed9e6d_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l2629_622a57bfde_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l2629_622a57bfde_9)
                            value_12 = value_11
                        value_13 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14078____93d06fd756(value_4, value_8, value_12, 0.0))
                        local_t2p_l2630_9eb1e8ccca_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2630_9eb1e8ccca_13)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_edc35f052a = False
def fn_t2p_rt_core_ts_jsContinuationFrameGet_30_edc35f052a(state, local_t2p_l2659_61be9619bc_0, local_t2p_l2660_ddefda8e71_1):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameGet_30_edc35f052a"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_edc35f052a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_edc35f052a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_edc35f052a = True
    with state._heap.frame(state, (local_t2p_l2659_61be9619bc_0, local_t2p_l2660_ddefda8e71_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2659_61be9619bc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                if value_5:
                    try:
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_6)
                        return value_6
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
                value_7 = local_t2p_l2659_61be9619bc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_frameEntries_304889____755e1b200c(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2661_654e6cf3ca_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2661_654e6cf3ca_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2661_654e6cf3ca_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2660_ddefda8e71_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_12, value_14)
                local_t2p_l2662_8ee177aea1_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2662_8ee177aea1_15
                value_18 = value_17 >= 0.0
                if value_18:
                    value_20 = local_t2p_l2661_654e6cf3ca_9
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l2662_8ee177aea1_15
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
                    value_19 = value_27
                else:
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_19 = value_28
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

_linked_fn_t2p_rt_core_ts_mapForEach_307114____c0c78d5cea = False
def fn_t2p_rt_core_ts_mapForEach_307114____c0c78d5cea(state, local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1):
    "Generated function: fn_t2p_rt_core_ts_mapForEach_307114____c0c78d5cea"
    global _linked_fn_t2p_rt_core_ts_mapForEach_307114____c0c78d5cea, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapForEach_307114____c0c78d5cea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapForEach_307114____c0c78d5cea = True
    with state._heap.frame(state, (local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2685_0a225134e0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("forEach")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2687_833913b5b0_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2686_8b4b91ee4f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2688_9dd6769180_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2688_9dd6769180_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2688_9dd6769180_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2686_8b4b91ee4f_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2689_4888c41ba6_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2689_4888c41ba6_19)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2690_7126d51fa9_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_22 = local_t2p_l2690_7126d51fa9_20
                            value_23 = local_t2p_l2687_833913b5b0_6.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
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
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l2687_833913b5b0_6.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l2690_7126d51fa9_20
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
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l2688_9dd6769180_11
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l2689_4888c41ba6_19
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        def value_44():
                                            nonlocal local_t2p_l2690_7126d51fa9_20
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = local_t2p_l2687_833913b5b0_6.get()
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    value_49 = local_t2p_l2690_7126d51fa9_20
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
                                                    value_53 = _Cell(value_52)
                                                    value_54 = local_t2p_l2687_833913b5b0_6.get()
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                                    if value_56 is None:
                                                        raise PortableFault(1, None)
                                                    value_57 = value_56.get()
                                                    value_58 = local_t2p_l2690_7126d51fa9_20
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
                                                    value_62 = _Cell(value_61)
                                                    value_63 = local_t2p_l2685_0a225134e0_0.get()
                                                    value_64 = _Cell(value_63)
                                                    value_65 = _Vector([value_53, value_62, value_64], 3)
                                                    local_t2p_l2691_ee8c6adba1_65 = _roots.bind(_Cell(value_65))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_67 = _roots.keep(local_t2p_l2691_ee8c6adba1_65)
                                                value_68 = value_67
                                            return value_68
                                        value_69 = _roots.keep(value_44())
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_41, value_43, value_70)
                                        _stmt_stack[-1].append(value_71)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_72 = local_t2p_l2690_7126d51fa9_20
                                value_73 = value_72 + 1.0
                                local_t2p_l2690_7126d51fa9_20 = value_73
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
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_74)
                return value_74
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

_linked_fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8 = False
def fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8(state, local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1):
    "Generated function: fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8"
    global _linked_fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8 = True
    with state._heap.frame(state, (local_t2p_l2709_eb56a9f3e5_0, local_t2p_l2710_67b7d7cf94_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2709_eb56a9f3e5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("forEach")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2711_8a6a3db1e7_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2710_67b7d7cf94_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2712_173d379e21_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2712_173d379e21_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2712_173d379e21_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2710_67b7d7cf94_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2713_4d73d1a0a8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2713_4d73d1a0a8_19)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2714_5f09b40455_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_22 = local_t2p_l2714_5f09b40455_20
                            value_23 = local_t2p_l2711_8a6a3db1e7_6.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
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
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l2711_8a6a3db1e7_6.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l2714_5f09b40455_20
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
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l2712_173d379e21_11
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l2713_4d73d1a0a8_19
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        def value_44():
                                            nonlocal local_t2p_l2714_5f09b40455_20
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = local_t2p_l2711_8a6a3db1e7_6.get()
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    value_49 = local_t2p_l2714_5f09b40455_20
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
                                                    value_53 = _Cell(value_52)
                                                    value_54 = local_t2p_l2711_8a6a3db1e7_6.get()
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                                    if value_56 is None:
                                                        raise PortableFault(1, None)
                                                    value_57 = value_56.get()
                                                    value_58 = local_t2p_l2714_5f09b40455_20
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
                                                    value_62 = _Cell(value_61)
                                                    value_63 = local_t2p_l2709_eb56a9f3e5_0.get()
                                                    value_64 = _Cell(value_63)
                                                    value_65 = _Vector([value_53, value_62, value_64], 3)
                                                    local_t2p_l2715_8533fecfc4_65 = _roots.bind(_Cell(value_65))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_67 = _roots.keep(local_t2p_l2715_8533fecfc4_65)
                                                value_68 = value_67
                                            return value_68
                                        value_69 = _roots.keep(value_44())
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_41, value_43, value_70)
                                        _stmt_stack[-1].append(value_71)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_72 = local_t2p_l2714_5f09b40455_20
                                value_73 = value_72 + 1.0
                                local_t2p_l2714_5f09b40455_20 = value_73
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
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_74)
                return value_74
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

def fn_t2p_rt_core_ts_enumerationSeen_315114____877cdf5c09(state, local_t2p_l2756_a687941855_0, local_t2p_l2757_7ba9223c18_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationSeen_315114____877cdf5c09"
    with state._heap.frame(state, (local_t2p_l2756_a687941855_0, local_t2p_l2757_7ba9223c18_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2758_f5d91774b8_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l2758_f5d91774b8_2
                            value_5 = local_t2p_l2756_a687941855_0.get()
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
                                value_12 = local_t2p_l2756_a687941855_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l2758_f5d91774b8_2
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
                                value_18 = local_t2p_l2757_7ba9223c18_1.get()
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
                                value_20 = local_t2p_l2758_f5d91774b8_2
                                value_21 = value_20 + 1.0
                                local_t2p_l2758_f5d91774b8_2 = value_21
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

_linked_fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc = False
def fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc(state, local_t2p_l2759_472d1a6e05_0):
    "Generated function: fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc"
    global _linked_fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc = True
    with state._heap.frame(state, (local_t2p_l2759_472d1a6e05_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2759_472d1a6e05_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 4
                if value_4:
                    try:
                        value_5 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                        value_6 = value_5
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_6,))
                        _roots.operands[0].append(value_7)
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
                value_8 = local_t2p_l2759_472d1a6e05_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2759_472d1a6e05_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 7:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_13)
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
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_15)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372 = False
def fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372(state, local_t2p_l2867_8f9bdcf0d5_0, local_t2p_l2868_b317765c19_1):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372"
    global _linked_fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototypeSet_325417_b48bc1e372 = True
    with state._heap.frame(state, (local_t2p_l2867_8f9bdcf0d5_0, local_t2p_l2868_b317765c19_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2867_8f9bdcf0d5_0.get()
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
                value_6 = local_t2p_l2868_b317765c19_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2869_ddd0305f97_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2869_ddd0305f97_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2869_ddd0305f97_9
                value_12 = value_11.tag
                value_13 = value_12 == 7
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l2869_ddd0305f97_9
                    value_16 = value_15.tag
                    value_17 = value_16 == 1
                    value_14 = value_17
                value_18 = value_14
                if value_14:
                    value_19 = local_t2p_l2867_8f9bdcf0d5_0.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = value_19.tag
                    value_21 = value_20 == 7
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_22)
                        state._heap.poll()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l2867_8f9bdcf0d5_0.get()
                                value_25 = _Cell(value_24)
                                value_26 = local_t2p_l2869_ddd0305f97_9
                                value_27 = _Cell(value_26)
                                value_28 = _Vector([value_25, value_27], 2)
                                local_t2p_l2870_2aee5315ee_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l2870_2aee5315ee_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412(state, value_23, value_32)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc = False
def fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc(state, local_t2p_l2969_b7268b6272_0):
    "Generated function: fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc"
    global _linked_fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_enumerationKeys_341263____ffb2563ecc = True
    with state._heap.frame(state, (local_t2p_l2969_b7268b6272_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2969_b7268b6272_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2969_b7268b6272_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l2970_da61af7284_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2970_da61af7284_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2970_da61af7284_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 32
                            value_14 = value_13
                            if value_13:
                                value_15 = local_t2p_l2970_da61af7284_9
                                if value_15.tag != 32:
                                    raise PortableFault(1, None)
                                value_16 = value_15.cells[2].get()
                                value_14 = value_16
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l2969_b7268b6272_0.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(True)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, value_18, value_19)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l2969_b7268b6272_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, value_22, value_23)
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

_linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1 = False
def fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1(state, local_t2p_l3014_68ab9c2383_0):
    "Generated function: fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1"
    global _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1 = True
    with state._heap.frame(state, (local_t2p_l3014_68ab9c2383_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3014_68ab9c2383_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7(state, value_3, value_4)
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

_linked_fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244 = False
def fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244(state, local_t2p_l3060_d7dffe13b2_0, local_t2p_l3061_cc8022d6d4_1, local_t2p_l3062_fcd4418959_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244"
    global _linked_fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244 = True
    with state._heap.frame(state, (local_t2p_l3060_d7dffe13b2_0, local_t2p_l3061_cc8022d6d4_1, local_t2p_l3062_fcd4418959_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3060_d7dffe13b2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3061_cc8022d6d4_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3062_fcd4418959_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_5, value_7, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDeleteKey_351180____c0f98e3e3c = False
def fn_t2p_rt_core_ts_jsDeleteKey_351180____c0f98e3e3c(state, local_t2p_l3067_6697fd0620_0, local_t2p_l3068_29f7341b4e_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKey_351180____c0f98e3e3c"
    global _linked_fn_t2p_rt_core_ts_jsDeleteKey_351180____c0f98e3e3c, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKey_351180____c0f98e3e3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsDeleteKey_351180____c0f98e3e3c = True
    with state._heap.frame(state, (local_t2p_l3067_6697fd0620_0, local_t2p_l3068_29f7341b4e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3067_6697fd0620_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3068_29f7341b4e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_4, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456 = False
def fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, local_t2p_l3190_f6a9bad66b_0, local_t2p_l3191_8c5e46d609_1):
    "Generated function: fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456"
    global _linked_fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456 = True
    with state._heap.frame(state, (local_t2p_l3190_f6a9bad66b_0, local_t2p_l3191_8c5e46d609_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3190_f6a9bad66b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_73e301235121.fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, value_4)
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3191_8c5e46d609_1.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_73e301235121.fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, value_9)
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Mul")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l3190_f6a9bad66b_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3191_8c5e46d609_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915(state, value_12, value_14, value_16)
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
                value_18 = local_t2p_l3190_f6a9bad66b_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_19)
                value_21 = local_t2p_l3191_8c5e46d609_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_22)
                value_24 = value_20 * value_23
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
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

_linked_fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a = False
def fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a(state, local_t2p_l3239_84e9b8a2b7_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a"
    global _linked_fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a = True
    with state._heap.frame(state, (local_t2p_l3239_84e9b8a2b7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l3239_84e9b8a2b7_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l3240_5ba4a7421c_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l3240_5ba4a7421c_5)
                    value_8 = value_7
                local_t2p_l3241_7e66dcc557_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3241_7e66dcc557_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3242_1bd6788164_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l3241_7e66dcc557_8
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l3243_a3f2d213e8_15 = value_15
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
                        value_17 = local_t2p_l3242_1bd6788164_9
                        value_18 = local_t2p_l3243_a3f2d213e8_15
                        value_19 = value_17 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l3241_7e66dcc557_8
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l3242_1bd6788164_9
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
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_27)
                            value_20 = value_28
                        value_29 = value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_29:
                        break
                    try:
                        try:
                            value_30 = local_t2p_l3242_1bd6788164_9
                            value_31 = value_30 + 1.0
                            local_t2p_l3242_1bd6788164_9 = value_31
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
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l3243_a3f2d213e8_15
                        value_33 = local_t2p_l3242_1bd6788164_9
                        value_34 = value_32 > value_33
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l3241_7e66dcc557_8
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l3243_a3f2d213e8_15
                            value_39 = value_38 - 1.0
                            value_40 = value_39
                            if math.isnan(value_40):
                                value_40 = 0
                            elif math.isinf(value_40):
                                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                            else:
                                value_40 = int(value_40)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            if value_41 < 0 or value_41 >= len(value_37.cells):
                                raise PortableFault(1, None)
                            value_42 = value_37.cells[value_41].get()
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_43)
                            value_35 = value_44
                        value_45 = value_35
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_45:
                        break
                    try:
                        try:
                            value_46 = local_t2p_l3243_a3f2d213e8_15
                            value_47 = value_46 - 1.0
                            local_t2p_l3243_a3f2d213e8_15 = value_47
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
                value_48 = local_t2p_l3242_1bd6788164_9
                value_49 = local_t2p_l3243_a3f2d213e8_15
                value_50 = value_48 == value_49
                if value_50:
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
                value_51 = local_t2p_l3243_a3f2d213e8_15
                value_52 = local_t2p_l3242_1bd6788164_9
                value_53 = value_51 - value_52
                value_54 = value_53 > 2.0
                value_55 = value_54
                if value_54:
                    value_56 = local_t2p_l3241_7e66dcc557_8
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l3242_1bd6788164_9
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
                    value_62 = value_61 == 48.0
                    value_55 = value_62
                if value_55:
                    try:
                        value_63 = local_t2p_l3241_7e66dcc557_8
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        value_65 = local_t2p_l3242_1bd6788164_9
                        value_66 = value_65 + 1.0
                        value_67 = value_66
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        if value_68 < 0 or value_68 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_69 = value_64.cells[value_68].get()
                        local_t2p_l3244_26532435f3_69 = value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l3244_26532435f3_69
                        value_72 = value_71 == 120.0
                        value_73 = value_72
                        if not value_72:
                            value_74 = local_t2p_l3244_26532435f3_69
                            value_75 = value_74 == 88.0
                            value_73 = value_75
                        if value_73:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l3241_7e66dcc557_8
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l3242_1bd6788164_9
                                value_79 = value_78 + 2.0
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l3243_a3f2d213e8_15
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(16.0)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f(state, value_77, value_80, value_82, value_83)
                                return value_84
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = local_t2p_l3244_26532435f3_69
                        value_86 = value_85 == 111.0
                        value_87 = value_86
                        if not value_86:
                            value_88 = local_t2p_l3244_26532435f3_69
                            value_89 = value_88 == 79.0
                            value_87 = value_89
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l3241_7e66dcc557_8
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l3242_1bd6788164_9
                                value_93 = value_92 + 2.0
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l3243_a3f2d213e8_15
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(8.0)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f(state, value_91, value_94, value_96, value_97)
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
                        value_99 = local_t2p_l3244_26532435f3_69
                        value_100 = value_99 == 98.0
                        value_101 = value_100
                        if not value_100:
                            value_102 = local_t2p_l3244_26532435f3_69
                            value_103 = value_102 == 66.0
                            value_101 = value_103
                        if value_101:
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l3241_7e66dcc557_8
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l3242_1bd6788164_9
                                value_107 = value_106 + 2.0
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l3243_a3f2d213e8_15
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(2.0)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f(state, value_105, value_108, value_110, value_111)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l3241_7e66dcc557_8
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l3242_1bd6788164_9
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l3243_a3f2d213e8_15
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("Infinity")
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_unitsAre_370703____141cfc5f69(state, value_114, value_116, value_118, value_119)
                value_121 = value_120
                if not value_120:
                    value_122 = local_t2p_l3241_7e66dcc557_8
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l3242_1bd6788164_9
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l3243_a3f2d213e8_15
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell("+Infinity")
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_unitsAre_370703____141cfc5f69(state, value_123, value_125, value_127, value_128)
                    value_121 = value_129
                if value_121:
                    try:
                        if 0.0 == 0.0:
                            value_130 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_130 = 1.0 / 0.0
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
                value_131 = local_t2p_l3241_7e66dcc557_8
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l3242_1bd6788164_9
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l3243_a3f2d213e8_15
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("-Infinity")
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_unitsAre_370703____141cfc5f69(state, value_132, value_134, value_136, value_137)
                if value_138:
                    try:
                        value_139 = -(1.0)
                        if 0.0 == 0.0:
                            value_140 = float('nan') if value_139 == 0.0 or math.isnan(value_139) else math.copysign(float('inf'), value_139 * math.copysign(1.0, 0.0))
                        else:
                            value_140 = value_139 / 0.0
                        return value_140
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
                value_141 = local_t2p_l3241_7e66dcc557_8
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l3242_1bd6788164_9
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l3243_a3f2d213e8_15
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed(state, value_142, value_144, value_146)
                value_148 = not (value_147)
                if value_148:
                    try:
                        if 0.0 == 0.0:
                            value_149 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_149 = 0.0 / 0.0
                        return value_149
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
                value_150 = local_t2p_l3241_7e66dcc557_8
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150.get()
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l3242_1bd6788164_9
                value_153 = value_152
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                value_155 = local_t2p_l3243_a3f2d213e8_15
                value_156 = value_155
                if math.isnan(value_156):
                    value_156 = 0
                elif math.isinf(value_156):
                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                else:
                    value_156 = int(value_156)
                value_157 = int(value_156) & ((1 << 64) - 1)
                if value_154 < 0 or value_157 < value_154 or value_157 > len(value_151.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_158 = _roots.keep(bytearray())
                for value_159 in range(value_154, value_157):
                    value_160 = _roots.keep(value_151.cells[value_159].get())
                    if not (0 <= value_160 <= 65535) or int(value_160) != value_160:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_161 = int(value_160)
                    value_158.append(value_161 & 255)
                    value_158.append(value_161 >> 8)
                try:
                    value_162 = value_158.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                if not _t2p_decimal_literal(value_162):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_163 = float(value_162)
                return value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, local_t2p_l3267_09875f257f_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3267_09875f257f_0.get()
            value_3 = local_t2p_l3267_09875f257f_0.get()
            value_4 = value_2 == value_3
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l3267_09875f257f_0.get()
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 != value_7
                value_5 = value_8
            value_9 = value_5
            if value_5:
                value_10 = local_t2p_l3267_09875f257f_0.get()
                value_11 = -(1.0)
                if 0.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                else:
                    value_12 = value_11 / 0.0
                value_13 = value_10 != value_12
                value_9 = value_13
            _leaf_result = value_9
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3267_09875f257f_0, _leaf_result))

def fn_t2p_rt_core_ts_ceilNumber_374909____7e5ddde9d9(state, local_t2p_l3270_edac18ac07_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_ceilNumber_374909____7e5ddde9d9"
    with state._heap.frame(state, (local_t2p_l3270_edac18ac07_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3270_edac18ac07_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3270_edac18ac07_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l3270_edac18ac07_0.get()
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
                value_10 = local_t2p_l3270_edac18ac07_0.get()
                value_11 = local_t2p_l3270_edac18ac07_0.get()
                if 1.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 1.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_10 - value_12
                local_t2p_l3271_64631f0be1_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3270_edac18ac07_0.get()
                value_16 = value_15 > 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l3271_64631f0be1_13
                    value_19 = local_t2p_l3270_edac18ac07_0.get()
                    value_20 = value_18 != value_19
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = local_t2p_l3271_64631f0be1_13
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
                value_23 = local_t2p_l3271_64631f0be1_13
                value_24 = value_23 == 0.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l3270_edac18ac07_0.get()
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
                value_29 = local_t2p_l3271_64631f0be1_13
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

_linked_fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65 = False
def fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65(state, local_t2p_l3431_7efa26e397_0, local_t2p_l3432_b567047241_1):
    "Generated function: fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65"
    global _linked_fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isNaNCall_389170____46e31dee65 = True
    with state._heap.frame(state, (local_t2p_l3431_7efa26e397_0, local_t2p_l3432_b567047241_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3432_b567047241_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_7)
                local_t2p_l3433_3dfeed0be0_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3433_3dfeed0be0_8
                value_11 = local_t2p_l3433_3dfeed0be0_8
                value_12 = value_10 != value_11
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc = False
def fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc"
    global _linked_fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_realmJobCursor_401396____90cb21f41c.get()
            value_2 = state.global_t2p_rt_core_ts_realmJobs_401368____ef7ccace94.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = len(value_3.cells)
            value_5 = int(value_4) & ((1 << 64) - 1)
            value_6 = float(value_5)
            value_7 = value_1 < value_6
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484 = False
def fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484(state, local_t2p_l3530_97c4372161_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484"
    global _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484 = True
    with state._heap.frame(state, (local_t2p_l3530_97c4372161_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3531_6901c8c4f6_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l3531_6901c8c4f6_1
                            value_4 = state.global_t2p_rt_core_ts_realmEntryChecks_401489___6201dcfffa.get()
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
                                value_11 = state.global_t2p_rt_core_ts_realmEntryChecks_401489___6201dcfffa.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l3531_6901c8c4f6_1
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l3530_97c4372161_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_16.invoke(value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l3531_6901c8c4f6_1
                                value_20 = value_19 + 1.0
                                local_t2p_l3531_6901c8c4f6_1 = value_20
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

_linked_fn_t2p_rt_core_ts_jsFinishJobs_404797____2bc2d07143 = False
def fn_t2p_rt_core_ts_jsFinishJobs_404797____2bc2d07143(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsFinishJobs_404797____2bc2d07143"
    global _linked_fn_t2p_rt_core_ts_jsFinishJobs_404797____2bc2d07143, unit_232313f05355, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFinishJobs_404797____2bc2d07143:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFinishJobs_404797____2bc2d07143 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.get()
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
                value_3 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_5 = fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = state.global_t2p_rt_core_ts_realmExitInstalled_401586_1d0271e149.get()
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global_t2p_rt_core_ts_realmExit_401549____491f073863.get()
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
                        value_10 = fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_7f96586484(state, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsReleaseHostSession_4036_5f228e6c53(state)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e = False
def fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(7).value = "String"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayGlobalCache_14889____f67cd9091e = False
def fn_t2p_rt_core_ts_arrayGlobalCache_14889____f67cd9091e(state):
    "Generated function: fn_t2p_rt_core_ts_arrayGlobalCache_14889____f67cd9091e"
    global _linked_fn_t2p_rt_core_ts_arrayGlobalCache_14889____f67cd9091e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayGlobalCache_14889____f67cd9091e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayGlobalCache_14889____f67cd9091e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_indexedCollections_27959__26388ecf69(state):
    "Generated function: fn_t2p_rt_core_ts_indexedCollections_27959__26388ecf69"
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

def fn_t2p_rt_core_ts_sourceCallFrames_105143___8317705364(state):
    "Generated function: fn_t2p_rt_core_ts_sourceCallFrames_105143___8317705364"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l11_3de17e38ad_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l11_3de17e38ad_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed = False
def fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_271195_done___ini_665f1265ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_271195____b278295976(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769 = False
def fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_271426_done___ini_790db50769 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_271426____25283947a9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc = False
def fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_271802_done___ini_d0052e42dc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb = False
def fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272112_done___ini_862601acdb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f = False
def fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273257_done___ini_9f0fd6107f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb = False
def fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_274037_done___ini_09e34a5deb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_274037____c113079707(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d = False
def fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_274524_done___ini_3f66d4c69d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_274524____f02dcad104(state)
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

def fn_t2p_rt_core_ts_realmJobFinalizers_401450_08d3e841d8(state):
    "Generated function: fn_t2p_rt_core_ts_realmJobFinalizers_401450_08d3e841d8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24_80c640f929_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24_80c640f929_1)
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
