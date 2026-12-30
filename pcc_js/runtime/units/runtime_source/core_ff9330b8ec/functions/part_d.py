# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _key_comparison
from pcc_js.runtime import _descriptor_index
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed = False
def fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed(state, local_t2p_l807_11a7516021_0):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed"
    global _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed = True
    with state._heap.frame(state, (local_t2p_l807_11a7516021_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.get()
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                local_t2p_l808_fcfd6368a8_3 = value_3
                _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l807_11a7516021_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l808_fcfd6368a8_3
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke():
                        return unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04(state, capture0, capture1)
                    def clone():
                        value_11 = capture0.get()
                        value_12 = value_11.clone() if value_11 is not None else None
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _storage._copy_722c8d56560652(value_14, True)
                        value_16 = _Cell(value_15)
                        return value_10(value_13, value_16)
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04), (state, capture0, capture1,))
                value_17 = _roots.keep(value_10(value_6, value_9))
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

_linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1 = False
def fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, local_t2p_l809_89e6ac0d34_0):
    "Generated function: fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1"
    global _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1 = True
    with state._heap.frame(state, (local_t2p_l809_89e6ac0d34_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                value_3 = _storage._copy_ce16abd79699d0(value_2, False)
                local_t2p_l810_81e3dd0f30_3 = value_3
                _roots.scopes[-1].append(local_t2p_l810_81e3dd0f30_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l809_89e6ac0d34_0.get()
                value_6 = _storage._copy_ce16abd79699d0(value_5, False)
                state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.value = _storage._store_ce16abd79699d0(state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.value, value_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l810_81e3dd0f30_3
                value_8 = _storage._copy_ce16abd79699d0(value_7, False)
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

_linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2 = False
def fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, local_t2p_l846_4f06959680_0, local_t2p_l847_6e7a22aa7c_1):
    "Generated function: fn_t2p_rt_core_ts_newObject_16848____012781e5c2"
    global _linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2 = True
    with state._heap.frame(state, (local_t2p_l846_4f06959680_0, local_t2p_l847_6e7a22aa7c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l846_4f06959680_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l848_a567c30fd7_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l848_a567c30fd7_5)
                            value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l847_6e7a22aa7c_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_bd2038ed2e069f(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l849_f06c4e3c00_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l849_f06c4e3c00_13)
                            value_16 = value_15
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l850_0b696ecda2_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l850_0b696ecda2_17)
                            value_20 = value_19
                        value_21 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(value_4, "", "", value_8, value_9, 0.0, value_11, value_12, "", True, False, "", value_16, value_20))
                        local_t2p_l851_e0ba5d4a20_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l851_e0ba5d4a20_21)
                    value_24 = value_23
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

_linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110 = False
def fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110(state, local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110"
    global _linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110 = True
    with state._heap.frame(state, (local_t2p_l949_8b2ab5495f_0, local_t2p_l950_7de07bd2bf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l949_8b2ab5495f_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                local_t2p_l951_11288e5c97_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l951_11288e5c97_5.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                local_t2p_l952_472874aa9d_11 = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l952_472874aa9d_11
                value_14 = value_13 == 0.0
                if value_14:
                    try:
                        value_15 = -(1.0)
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
                value_16 = local_t2p_l952_472874aa9d_11
                value_17 = value_16 >= 8.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l949_8b2ab5495f_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l950_7de07bd2bf_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5(state, value_19, value_22)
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
            with _roots.heap.statement_context:
                value_24 = local_t2p_l950_7de07bd2bf_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 4
                if value_26:
                    try:
                        value_27 = local_t2p_l950_7de07bd2bf_1.get()
                        if value_27.tag != 4:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        local_t2p_l953_200146000a_28 = value_28
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l954_f29885f9c6_29 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_31 = local_t2p_l954_f29885f9c6_29
                                    value_32 = local_t2p_l952_472874aa9d_11
                                    value_33 = value_31 < value_32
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
                                        try:
                                            value_35 = local_t2p_l951_11288e5c97_5.get()
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            value_37 = local_t2p_l954_f29885f9c6_29
                                            value_38 = value_37
                                            if math.isnan(value_38):
                                                value_38 = 0
                                            elif math.isinf(value_38):
                                                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                            else:
                                                value_38 = int(value_38)
                                            value_39 = int(value_38) & ((1 << 64) - 1)
                                            if value_39 < 0 or value_39 >= len(value_36.cells):
                                                raise PortableFault(1, None)
                                            value_40 = value_36.cells[value_39].get()
                                            if value_40 is None:
                                                raise PortableFault(1, None)
                                            value_41 = value_40.get()
                                            value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                            value_43 = _storage._copy_722c8d56560652(value_42, False)
                                            local_t2p_l955_ed4038ec66_43 = value_43
                                            _roots.scopes[-1].append(local_t2p_l955_ed4038ec66_43)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_45 = local_t2p_l955_ed4038ec66_43
                                            value_46 = _storage._read_tag_722c8d56560652(value_45, _roots.operands[-1])
                                            value_47 = value_46 == 4
                                            value_48 = value_47
                                            if value_47:
                                                value_49 = local_t2p_l955_ed4038ec66_43
                                                if value_49.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49._read(0)
                                                value_51 = local_t2p_l953_200146000a_28
                                                value_52 = value_50 == value_51
                                                value_48 = value_52
                                            if value_48:
                                                def value_53():
                                                    nonlocal local_t2p_l952_472874aa9d_11, local_t2p_l953_200146000a_28, local_t2p_l954_f29885f9c6_29
                                                    with _roots.heap.statement_context:
                                                        value_54 = local_t2p_l954_f29885f9c6_29
                                                        return (value_54,)
                                                _forwarded = value_53()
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
                                        value_55 = local_t2p_l954_f29885f9c6_29
                                        value_56 = value_55 + 1.0
                                        local_t2p_l954_f29885f9c6_29 = value_56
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
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l950_7de07bd2bf_1.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _storage._read_tag_722c8d56560652(value_57, _roots.operands[-1])
                        value_59 = value_58 == 6
                        if value_59:
                            with _roots.heap.scope_context:
                                try:
                                    value_60 = local_t2p_l950_7de07bd2bf_1.get()
                                    if value_60.tag != 6:
                                        raise PortableFault(1, None)
                                    value_61 = value_60._read(0)
                                    local_t2p_l956_b36f784e82_61 = _roots.bind(_Cell(value_61))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l957_c869e195b8_62 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_64 = local_t2p_l957_c869e195b8_62
                                                value_65 = local_t2p_l952_472874aa9d_11
                                                value_66 = value_64 < value_65
                                                value_67 = value_66
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_67:
                                                break
                                            try:
                                                def value_68():
                                                    nonlocal local_t2p_l952_472874aa9d_11, local_t2p_l957_c869e195b8_62
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_69 = local_t2p_l951_11288e5c97_5.get()
                                                            if value_69 is None:
                                                                raise PortableFault(1, None)
                                                            value_70 = value_69.get()
                                                            value_71 = local_t2p_l957_c869e195b8_62
                                                            value_72 = value_71
                                                            if math.isnan(value_72):
                                                                value_72 = 0
                                                            elif math.isinf(value_72):
                                                                value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                                            else:
                                                                value_72 = int(value_72)
                                                            value_73 = int(value_72) & ((1 << 64) - 1)
                                                            if value_73 < 0 or value_73 >= len(value_70.cells):
                                                                raise PortableFault(1, None)
                                                            value_74 = value_70.cells[value_73].get()
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                                            value_77 = _storage._copy_722c8d56560652(value_76, False)
                                                            local_t2p_l958_98f1915cd5_77 = value_77
                                                            _roots.scopes[-1].append(local_t2p_l958_98f1915cd5_77)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_79 = local_t2p_l958_98f1915cd5_77
                                                            value_80 = _storage._read_tag_722c8d56560652(value_79, _roots.operands[-1])
                                                            value_81 = value_80 == 6
                                                            value_82 = value_81
                                                            if value_81:
                                                                value_83 = local_t2p_l958_98f1915cd5_77
                                                                if value_83.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_84 = value_83._read(0)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = local_t2p_l956_b36f784e82_61.get()
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = _reference_identity(value_84) == _reference_identity(value_85)
                                                                value_82 = value_86
                                                            if value_82:
                                                                with _roots.heap.statement_context:
                                                                    value_87 = local_t2p_l957_c869e195b8_62
                                                                    return (value_87,)
                                                            else:
                                                                pass
                                                _forwarded = value_68()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_88():
                                                    nonlocal local_t2p_l952_472874aa9d_11, local_t2p_l957_c869e195b8_62
                                                    try:
                                                        value_89 = local_t2p_l957_c869e195b8_62
                                                        value_90 = value_89 + 1.0
                                                        local_t2p_l957_c869e195b8_62 = value_90
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_88()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        else:
                            pass
            try:
                value_91 = -(1.0)
                return value_91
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

_linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6 = False
def fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6"
    global _linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6 = True
    with state._heap.frame(state, (local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.get_value(local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                        value_8 = value_7 == 4
                        if value_8:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l1072_381d99d455_1.get()
                                _stmt_stack[-1].append(value_9)
                                if value_9.tag != 4:
                                    raise PortableFault(1, None)
                                value_10 = value_9._read(0)
                                value_11 = value_10 == "length"
                                if value_11:
                                    with _roots.heap.statement_context:
                                        value_12 = local_t2p_l1071_f0f9021633_0.get()
                                        _stmt_stack[-1].append(value_12)
                                        if value_12.tag != 5:
                                            raise PortableFault(1, None)
                                        value_13 = value_12._read(0)
                                        value_14 = _roots.keep(len(value_13.encode('utf-16-le')) // 2)
                                        value_15 = int(value_14) & ((1 << 64) - 1)
                                        value_16 = float(value_15)
                                        if 4.0 == 0.0:
                                            value_17 = float('nan') if value_16 == 0.0 or math.isnan(value_16) else math.copysign(float('inf'), value_16 * math.copysign(1.0, 4.0))
                                        else:
                                            value_17 = value_16 / 4.0
                                        value_18 = value_17
                                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                                        _stmt_stack[-1].append(value_19)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_19)
                                        return value_19
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l1072_381d99d455_1.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20.tag != 4:
                                    raise PortableFault(1, None)
                                value_21 = value_20._read(0)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_22)
                                local_t2p_l1073_d3f4cd62d8_23 = value_23
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1073_d3f4cd62d8_23
                                value_26 = value_25 >= 0.0
                                value_27 = value_26
                                if value_26:
                                    value_28 = local_t2p_l1073_d3f4cd62d8_23
                                    value_29 = local_t2p_l1071_f0f9021633_0.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29.tag != 5:
                                        raise PortableFault(1, None)
                                    value_30 = value_29._read(0)
                                    value_31 = _roots.keep(len(value_30.encode('utf-16-le')) // 2)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    value_33 = float(value_32)
                                    if 4.0 == 0.0:
                                        value_34 = float('nan') if value_33 == 0.0 or math.isnan(value_33) else math.copysign(float('inf'), value_33 * math.copysign(1.0, 4.0))
                                    else:
                                        value_34 = value_33 / 4.0
                                    value_35 = value_28 < value_34
                                    value_27 = value_35
                                if value_27:
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l1071_f0f9021633_0.get()
                                        _stmt_stack[-1].append(value_36)
                                        if value_36.tag != 5:
                                            raise PortableFault(1, None)
                                        value_37 = value_36._read(0)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = local_t2p_l1073_d3f4cd62d8_23
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l1073_d3f4cd62d8_23
                                        value_44 = value_43 + 1.0
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_40, value_42, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        _roots.operands[0].append(value_46)
                                        return value_46
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_47 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_50, value_53, value_56)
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
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                value_60 = value_59 == 4
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                        value_63 = value_62 == 4
                        if value_63:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l1071_f0f9021633_0.get()
                                _stmt_stack[-1].append(value_64)
                                if value_64.tag != 4:
                                    raise PortableFault(1, None)
                                value_65 = value_64._read(0)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = local_t2p_l1072_381d99d455_1.get()
                                _stmt_stack[-1].append(value_67)
                                if value_67.tag != 4:
                                    raise PortableFault(1, None)
                                value_68 = value_67._read(0)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_stringMember_158280____df141acf9c(state, value_66, value_69)
                                _stmt_stack[-1].append(value_70)
                                _roots.operands[0].append(value_70)
                                return value_70
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_71 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_74, value_77, value_80)
                        _stmt_stack[-1].append(value_81)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _storage._read_tag_722c8d56560652(value_82, _roots.operands[-1])
                value_84 = value_83 == 6
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_85 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _storage._copy_722c8d56560652(value_92, False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_88, value_91, value_94)
                        _stmt_stack[-1].append(value_95)
                        _roots.operands[0].append(value_95)
                        return value_95
                    except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _storage._read_tag_722c8d56560652(value_96, _roots.operands[-1])
                value_98 = value_97 == 8
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state)
                        _stmt_stack[-1].append(value_99)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _storage._copy_722c8d56560652(value_107, False)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_103, value_106, value_109)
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
                value_111 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _storage._read_tag_722c8d56560652(value_111, _roots.operands[-1])
                value_113 = value_112 == 3
                if value_113:
                    _stmt_stack.append([])
                    try:
                        value_114 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _storage._copy_722c8d56560652(value_118, False)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _storage._copy_722c8d56560652(value_121, False)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_117, value_120, value_123)
                        _stmt_stack[-1].append(value_124)
                        _roots.operands[0].append(value_124)
                        return value_124
                    except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _storage._read_tag_722c8d56560652(value_125, _roots.operands[-1])
                value_127 = value_126 == 2
                if value_127:
                    _stmt_stack.append([])
                    try:
                        value_128 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _storage._copy_722c8d56560652(value_132, False)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _storage._copy_722c8d56560652(value_135, False)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_131, value_134, value_137)
                        _stmt_stack[-1].append(value_138)
                        _roots.operands[0].append(value_138)
                        return value_138
                    except (_Return, _Thrown) as _stmt_error:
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
                value_139 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _storage._read_tag_722c8d56560652(value_139, _roots.operands[-1])
                value_141 = value_140 == 0
                value_142 = value_141
                if not value_141:
                    value_143 = local_t2p_l1071_f0f9021633_0.get()
                    _stmt_stack[-1].append(value_143)
                    value_144 = _storage._read_tag_722c8d56560652(value_143, _roots.operands[-1])
                    value_145 = value_144 == 1
                    value_142 = value_145
                if value_142:
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l1071_f0f9021633_0.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l1072_381d99d455_1.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _storage._copy_722c8d56560652(value_149, False)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(True)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_eb829ee37b31.fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, value_148, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
                        _roots.operands[0].append(value_153)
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
                value_154 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_154)
                value_155 = _storage._copy_722c8d56560652(value_154, False)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l1072_381d99d455_1.get()
                _stmt_stack[-1].append(value_157)
                value_158 = _storage._copy_722c8d56560652(value_157, False)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _storage._copy_722c8d56560652(value_160, False)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_156, value_159, value_162)
                _stmt_stack[-1].append(value_163)
                _roots.operands[0].append(value_163)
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

def fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636(state, local_t2p_l1074_a84142884e_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636"
    with state._heap.frame(state, (local_t2p_l1074_a84142884e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1074_a84142884e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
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
            try:
                value_5 = local_t2p_l1074_a84142884e_0.get()
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                local_t2p_l1075_ffeb29e619_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1075_ffeb29e619_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1075_ffeb29e619_9
                value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                value_13 = value_12 == 5
                if value_13:
                    try:
                        value_14 = local_t2p_l1075_ffeb29e619_9
                        if value_14.tag != 5:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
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
                value_16 = local_t2p_l1075_ffeb29e619_9
                value_17 = _storage._read_tag_bd2038ed2e069f(value_16, _roots.operands[-1])
                value_18 = value_17 == 4
                if value_18:
                    try:
                        value_19 = local_t2p_l1075_ffeb29e619_9
                        if value_19.tag != 4:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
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
                value_21 = local_t2p_l1075_ffeb29e619_9
                value_22 = _storage._read_tag_bd2038ed2e069f(value_21, _roots.operands[-1])
                value_23 = value_22 == 7
                if value_23:
                    try:
                        value_24 = local_t2p_l1075_ffeb29e619_9
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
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
                value_26 = local_t2p_l1075_ffeb29e619_9
                value_27 = _storage._read_tag_bd2038ed2e069f(value_26, _roots.operands[-1])
                value_28 = value_27 == 9
                if value_28:
                    try:
                        value_29 = local_t2p_l1075_ffeb29e619_9
                        if value_29.tag != 9:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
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
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1075_ffeb29e619_9
                value_32 = _storage._read_tag_bd2038ed2e069f(value_31, _roots.operands[-1])
                value_33 = value_32 == 10
                if value_33:
                    try:
                        value_34 = local_t2p_l1075_ffeb29e619_9
                        if value_34.tag != 10:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        return value_35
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
                value_36 = local_t2p_l1075_ffeb29e619_9
                value_37 = _storage._read_tag_bd2038ed2e069f(value_36, _roots.operands[-1])
                value_38 = value_37 == 11
                if value_38:
                    try:
                        value_39 = local_t2p_l1075_ffeb29e619_9
                        if value_39.tag != 11:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        return value_40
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
                value_41 = local_t2p_l1075_ffeb29e619_9
                value_42 = _storage._read_tag_bd2038ed2e069f(value_41, _roots.operands[-1])
                value_43 = value_42 == 8
                if value_43:
                    try:
                        value_44 = local_t2p_l1075_ffeb29e619_9
                        if value_44.tag != 8:
                            raise PortableFault(1, None)
                        value_45 = value_44._read(0)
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

def fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f"
    with state._heap.frame(state, (local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1142_1894439895_2.get()
                local_t2p_l1143_8eebfb4069_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1144_c87b11c899_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l1144_c87b11c899_5
                            value_8 = value_7 < 4.0
                            value_9 = value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            try:
                                value_10 = local_t2p_l1143_8eebfb4069_4
                                if 256.0 == 0.0:
                                    value_11 = float('nan')
                                else:
                                    try:
                                        value_11 = math.fmod(value_10, 256.0)
                                    except ValueError:
                                        value_11 = float('nan')
                                local_t2p_l1145_410750a4d8_11 = value_11
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_13 = None
                                try:
                                    value_15 = local_t2p_l1140_d1dba124eb_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_14 = value_16
                                except PortableFault as value_17:
                                    value_13 = value_17
                                    value_14 = None
                                value_18 = local_t2p_l1141_7fa8b14fcb_1.get()
                                value_19 = local_t2p_l1144_c87b11c899_5
                                value_20 = value_18 + value_19
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                value_23 = local_t2p_l1145_410750a4d8_11
                                if value_13 is not None:
                                    raise value_13
                                if value_22 < 0 or value_22 >= len(value_14.cells):
                                    raise PortableFault(1, None)
                                value_14.cells[value_22].value = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_24 = local_t2p_l1143_8eebfb4069_4
                                value_25 = local_t2p_l1145_410750a4d8_11
                                value_26 = value_24 - value_25
                                if 256.0 == 0.0:
                                    value_27 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, 256.0))
                                else:
                                    value_27 = value_26 / 256.0
                                local_t2p_l1143_8eebfb4069_4 = value_27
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
                                value_28 = local_t2p_l1144_c87b11c899_5
                                value_29 = value_28 + 1.0
                                local_t2p_l1144_c87b11c899_5 = value_29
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

_linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea = False
def fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea"
    global _linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea = True
    with state._heap.frame(state, (local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1175_28e549dce9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1175_28e549dce9_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_bd2038ed2e069f(value_10, _roots.operands[-1])
                    value_12 = value_11 == 33
                    value_6 = value_12
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_13 = local_t2p_l1175_28e549dce9_0.get()
                            if value_13.tag != 7:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                            if value_16.tag != 33:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            local_t2p_l1177_430b8f22ad_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l1177_430b8f22ad_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l1177_430b8f22ad_17
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l1177_430b8f22ad_17
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1176_0132ea759c_1.get()
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_73e301235121.fn_t2p_rt_core_ts_viewNumber_52439____6771415307(state, value_22, value_24)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, value_20, value_26)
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
                value_28 = local_t2p_l1175_28e549dce9_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1176_0132ea759c_1.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_73e301235121.fn_t2p_rt_core_ts_numberKey_64285____d577227c50(state, value_32)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_34)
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

_linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca = False
def fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, local_t2p_l1241_07ee27cf61_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca"
    global _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca = True
    with state._heap.frame(state, (local_t2p_l1241_07ee27cf61_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1241_07ee27cf61_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l1241_07ee27cf61_0.get()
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
                    value_11 = value_10 != 3
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: array freeze needs array storage")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l1241_07ee27cf61_0.get()
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                    if value_19.tag != 3:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(2)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_15 = value_21
                except PortableFault as value_22:
                    value_14 = value_22
                    value_15 = None
                if value_14 is not None:
                    raise value_14
                value_15._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l1241_07ee27cf61_0.get()
                    if value_25.tag != 7:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
                    if value_28.tag != 3:
                        raise PortableFault(1, None)
                    value_29 = value_28._read(2)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    value_24 = value_30
                except PortableFault as value_31:
                    value_23 = value_31
                    value_24 = None
                if value_23 is not None:
                    raise value_23
                value_24._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = None
                try:
                    value_34 = local_t2p_l1241_07ee27cf61_0.get()
                    if value_34.tag != 7:
                        raise PortableFault(1, None)
                    value_35 = value_34._read(0)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                    if value_37.tag != 3:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(2)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_33 = value_39
                except PortableFault as value_40:
                    value_32 = value_40
                    value_33 = None
                if value_32 is not None:
                    raise value_32
                value_33._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = None
                try:
                    value_43 = local_t2p_l1241_07ee27cf61_0.get()
                    if value_43.tag != 7:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_42 = value_45
                except PortableFault as value_46:
                    value_41 = value_46
                    value_42 = None
                if value_41 is not None:
                    raise value_41
                value_42._cell(9).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1242_d079ed5c2a_46 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_48 = local_t2p_l1242_d079ed5c2a_46
                            value_49 = local_t2p_l1241_07ee27cf61_0.get()
                            if value_49.tag != 7:
                                raise PortableFault(1, None)
                            value_50 = value_49._read(0)
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_54 = len(value_53.cells)
                            value_55 = int(value_54) & ((1 << 64) - 1)
                            value_56 = float(value_55)
                            value_57 = value_48 < value_56
                            value_58 = value_57
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_58:
                            break
                        try:
                            try:
                                value_59 = None
                                try:
                                    value_61 = local_t2p_l1241_07ee27cf61_0.get()
                                    if value_61.tag != 7:
                                        raise PortableFault(1, None)
                                    value_62 = value_61._read(0)
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    value_66 = local_t2p_l1242_d079ed5c2a_46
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
                                    value_69 = value_65.cells[value_68].get()
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_60 = value_70
                                except PortableFault as value_71:
                                    value_59 = value_71
                                    value_60 = None
                                if value_59 is not None:
                                    raise value_59
                                value_60._cell(7).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l1241_07ee27cf61_0.get()
                                _stmt_stack[-1].append(value_72)
                                if value_72.tag != 7:
                                    raise PortableFault(1, None)
                                value_73 = value_72._read(0)
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                _stmt_stack[-1].append(value_75)
                                if value_75 is None:
                                    raise PortableFault(1, None)
                                value_76 = value_75.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l1242_d079ed5c2a_46
                                value_78 = value_77
                                if math.isnan(value_78):
                                    value_78 = 0
                                elif math.isinf(value_78):
                                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                else:
                                    value_78 = int(value_78)
                                value_79 = int(value_78) & ((1 << 64) - 1)
                                if value_79 < 0 or value_79 >= len(value_76.cells):
                                    raise PortableFault(1, None)
                                value_80 = value_76.cells[value_79].get()
                                _stmt_stack[-1].append(value_80)
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                                value_83 = not (value_82)
                                if value_83:
                                    try:
                                        value_84 = None
                                        try:
                                            value_86 = local_t2p_l1241_07ee27cf61_0.get()
                                            if value_86.tag != 7:
                                                raise PortableFault(1, None)
                                            value_87 = value_86._read(0)
                                            if value_87 is None:
                                                raise PortableFault(1, None)
                                            value_88 = value_87.get()
                                            value_89 = (value_88._fields[3].get() if value_88._addressed & (1 << 3) else value_88._fields[3])
                                            if value_89 is None:
                                                raise PortableFault(1, None)
                                            value_90 = value_89.get()
                                            value_91 = local_t2p_l1242_d079ed5c2a_46
                                            value_92 = value_91
                                            if math.isnan(value_92):
                                                value_92 = 0
                                            elif math.isinf(value_92):
                                                value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                            else:
                                                value_92 = int(value_92)
                                            value_93 = int(value_92) & ((1 << 64) - 1)
                                            if value_93 < 0 or value_93 >= len(value_90.cells):
                                                raise PortableFault(1, None)
                                            value_94 = value_90.cells[value_93].get()
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_85 = value_95
                                        except PortableFault as value_96:
                                            value_84 = value_96
                                            value_85 = None
                                        if value_84 is not None:
                                            raise value_84
                                        value_85._cell(6).value = False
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
                                value_97 = local_t2p_l1242_d079ed5c2a_46
                                value_98 = value_97 + 1.0
                                local_t2p_l1242_d079ed5c2a_46 = value_98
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

def fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, local_t2p_l1269_3d3f5a42c0_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43"
    with state._heap.frame(state, (local_t2p_l1269_3d3f5a42c0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1269_3d3f5a42c0_0.get()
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
                value_5 = local_t2p_l1269_3d3f5a42c0_0.get()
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
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1269_3d3f5a42c0_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("IsArray")
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_19)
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
            try:
                value_21 = local_t2p_l1269_3d3f5a42c0_0.get()
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
                value_25 = _storage._read_tag_bd2038ed2e069f(value_24, None)
                value_26 = value_25 == 3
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

_linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf = False
def fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, local_t2p_l1291_6c83bfb5c3_0, local_t2p_l1292_b7f473c893_1, local_t2p_l1293_d1227a5353_2, local_t2p_l1294_54ab7f0ac5_3, local_t2p_l1295_bfe53dcffb_4, local_t2p_l1296_9c730cf0af_5):
    "Generated function: fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf"
    global _linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf = True
    with state._heap.frame(state, (local_t2p_l1291_6c83bfb5c3_0, local_t2p_l1292_b7f473c893_1, local_t2p_l1293_d1227a5353_2, local_t2p_l1294_54ab7f0ac5_3, local_t2p_l1295_bfe53dcffb_4, local_t2p_l1296_9c730cf0af_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1291_6c83bfb5c3_0.get()
                value_12 = value_11
                value_13 = local_t2p_l1296_9c730cf0af_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = value_13
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1294_54ab7f0ac5_3.get()
                value_16 = value_15
                value_17 = local_t2p_l1293_d1227a5353_2.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (value_12, value_14, value_16, value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_10, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = value_21
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_22,))
                _stmt_stack[-1].append(value_23)
                local_t2p_l1297_92a6578337_23 = value_23
                _roots.scopes[-1].append(local_t2p_l1297_92a6578337_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1297_92a6578337_23
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1291_6c83bfb5c3_0.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1292_b7f473c893_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_27, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1294_54ab7f0ac5_3.get()
                if value_33:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l1298_908198bfe8_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l1298_908198bfe8_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l1298_908198bfe8_34
                            value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                            value_38 = value_37 == 7
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l1298_908198bfe8_34
                                    if value_39.tag != 7:
                                        raise PortableFault(1, None)
                                    value_40 = value_39._read(0)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l1297_92a6578337_23
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(True)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_41, value_42, value_45, value_46, value_47, value_48)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_50 = local_t2p_l1297_92a6578337_23
                            if value_50.tag != 7:
                                raise PortableFault(1, None)
                            value_51 = value_50._read(0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("prototype")
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l1298_908198bfe8_34
                            value_55 = _storage._copy_722c8d56560652(value_54, False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(False)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(True)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(False)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_52, value_53, value_56, value_57, value_58, value_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l1295_bfe53dcffb_4.get()
                            value_62 = not (value_61)
                            if value_62:
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l1297_92a6578337_23
                                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("sloppy source function")
                                    _stmt_stack[-1].append(value_66)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_67 = _Cell("caller")
                                            value_68 = _Cell("arguments")
                                            value_69 = _Vector([value_67, value_68], 2)
                                            local_t2p_l1299_edf5fcfe9a_69 = _roots.bind(_Cell(value_69))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_71 = _roots.keep(local_t2p_l1299_edf5fcfe9a_69)
                                        value_72 = value_71
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3(state, value_65, value_66, value_73)
                                    _stmt_stack[-1].append(value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l1297_92a6578337_23
                                    value_76 = _storage._copy_722c8d56560652(value_75, False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_78 = _Cell("toPrimitive")
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell("toStringTag")
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("hasInstance")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _roots.keep(_Vector([value_80, value_83, value_86], 3))
                                            local_t2p_l1300_e1827f414e_87 = _roots.bind(_Cell(value_87))
                                        value_89 = _roots.keep(local_t2p_l1300_e1827f414e_87)
                                        value_90 = value_89
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_77, value_91)
                                    _stmt_stack[-1].append(value_92)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l1297_92a6578337_23
                value_94 = _storage._copy_722c8d56560652(value_93, False)
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b = False
def fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b(state, local_t2p_l1361_81e2d0bbaa_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b"
    global _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b = True
    with state._heap.frame(state, (local_t2p_l1361_81e2d0bbaa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l1361_81e2d0bbaa_0.get()
                state.global_t2p_rt_core_ts_scopeCompiler_76515____ff5d822d32.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4 = False
def fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, local_t2p_l1421_7a7f85c6ff_0, local_t2p_l1422_0c1ef68a4a_1, local_t2p_l1423_b61c97da51_2, local_t2p_l1424_668479c746_3, local_t2p_l1425_1dcc05f7da_4):
    "Generated function: fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4"
    global _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4 = True
    with state._heap.frame(state, (local_t2p_l1421_7a7f85c6ff_0, local_t2p_l1422_0c1ef68a4a_1, local_t2p_l1423_b61c97da51_2, local_t2p_l1424_668479c746_3, local_t2p_l1425_1dcc05f7da_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1425_1dcc05f7da_4.get()
                value_7 = value_6 == ""
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: source host function needs its original text")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1421_7a7f85c6ff_0.get()
                value_15 = value_14
                value_16 = local_t2p_l1423_b61c97da51_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1424_668479c746_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = value_18
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1425_1dcc05f7da_4.get()
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_15, value_17, value_19, value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_13, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1426_ff7fc8d328_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1426_ff7fc8d328_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1421_7a7f85c6ff_0.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1422_0c1ef68a4a_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_27, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1426_ff7fc8d328_24
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_34)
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

_linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5 = False
def fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, local_t2p_l1431_9c67c33386_0, local_t2p_l1432_f66f0d12da_1, local_t2p_l1433_0edc1c16a8_2):
    "Generated function: fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5"
    global _linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5 = True
    with state._heap.frame(state, (local_t2p_l1431_9c67c33386_0, local_t2p_l1432_f66f0d12da_1, local_t2p_l1433_0edc1c16a8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1431_9c67c33386_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1432_f66f0d12da_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1433_0edc1c16a8_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, value_5, value_9, value_12)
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

_linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414 = False
def fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414(state, local_t2p_l1438_abc0c0ef06_0, local_t2p_l1439_1cd52adf1f_1, local_t2p_l1440_c582685831_2):
    "Generated function: fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414"
    global _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414 = True
    with state._heap.frame(state, (local_t2p_l1438_abc0c0ef06_0, local_t2p_l1439_1cd52adf1f_1, local_t2p_l1440_c582685831_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1438_abc0c0ef06_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1439_1cd52adf1f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1440_c582685831_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, value_5, value_9, value_12)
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

_linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21 = False
def fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21(state, local_t2p_l1507_9728d5a870_0):
    "Generated function: fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21"
    global _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21 = True
    with state._heap.frame(state, (local_t2p_l1507_9728d5a870_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l1507_9728d5a870_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l1507_9728d5a870_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l1508_b6b480bde9_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1508_b6b480bde9_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l1508_b6b480bde9_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 10
                            value_14 = value_13
                            if value_13:
                                value_15 = local_t2p_l1508_b6b480bde9_9
                                if value_15.tag != 10:
                                    raise PortableFault(1, None)
                                value_16 = value_15._read(3)
                                value_17 = value_16 == ""
                                value_14 = value_17
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l1507_9728d5a870_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18.tag != 7:
                                        raise PortableFault(1, None)
                                    value_19 = value_18._read(0)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_20, value_21)
                                    local_t2p_l1509_b53483743d_22 = value_22
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_24 = local_t2p_l1509_b53483743d_22
                                    value_25 = value_24 >= 0.0
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l1509_b53483743d_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_27 = local_t2p_l1507_9728d5a870_0.get()
                                                    if value_27.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_28 = value_27._read(0)
                                                    if value_28 is None:
                                                        raise PortableFault(1, None)
                                                    value_29 = value_28.get()
                                                    value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                                                    if value_30 is None:
                                                        raise PortableFault(1, None)
                                                    value_31 = value_30.get()
                                                    value_32 = local_t2p_l1509_b53483743d_22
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
                                                    local_t2p_l1510_6138a3bfe8_35 = value_35
                                                    _roots.scopes[-1].append(local_t2p_l1510_6138a3bfe8_35)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l1510_6138a3bfe8_35
                                                    if value_37 is None:
                                                        raise PortableFault(1, None)
                                                    value_38 = value_37.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                                                    value_40 = not (value_39)
                                                    value_41 = value_40
                                                    if value_40:
                                                        value_42 = local_t2p_l1510_6138a3bfe8_35
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                                                        value_45 = not (value_44)
                                                        value_41 = value_45
                                                    value_46 = value_41
                                                    if value_41:
                                                        value_47 = local_t2p_l1510_6138a3bfe8_35
                                                        if value_47 is None:
                                                            raise PortableFault(1, None)
                                                        value_48 = value_47.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _storage._read_tag_722c8d56560652(value_49, _roots.operands[-1])
                                                        value_51 = value_50 == 7
                                                        value_46 = value_51
                                                    if value_46:
                                                        with _roots.heap.statement_context:
                                                            value_52 = local_t2p_l1510_6138a3bfe8_35
                                                            if value_52 is None:
                                                                raise PortableFault(1, None)
                                                            value_53 = value_52.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                            _stmt_stack[-1].append(value_55)
                                                            _roots.operands[0].append(value_55)
                                                            return (value_55,)
                                                    else:
                                                        pass
                                        _forwarded = value_26()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                            else:
                                pass
                else:
                    pass
            try:
                value_56 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_57,))
                _roots.operands[0].append(value_58)
                return value_58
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

_linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78 = False
def fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78(state, local_t2p_l1514_fb6db232c5_0, local_t2p_l1515_03dadc0f6a_1, local_t2p_l1516_06f61a9aa2_2, local_t2p_l1517_e1e7112b94_3):
    "Generated function: fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78"
    global _linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78 = True
    with state._heap.frame(state, (local_t2p_l1514_fb6db232c5_0, local_t2p_l1515_03dadc0f6a_1, local_t2p_l1516_06f61a9aa2_2, local_t2p_l1517_e1e7112b94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1514_fb6db232c5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1517_e1e7112b94_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1518_a18278d261_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1518_a18278d261_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1516_06f61a9aa2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1518_a18278d261_11
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1515_03dadc0f6a_1.get()
                _stmt_stack[-1].append(value_16)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_17 = value_13.invoke(value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l1519_3a6d5b8c39_17 = value_17
                _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1519_3a6d5b8c39_17
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 == 7
                if value_21:
                    value_23 = local_t2p_l1519_3a6d5b8c39_17
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l1518_a18278d261_11
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_22 = value_26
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

_linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd = False
def fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd(state, local_t2p_l1634_7cf79ce4ca_0, local_t2p_l1635_2082b84d04_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd"
    global _linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd = True
    with state._heap.frame(state, (local_t2p_l1634_7cf79ce4ca_0, local_t2p_l1635_2082b84d04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1634_7cf79ce4ca_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1635_2082b84d04_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, value_5, value_7)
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

_linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694 = False
def fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694(state, local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, local_t2p_l1753_86c471d44f_2, local_t2p_l1754_c6fa8987d4_3, local_t2p_l1755_fd2098fd46_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694"
    global _linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694 = True
    with state._heap.frame(state, (local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, local_t2p_l1753_86c471d44f_2, local_t2p_l1754_c6fa8987d4_3, local_t2p_l1755_fd2098fd46_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1751_5e65aafe8c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 7
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l1753_86c471d44f_2.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                    value_12 = value_11 != 7
                    value_9 = value_12
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: computed method needs an object and callable")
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
                value_15 = local_t2p_l1753_86c471d44f_2.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1752_a379a55461_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1754_c6fa8987d4_3.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16(state, value_17, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1754_c6fa8987d4_3.get()
                value_25 = value_24 == "get"
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1751_5e65aafe8c_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26.tag != 7:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l1752_a379a55461_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1753_86c471d44f_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_35)
                        state._heap.poll()
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l1755_fd2098fd46_4.get()
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_28, value_31, value_34, value_36, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l1754_c6fa8987d4_3.get()
                        value_41 = value_40 == "set"
                        if value_41:
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l1751_5e65aafe8c_0.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42.tag != 7:
                                    raise PortableFault(1, None)
                                value_43 = value_42._read(0)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l1752_a379a55461_1.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _storage._copy_722c8d56560652(value_45, False)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_48)
                                state._heap.poll()
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l1753_86c471d44f_2.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _storage._copy_722c8d56560652(value_50, False)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l1755_fd2098fd46_4.get()
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_44, value_47, value_49, value_52, value_54)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_56 = local_t2p_l1751_5e65aafe8c_0.get()
                                _stmt_stack[-1].append(value_56)
                                if value_56.tag != 7:
                                    raise PortableFault(1, None)
                                value_57 = value_56._read(0)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l1752_a379a55461_1.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = _storage._copy_722c8d56560652(value_59, False)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l1753_86c471d44f_2.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _storage._copy_722c8d56560652(value_62, False)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l1755_fd2098fd46_4.get()
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(True)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(True)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_58, value_61, value_64, value_66, value_67, value_68)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89 = False
def fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89(state, local_t2p_l1770_1bbe12fe52_0, local_t2p_l1771_dbf24c329b_1):
    "Generated function: fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89"
    global _linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89, unit_51fda80c043a, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89 = True
    with state._heap.frame(state, (local_t2p_l1770_1bbe12fe52_0, local_t2p_l1771_dbf24c329b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1771_dbf24c329b_1.get()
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
                local_t2p_l1772_72bdba7adb_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1772_72bdba7adb_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l1773_d2f56b3abe_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1773_d2f56b3abe_10)
                    value_13 = value_12
                local_t2p_l1774_3bfeff7585_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l1772_72bdba7adb_8
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 == 7
                if value_17:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l1772_72bdba7adb_8
                            value_19 = _storage._copy_722c8d56560652(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l1775_97ccce7152_21 = _roots.bind(_Cell(value_21))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l1776_f2ca7f733e_22 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_24 = local_t2p_l1776_f2ca7f733e_22
                                        value_25 = local_t2p_l1775_97ccce7152_21.get()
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
                                            nonlocal local_t2p_l1776_f2ca7f733e_22
                                            with _roots.heap.statement_context:
                                                value_33 = local_t2p_l1775_97ccce7152_21.get()
                                                _stmt_stack[-1].append(value_33)
                                                if value_33 is None:
                                                    raise PortableFault(1, None)
                                                value_34 = value_33.get()
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = local_t2p_l1776_f2ca7f733e_22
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
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _storage._read_tag_722c8d56560652(value_38, _roots.operands[-1])
                                                value_40 = value_39 == 6
                                                if value_40:
                                                    with _roots.heap.statement_context:
                                                        value_41 = local_t2p_l1774_3bfeff7585_13.get()
                                                        _stmt_stack[-1].append(value_41)
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = local_t2p_l1775_97ccce7152_21.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        if value_43 is None:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = local_t2p_l1776_f2ca7f733e_22
                                                        value_46 = value_45
                                                        if math.isnan(value_46):
                                                            value_46 = 0
                                                        elif math.isinf(value_46):
                                                            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                                        else:
                                                            value_46 = int(value_46)
                                                        value_47 = int(value_46) & ((1 << 64) - 1)
                                                        if value_47 < 0 or value_47 >= len(value_44.cells):
                                                            raise PortableFault(1, None)
                                                        value_48 = value_44.cells[value_47].get()
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = value_42.capacity
                                                        try:
                                                            value_42.cells.append(_Cell(value_49))
                                                            value_51 = len(value_42.cells)
                                                            value_42.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                                            if value_42.capacity != value_50:
                                                                value_42.owner = object()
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
                                        def value_52():
                                            nonlocal local_t2p_l1776_f2ca7f733e_22
                                            try:
                                                value_53 = local_t2p_l1776_f2ca7f733e_22
                                                value_54 = value_53 + 1.0
                                                local_t2p_l1776_f2ca7f733e_22 = value_54
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_52()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1774_3bfeff7585_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_56)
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

_linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8 = False
def fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, local_t2p_l1817_f1d8fe27b6_0, local_t2p_l1818_e739cb0fcb_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8"
    global _linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8 = True
    with state._heap.frame(state, (local_t2p_l1817_f1d8fe27b6_0, local_t2p_l1818_e739cb0fcb_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _key_comparison.same(local_t2p_l1817_f1d8fe27b6_0, local_t2p_l1818_e739cb0fcb_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1817_f1d8fe27b6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1818_e739cb0fcb_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 3
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1817_f1d8fe27b6_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 3:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = local_t2p_l1817_f1d8fe27b6_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 3:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        value_14 = value_11 != value_13
                        if value_14:
                            try:
                                value_15 = local_t2p_l1818_e739cb0fcb_1.get()
                                if value_15.tag != 3:
                                    raise PortableFault(1, None)
                                value_16 = value_15._read(0)
                                value_17 = local_t2p_l1818_e739cb0fcb_1.get()
                                if value_17.tag != 3:
                                    raise PortableFault(1, None)
                                value_18 = value_17._read(0)
                                value_19 = value_16 != value_18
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
                        value_20 = local_t2p_l1817_f1d8fe27b6_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20.tag != 3:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        value_22 = value_21 == 0.0
                        value_23 = value_22
                        if value_22:
                            value_24 = local_t2p_l1818_e739cb0fcb_1.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24.tag != 3:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = value_25 == 0.0
                            value_23 = value_26
                        if value_23:
                            try:
                                value_27 = local_t2p_l1817_f1d8fe27b6_0.get()
                                if value_27.tag != 3:
                                    raise PortableFault(1, None)
                                value_28 = value_27._read(0)
                                if value_28 == 0.0:
                                    value_29 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_28))
                                else:
                                    value_29 = 1.0 / value_28
                                value_30 = local_t2p_l1818_e739cb0fcb_1.get()
                                if value_30.tag != 3:
                                    raise PortableFault(1, None)
                                value_31 = value_30._read(0)
                                if value_31 == 0.0:
                                    value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_31))
                                else:
                                    value_32 = 1.0 / value_31
                                value_33 = value_29 == value_32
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
                value_34 = local_t2p_l1817_f1d8fe27b6_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1818_e739cb0fcb_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_36, value_39)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72 = False
def fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, local_t2p_l1914_35bf4bfbae_0):
    "Generated function: fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72"
    global _linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72, unit_524762336638
    if not _linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        _linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72 = True
    with state._heap.frame(state, (local_t2p_l1914_35bf4bfbae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1914_35bf4bfbae_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1915_3f4f0d543f_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1915_3f4f0d543f_5)
                    value_8 = value_7
                local_t2p_l1916_6e9684e532_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1916_6e9684e532_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1916_6e9684e532_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l1916_6e9684e532_8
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
                local_t2p_l1917_77e9bf6a1a_22 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1917_77e9bf6a1a_22
                if value_24:
                    value_25 = 1.0
                else:
                    value_25 = 0.0
                local_t2p_l1918_cd59199580_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_27 = _Vector([], 0)
                        local_t2p_l1919_245eb2d1b6_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1919_245eb2d1b6_27)
                    value_30 = value_29
                local_t2p_l1920_54b69cf605_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l1918_cd59199580_25
                local_t2p_l1921_250bb7ad7b_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = local_t2p_l1916_6e9684e532_8
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = local_t2p_l1918_cd59199580_25
                value_40 = value_38 - value_39
                if 4.0 == 0.0:
                    value_41 = float('nan')
                else:
                    try:
                        value_41 = math.fmod(value_40, 4.0)
                    except ValueError:
                        value_41 = float('nan')
                local_t2p_l1922_623a4edd21_41 = value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1923_213ce400fc_42 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_44 = local_t2p_l1922_623a4edd21_41
                        value_45 = value_44 > 0.0
                        value_46 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_46:
                        break
                    try:
                        try:
                            value_47 = local_t2p_l1923_213ce400fc_42
                            value_48 = value_47 * 10.0
                            value_49 = local_t2p_l1916_6e9684e532_8
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = local_t2p_l1921_250bb7ad7b_32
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
                            value_55 = value_48 + value_54
                            value_56 = value_55 - 48.0
                            local_t2p_l1923_213ce400fc_42 = value_56
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_57 = local_t2p_l1921_250bb7ad7b_32
                            value_58 = value_57 + 1.0
                            local_t2p_l1921_250bb7ad7b_32 = value_58
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_59 = local_t2p_l1922_623a4edd21_41
                            value_60 = value_59 - 1.0
                            local_t2p_l1922_623a4edd21_41 = value_60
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
                value_61 = local_t2p_l1921_250bb7ad7b_32
                value_62 = local_t2p_l1918_cd59199580_25
                value_63 = value_61 > value_62
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l1920_54b69cf605_30.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(1.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1923_213ce400fc_42
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_65, value_66, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l1920_54b69cf605_30.value = value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_70 = local_t2p_l1921_250bb7ad7b_32
                        value_71 = local_t2p_l1916_6e9684e532_8
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        value_73 = len(value_72.cells)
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
                        try:
                            value_78 = local_t2p_l1916_6e9684e532_8
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            value_80 = local_t2p_l1921_250bb7ad7b_32
                            value_81 = value_80
                            if math.isnan(value_81):
                                value_81 = 0
                            elif math.isinf(value_81):
                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                            else:
                                value_81 = int(value_81)
                            value_82 = int(value_81) & ((1 << 64) - 1)
                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                raise PortableFault(1, None)
                            value_83 = value_79.cells[value_82].get()
                            value_84 = value_83 - 48.0
                            value_85 = value_84 * 1000.0
                            value_86 = local_t2p_l1916_6e9684e532_8
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_88 = local_t2p_l1921_250bb7ad7b_32
                            value_89 = value_88 + 1.0
                            value_90 = value_89
                            if math.isnan(value_90):
                                value_90 = 0
                            elif math.isinf(value_90):
                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                            else:
                                value_90 = int(value_90)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            if value_91 < 0 or value_91 >= len(value_87.cells):
                                raise PortableFault(1, None)
                            value_92 = value_87.cells[value_91].get()
                            value_93 = value_92 - 48.0
                            value_94 = value_93 * 100.0
                            value_95 = value_85 + value_94
                            value_96 = local_t2p_l1916_6e9684e532_8
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = local_t2p_l1921_250bb7ad7b_32
                            value_99 = value_98 + 2.0
                            value_100 = value_99
                            if math.isnan(value_100):
                                value_100 = 0
                            elif math.isinf(value_100):
                                value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                            else:
                                value_100 = int(value_100)
                            value_101 = int(value_100) & ((1 << 64) - 1)
                            if value_101 < 0 or value_101 >= len(value_97.cells):
                                raise PortableFault(1, None)
                            value_102 = value_97.cells[value_101].get()
                            value_103 = value_102 - 48.0
                            value_104 = value_103 * 10.0
                            value_105 = value_95 + value_104
                            value_106 = local_t2p_l1916_6e9684e532_8
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            value_108 = local_t2p_l1921_250bb7ad7b_32
                            value_109 = value_108 + 3.0
                            value_110 = value_109
                            if math.isnan(value_110):
                                value_110 = 0
                            elif math.isinf(value_110):
                                value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                            else:
                                value_110 = int(value_110)
                            value_111 = int(value_110) & ((1 << 64) - 1)
                            if value_111 < 0 or value_111 >= len(value_107.cells):
                                raise PortableFault(1, None)
                            value_112 = value_107.cells[value_111].get()
                            value_113 = value_105 + value_112
                            value_114 = value_113 - 48.0
                            local_t2p_l1923_213ce400fc_42 = value_114
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_115 = local_t2p_l1920_54b69cf605_30.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(10000.0)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l1923_213ce400fc_42
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_116, value_117, value_119)
                            _stmt_stack[-1].append(value_120)
                            local_t2p_l1920_54b69cf605_30.value = value_120
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_121 = local_t2p_l1921_250bb7ad7b_32
                            value_122 = value_121 + 4.0
                            local_t2p_l1921_250bb7ad7b_32 = value_122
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
                with _roots.heap.scope_context:
                    try:
                        value_123 = local_t2p_l1917_77e9bf6a1a_22
                        value_124 = local_t2p_l1920_54b69cf605_30.get()
                        value_125 = unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(value_123, value_124)
                        local_t2p_l1924_9bae484bcf_125 = _roots.bind(_Cell(value_125))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l1924_9bae484bcf_125)
                    value_128 = value_127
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

_linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1 = False
def fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1(state, local_t2p_l2036_27cc9f395a_0):
    "Generated function: fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1"
    global _linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1 = True
    with state._heap.frame(state, (local_t2p_l2036_27cc9f395a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2036_27cc9f395a_0.get()
                value_3 = state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b.get()
                value_4 = value_2 == value_3
                if value_4:
                    try:
                        value_5 = state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820.get()
                        _roots.operands[0].append(value_5)
                        return value_5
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
                        value_6 = local_t2p_l2036_27cc9f395a_0.get()
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l2037_9cbfb3c1ef_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l2037_9cbfb3c1ef_9)
                    value_12 = value_11
                local_t2p_l2038_28969877e9_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2038_28969877e9_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2038_28969877e9_12
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 >= 32.0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l2038_28969877e9_12
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_25 <= 131072.0
                    value_20 = value_26
                if value_20:
                    try:
                        value_27 = local_t2p_l2036_27cc9f395a_0.get()
                        state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b.value = value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_28 = local_t2p_l2038_28969877e9_12
                        state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820.value = value_28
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
                value_29 = local_t2p_l2038_28969877e9_12
                _roots.operands[0].append(value_29)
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

_linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef = False
def fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, local_t2p_l2056_5152425bb9_0, local_t2p_l2057_144e9cf091_1):
    "Generated function: fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef"
    global _linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef = True
    with state._heap.frame(state, (local_t2p_l2056_5152425bb9_0, local_t2p_l2057_144e9cf091_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: the RegExp source runtime has not been linked")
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

_linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081 = False
def fn_t2p_rt_core_ts_stringSubstring_169873____f543297081(state, local_t2p_l2137_bb41b57ae8_0, local_t2p_l2138_70ba8f31e4_1):
    "Generated function: fn_t2p_rt_core_ts_stringSubstring_169873____f543297081"
    global _linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081 = True
    with state._heap.frame(state, (local_t2p_l2137_bb41b57ae8_0, local_t2p_l2138_70ba8f31e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2137_bb41b57ae8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("substring")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2139_af7692fc3a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2139_af7692fc3a_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2138_70ba8f31e4_1.get()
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
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2139_af7692fc3a_7
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_15, value_16, value_22)
                local_t2p_l2140_a332380b36_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2138_70ba8f31e4_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l2141_f343ed8047_28 = value_28
                _roots.scopes[-1].append(local_t2p_l2141_f343ed8047_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l2141_f343ed8047_28
                value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                value_32 = value_31 == 0
                if value_32:
                    value_34 = local_t2p_l2139_af7692fc3a_7
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = len(value_35.cells)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    value_38 = float(value_37)
                    value_33 = value_38
                else:
                    value_39 = local_t2p_l2141_f343ed8047_28
                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_41)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(0.0)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l2139_af7692fc3a_7
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = len(value_46.cells)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    value_49 = float(value_48)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_43, value_44, value_50)
                    value_33 = value_51
                local_t2p_l2142_9ddc4df635_51 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2140_a332380b36_23
                value_54 = local_t2p_l2142_9ddc4df635_51
                value_55 = value_53 < value_54
                if value_55:
                    value_57 = local_t2p_l2139_af7692fc3a_7
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l2140_a332380b36_23
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l2142_9ddc4df635_51
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_58, value_60, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_56 = value_63
                else:
                    value_64 = local_t2p_l2139_af7692fc3a_7
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2142_9ddc4df635_51
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l2140_a332380b36_23
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_65, value_67, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_56 = value_70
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

_linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5 = False
def fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5(state, local_t2p_l2650_281953fed8_0, local_t2p_l2651_f2b469e316_1):
    "Generated function: fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5"
    global _linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5 = True
    with state._heap.frame(state, (local_t2p_l2650_281953fed8_0, local_t2p_l2651_f2b469e316_1,)) as _roots:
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
                        value_5 = local_t2p_l2650_281953fed8_0.get()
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
                        local_t2p_l2652_4b7793be90_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l2652_4b7793be90_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2653_ba879553c1_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2653_ba879553c1_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2653_ba879553c1_15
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
                local_t2p_l2654_20bcddf4ad_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2654_20bcddf4ad_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l2654_20bcddf4ad_23 = 0.0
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
                value_27 = local_t2p_l2654_20bcddf4ad_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l2654_20bcddf4ad_23 = 9007199254740991.0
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
                value_29 = local_t2p_l2654_20bcddf4ad_23
                value_30 = value_29 == 0.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l2653_ba879553c1_15
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("length")
                        _stmt_stack[-1].append(value_34)
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        state._heap.poll()
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_33, value_34, value_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        state._heap.poll()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l2653_ba879553c1_15
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l2655_b827e3bef0_44 = value_44
                _roots.scopes[-1].append(local_t2p_l2655_b827e3bef0_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2653_ba879553c1_15
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2654_20bcddf4ad_23
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(0.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(1.0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(0.0)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, value_48, value_50, value_51, value_52, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l2653_ba879553c1_15
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("length")
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l2654_20bcddf4ad_23
                value_60 = value_59 - 1.0
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
                _stmt_stack[-1].append(value_62)
                state._heap.poll()
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_57, value_58, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l2655_b827e3bef0_44
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248 = False
def fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, local_t2p_l2709_eb56a9f3e5_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248"
    global _linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248 = True
    with state._heap.frame(state, (local_t2p_l2709_eb56a9f3e5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2709_eb56a9f3e5_0.get()
                if 2.0 == 0.0:
                    value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 2.0))
                else:
                    value_3 = value_2 / 2.0
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_4)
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

_linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7 = False
def fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7(state, local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1):
    "Generated function: fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7"
    global _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7 = True
    with state._heap.frame(state, (local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2893_68e7608564_0.get()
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
                value_7 = local_t2p_l2893_68e7608564_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 7
                if value_9:
                    try:
                        value_10 = local_t2p_l2893_68e7608564_0.get()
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
                value_12 = _Cell("t2p: Object.prototype.valueOf primitive boxing is not translated yet")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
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

_linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326 = False
def fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326(state, local_t2p_l3008_50fe057c14_0, local_t2p_l3009_cb549b8a5f_1):
    "Generated function: fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326"
    global _linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326 = True
    with state._heap.frame(state, (local_t2p_l3008_50fe057c14_0, local_t2p_l3009_cb549b8a5f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3009_cb549b8a5f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3010_fc6055190d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3010_fc6055190d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3010_fc6055190d_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.isExtensible called on non-object")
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
                value_13 = local_t2p_l3010_fc6055190d_6
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d = False
def fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, local_t2p_l3011_99f9ac30b2_0, local_t2p_l3012_3c7a8a014d_1):
    "Generated function: fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d"
    global _linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d = True
    with state._heap.frame(state, (local_t2p_l3011_99f9ac30b2_0, local_t2p_l3012_3c7a8a014d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3011_99f9ac30b2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l3011_99f9ac30b2_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                            value_10 = _storage._copy_bd2038ed2e069f(value_9, False)
                            local_t2p_l3013_f9a436be0f_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l3013_f9a436be0f_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l3013_f9a436be0f_10
                            value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                            value_14 = value_13 == 1
                            if value_14:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l3013_f9a436be0f_10
                                    if value_15.tag != 1:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(0)
                                    _stmt_stack[-1].append(value_16)
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                                    value_19 = not (value_18)
                                    if value_19:
                                        def value_20():
                                            with _roots.heap.statement_context:
                                                value_21 = local_t2p_l3012_3c7a8a014d_1.get()
                                                value_22 = "Cannot perform '" + value_21
                                                value_23 = value_22 + "' on a proxy that has been revoked"
                                                value_24 = _Cell(value_23)
                                                _stmt_stack[-1].append(value_24)
                                                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
                                                _stmt_stack[-1].append(value_25)
                                        value_20()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_26 = local_t2p_l3013_f9a436be0f_10
                                    if value_26.tag != 1:
                                        raise PortableFault(1, None)
                                    value_27 = value_26._read(0)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("t2p: missing private Proxy state")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_28)
                _stmt_stack[-1].append(value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_30)
                        state._heap.poll()
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_31)
                        state._heap.poll()
                        value_32 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(value_30, value_31, False, False, False))
                        local_t2p_l3014_68ab9c2383_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l3014_68ab9c2383_32)
                    value_35 = value_34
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

_linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93 = False
def fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93(state, local_t2p_l3018_a7e44a007d_0, local_t2p_l3019_6d383f1730_1):
    "Generated function: fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93"
    global _linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93 = True
    with state._heap.frame(state, (local_t2p_l3018_a7e44a007d_0, local_t2p_l3019_6d383f1730_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3018_a7e44a007d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3019_6d383f1730_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3020_c46e945e50_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3020_c46e945e50_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3020_c46e945e50_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                local_t2p_l3021_769c770f1d_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3021_769c770f1d_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3020_c46e945e50_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                local_t2p_l3022_f46c52d41d_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3022_f46c52d41d_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3022_f46c52d41d_18
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3019_6d383f1730_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25.tag
                value_27 = value_26 != 0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l3019_6d383f1730_1.get()
                        value_29 = "t2p: Proxy " + value_28
                        value_30 = value_29 + " trap execution needs its native invariant profile"
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_31)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l3021_769c770f1d_13
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131 = False
def fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, local_t2p_l3080_6973538dc5_0, local_t2p_l3081_1a27c7a923_1):
    "Generated function: fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131"
    global _linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131 = True
    with state._heap.frame(state, (local_t2p_l3080_6973538dc5_0, local_t2p_l3081_1a27c7a923_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3080_6973538dc5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("getOwnPropertyDescriptor")
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3082_3eefb7a175_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3082_3eefb7a175_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l3082_3eefb7a175_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                local_t2p_l3083_336ea40e31_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3083_336ea40e31_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = local_t2p_l3082_3eefb7a175_7
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                local_t2p_l3084_f685f97cf2_17 = value_17
                _roots.scopes[-1].append(local_t2p_l3084_f685f97cf2_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3084_f685f97cf2_17
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("getOwnPropertyDescriptor")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l3085_63f9d12ae0_23 = value_23
                _roots.scopes[-1].append(local_t2p_l3085_63f9d12ae0_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l3085_63f9d12ae0_23
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        state._heap.poll()
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        with _roots.heap.scope_context:
                            try:
                                value_30 = local_t2p_l3083_336ea40e31_12
                                value_31 = _storage._copy_722c8d56560652(value_30, False)
                                value_32 = _Cell(value_31)
                                value_33 = local_t2p_l3081_1a27c7a923_1.get()
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                value_35 = _Cell(value_34)
                                value_36 = _Vector([value_32, value_35], 2)
                                local_t2p_l3086_892418af40_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l3086_892418af40_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_29, value_40)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l3085_63f9d12ae0_23
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l3084_f685f97cf2_17
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        value_48 = local_t2p_l3083_336ea40e31_12
                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                        value_50 = _Cell(value_49)
                        value_51 = local_t2p_l3081_1a27c7a923_1.get()
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        value_53 = _Cell(value_52)
                        value_54 = _Vector([value_50, value_53], 2)
                        local_t2p_l3087_7b0a48139a_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l3087_7b0a48139a_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_47, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l3088_7b8e00f3dc_59 = value_59
                _roots.scopes[-1].append(local_t2p_l3088_7b8e00f3dc_59)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3089_6c67b09c7d_60 = "'getOwnPropertyDescriptor' on proxy: trap "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l3081_1a27c7a923_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_64)
                value_66 = "'" + value_65
                value_67 = value_66 + "'"
                local_t2p_l3090_17efc0000e_67 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l3088_7b8e00f3dc_59
                value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                value_71 = value_70 != 7
                value_72 = value_71
                if value_71:
                    value_73 = local_t2p_l3088_7b8e00f3dc_59
                    value_74 = _storage._read_tag_722c8d56560652(value_73, _roots.operands[-1])
                    value_75 = value_74 != 0
                    value_72 = value_75
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l3089_6c67b09c7d_60
                        value_77 = value_76 + "returned neither object nor undefined for property "
                        value_78 = local_t2p_l3090_17efc0000e_67
                        value_79 = value_77 + value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_80)
                        _stmt_stack[-1].append(value_81)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_84 = local_t2p_l3083_336ea40e31_12
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l3081_1a27c7a923_1.get()
                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_86, value_89], 2)
                        local_t2p_l3091_0ba2c82943_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l3091_0ba2c82943_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_83, value_94)
                _stmt_stack[-1].append(value_95)
                local_t2p_l3092_494ca6ec88_95 = value_95
                _roots.scopes[-1].append(local_t2p_l3092_494ca6ec88_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l3088_7b8e00f3dc_59
                value_98 = _storage._read_tag_722c8d56560652(value_97, _roots.operands[-1])
                value_99 = value_98 == 0
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l3092_494ca6ec88_95
                        value_101 = _storage._read_tag_722c8d56560652(value_100, _roots.operands[-1])
                        value_102 = value_101 == 0
                        if value_102:
                            try:
                                value_103 = local_t2p_l3088_7b8e00f3dc_59
                                value_104 = _storage._copy_722c8d56560652(value_103, False)
                                _roots.operands[0].append(value_104)
                                return value_104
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
                        value_105 = local_t2p_l3092_494ca6ec88_95
                        value_106 = _storage._copy_722c8d56560652(value_105, False)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("configurable")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110)
                        value_112 = not (value_111)
                        if value_112:
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l3089_6c67b09c7d_60
                                value_114 = value_113 + "returned undefined for property "
                                value_115 = local_t2p_l3090_17efc0000e_67
                                value_116 = value_114 + value_115
                                value_117 = value_116 + " which is non-configurable in the proxy target"
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_118)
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
                        value_120 = local_t2p_l3083_336ea40e31_12
                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_122)
                        value_124 = not (value_123)
                        if value_124:
                            _stmt_stack.append([])
                            try:
                                value_125 = local_t2p_l3089_6c67b09c7d_60
                                value_126 = value_125 + "returned undefined for property "
                                value_127 = local_t2p_l3090_17efc0000e_67
                                value_128 = value_126 + value_127
                                value_129 = value_128 + " which exists in the non-extensible proxy target"
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_130)
                                _stmt_stack[-1].append(value_131)
                                _roots.operands[0].append(value_131)
                                return value_131
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_132 = local_t2p_l3088_7b8e00f3dc_59
                        value_133 = _storage._copy_722c8d56560652(value_132, False)
                        _roots.operands[0].append(value_133)
                        return value_133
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
                value_134 = local_t2p_l3083_336ea40e31_12
                value_135 = _storage._copy_722c8d56560652(value_134, False)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_136)
                local_t2p_l3093_cf4d473430_137 = value_137
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l3088_7b8e00f3dc_59
                value_140 = _storage._copy_722c8d56560652(value_139, False)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_141)
                _stmt_stack[-1].append(value_142)
                local_t2p_l3094_66de9611a2_142 = value_142
                _roots.scopes[-1].append(local_t2p_l3094_66de9611a2_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_144)
                local_t2p_l3095_86cc3503ae_144 = value_144
                _roots.scopes[-1].append(local_t2p_l3095_86cc3503ae_144)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l3094_66de9611a2_142
                value_147 = _storage._copy_722c8d56560652(value_146, False)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("get")
                _stmt_stack[-1].append(value_149)
                value_150 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_148, value_149)
                value_151 = value_150
                if not value_150:
                    value_152 = local_t2p_l3094_66de9611a2_142
                    value_153 = _storage._copy_722c8d56560652(value_152, False)
                    _stmt_stack[-1].append(value_153)
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = _Cell("set")
                    _stmt_stack[-1].append(value_155)
                    value_156 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_154, value_155)
                    value_151 = value_156
                if value_151:
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l3095_86cc3503ae_144
                        value_158 = _storage._copy_722c8d56560652(value_157, False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell("get")
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l3094_66de9611a2_142
                        value_162 = _storage._copy_722c8d56560652(value_161, False)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell("get")
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, value_160, value_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l3095_86cc3503ae_144
                        value_169 = _storage._copy_722c8d56560652(value_168, False)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("set")
                        _stmt_stack[-1].append(value_171)
                        value_172 = local_t2p_l3094_66de9611a2_142
                        value_173 = _storage._copy_722c8d56560652(value_172, False)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell("set")
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_174, value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_170, value_171, value_177)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = local_t2p_l3095_86cc3503ae_144
                        value_180 = _storage._copy_722c8d56560652(value_179, False)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell("value")
                        _stmt_stack[-1].append(value_182)
                        value_183 = local_t2p_l3094_66de9611a2_142
                        value_184 = _storage._copy_722c8d56560652(value_183, False)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell("value")
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_181, value_182, value_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l3095_86cc3503ae_144
                        value_191 = _storage._copy_722c8d56560652(value_190, False)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell("writable")
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l3094_66de9611a2_142
                        value_195 = _storage._copy_722c8d56560652(value_194, False)
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("writable")
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_196, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_199)
                        value_201 = value_200
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                        _stmt_stack[-1].append(value_202)
                        state._heap.poll()
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_192, value_193, value_203)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_205 = local_t2p_l3095_86cc3503ae_144
                value_206 = _storage._copy_722c8d56560652(value_205, False)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("enumerable")
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l3094_66de9611a2_142
                value_210 = _storage._copy_722c8d56560652(value_209, False)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("enumerable")
                _stmt_stack[-1].append(value_212)
                value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_211, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_214)
                value_216 = value_215
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                _stmt_stack[-1].append(value_217)
                state._heap.poll()
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_207, value_208, value_218)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_220 = local_t2p_l3094_66de9611a2_142
                value_221 = _storage._copy_722c8d56560652(value_220, False)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell("configurable")
                _stmt_stack[-1].append(value_223)
                value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_222, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_225)
                local_t2p_l3096_f84b64351e_226 = value_226
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_228 = local_t2p_l3095_86cc3503ae_144
                value_229 = _storage._copy_722c8d56560652(value_228, False)
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell("configurable")
                _stmt_stack[-1].append(value_231)
                value_232 = local_t2p_l3096_f84b64351e_226
                value_233 = value_232
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_233,))
                _stmt_stack[-1].append(value_234)
                state._heap.poll()
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_230, value_231, value_235)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_237 = local_t2p_l3092_494ca6ec88_95
                value_238 = _storage._copy_722c8d56560652(value_237, False)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l3095_86cc3503ae_144
                value_241 = _storage._copy_722c8d56560652(value_240, False)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = local_t2p_l3093_cf4d473430_137
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, value_239, value_242, value_244)
                value_246 = not (value_245)
                if value_246:
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l3089_6c67b09c7d_60
                        value_248 = value_247 + "returned descriptor for property "
                        value_249 = local_t2p_l3090_17efc0000e_67
                        value_250 = value_248 + value_249
                        value_251 = value_250 + " that is incompatible with the existing property in the proxy target"
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_252)
                        _stmt_stack[-1].append(value_253)
                        _roots.operands[0].append(value_253)
                        return value_253
                    except (_Return, _Thrown) as _stmt_error:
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
                value_254 = local_t2p_l3096_f84b64351e_226
                value_255 = not (value_254)
                if value_255:
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l3092_494ca6ec88_95
                        value_257 = _storage._read_tag_722c8d56560652(value_256, _roots.operands[-1])
                        value_258 = value_257 == 0
                        value_259 = value_258
                        if not value_258:
                            value_260 = local_t2p_l3092_494ca6ec88_95
                            value_261 = _storage._copy_722c8d56560652(value_260, False)
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell("configurable")
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_262, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_265)
                            value_259 = value_266
                        if value_259:
                            _stmt_stack.append([])
                            try:
                                value_267 = local_t2p_l3089_6c67b09c7d_60
                                value_268 = value_267 + "reported non-configurability for property "
                                value_269 = local_t2p_l3090_17efc0000e_67
                                value_270 = value_268 + value_269
                                value_271 = value_270 + " which is either non-existent or configurable in the proxy target"
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_272)
                                _stmt_stack[-1].append(value_273)
                                _roots.operands[0].append(value_273)
                                return value_273
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_274 = local_t2p_l3095_86cc3503ae_144
                        value_275 = _storage._copy_722c8d56560652(value_274, False)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell("writable")
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_276, value_277)
                        value_279 = value_278
                        if value_278:
                            value_280 = local_t2p_l3095_86cc3503ae_144
                            value_281 = _storage._copy_722c8d56560652(value_280, False)
                            _stmt_stack[-1].append(value_281)
                            value_282 = _Cell(value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell("writable")
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_282, value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_285)
                            value_287 = not (value_286)
                            value_279 = value_287
                        value_288 = value_279
                        if value_279:
                            value_289 = local_t2p_l3092_494ca6ec88_95
                            value_290 = _storage._copy_722c8d56560652(value_289, False)
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell("writable")
                            _stmt_stack[-1].append(value_292)
                            value_293 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_291, value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_294)
                            value_288 = value_295
                        if value_288:
                            _stmt_stack.append([])
                            try:
                                value_296 = local_t2p_l3089_6c67b09c7d_60
                                value_297 = value_296 + "reported non-configurable and non-writable for property "
                                value_298 = local_t2p_l3090_17efc0000e_67
                                value_299 = value_297 + value_298
                                value_300 = value_299 + " which is non-configurable, writable in the proxy target"
                                value_301 = _Cell(value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_301)
                                _stmt_stack[-1].append(value_302)
                                _roots.operands[0].append(value_302)
                                return value_302
                            except (_Return, _Thrown) as _stmt_error:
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
                value_303 = local_t2p_l3095_86cc3503ae_144
                value_304 = _storage._copy_722c8d56560652(value_303, False)
                _roots.operands[0].append(value_304)
                return value_304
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

_linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01 = False
def fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01 = True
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
                value_3 = _Cell("at")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc = False
def fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc = True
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
                value_3 = _Cell("indexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388 = False
def fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388 = True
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
                value_3 = _Cell("toLowerCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2 = False
def fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2 = True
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
                value_3 = _Cell("toLocaleLowerCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f), (state, ))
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

_linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3 = False
def fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3(state, local_t2p_l3364_5f23bf9acb_0, local_t2p_l3365_7063b1b2c3_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3"
    global _linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3 = True
    with state._heap.frame(state, (local_t2p_l3364_5f23bf9acb_0, local_t2p_l3365_7063b1b2c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3364_5f23bf9acb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3365_7063b1b2c3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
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

_linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6 = False
def fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6(state, local_t2p_l3405_f997643c6c_0, local_t2p_l3406_c12c44ca88_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6"
    global _linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6 = True
    with state._heap.frame(state, (local_t2p_l3405_f997643c6c_0, local_t2p_l3406_c12c44ca88_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3405_f997643c6c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3406_c12c44ca88_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71 = False
def fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71(state, local_t2p_l3407_f5d51500ec_0, local_t2p_l3408_40c663f92a_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71"
    global _linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71 = True
    with state._heap.frame(state, (local_t2p_l3407_f5d51500ec_0, local_t2p_l3408_40c663f92a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor WeakMap requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c = False
def fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c(state, local_t2p_l3464_8349e618b6_0, local_t2p_l3465_85793c6c64_1):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c = True
    with state._heap.frame(state, (local_t2p_l3464_8349e618b6_0, local_t2p_l3465_85793c6c64_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3464_8349e618b6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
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
                value_7 = local_t2p_l3464_8349e618b6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3466_787f682176_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3466_787f682176_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3466_787f682176_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3465_85793c6c64_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_13, value_16)
                local_t2p_l3467_f6af81faf5_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3467_f6af81faf5_17
                value_20 = value_19 >= 0.0
                if value_20:
                    value_22 = local_t2p_l3466_787f682176_10
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3467_f6af81faf5_17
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
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_21 = value_30
                else:
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_31)
                    value_21 = value_31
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

_linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f = False
def fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f(state, local_t2p_l3497_dbeb274dfe_0, local_t2p_l3498_c54e159bfa_1):
    "Generated function: fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f"
    global _linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f = True
    with state._heap.frame(state, (local_t2p_l3497_dbeb274dfe_0, local_t2p_l3498_c54e159bfa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3497_dbeb274dfe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("keys")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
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
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3497_dbeb274dfe_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("map-keys")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_10, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545 = False
def fn_t2p_rt_core_ts_mapEntries_311626____858903f545(state, local_t2p_l3501_7d55688a56_0, local_t2p_l3502_b90e8677f0_1):
    "Generated function: fn_t2p_rt_core_ts_mapEntries_311626____858903f545"
    global _linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545 = True
    with state._heap.frame(state, (local_t2p_l3501_7d55688a56_0, local_t2p_l3502_b90e8677f0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3501_7d55688a56_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("entries")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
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
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3501_7d55688a56_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("map-entries")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_10, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c = False
def fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c(state, local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1):
    "Generated function: fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c"
    global _linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c = True
    with state._heap.frame(state, (local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3504_3c974b26ad_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3505_0ef5cbbeff_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3505_0ef5cbbeff_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3503_b2e1ac67d3_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("add")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3505_0ef5cbbeff_6
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3505_0ef5cbbeff_6
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_13, value_16, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l3503_b2e1ac67d3_0.get()
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _roots.operands[0].append(value_22)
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

_linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da = False
def fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, local_t2p_l3685_ddfc131af5_0, local_t2p_l3686_d5620d9a93_1):
    "Generated function: fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da"
    global _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da = True
    with state._heap.frame(state, (local_t2p_l3685_ddfc131af5_0, local_t2p_l3686_d5620d9a93_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3686_d5620d9a93_1.get()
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
                local_t2p_l3687_2ba5ad0a65_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3687_2ba5ad0a65_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3686_d5620d9a93_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3688_073cd97c23_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3688_073cd97c23_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3688_073cd97c23_13
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 != 7
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l3688_073cd97c23_13
                    value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                    value_21 = value_20 != 1
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l3688_073cd97c23_13
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013(state, value_24)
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
                value_26 = local_t2p_l3687_2ba5ad0a65_8
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 != 7
                if value_28:
                    try:
                        value_29 = local_t2p_l3687_2ba5ad0a65_8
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
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l3687_2ba5ad0a65_8
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._read_tag_bd2038ed2e069f(value_34, _roots.operands[-1])
                value_36 = value_35 == 1
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l3685_ddfc131af5_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l3687_2ba5ad0a65_8
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("setPrototypeOf")
                                _stmt_stack[-1].append(value_43)
                                value_44 = fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l3688_073cd97c23_13
                                value_47 = _storage._copy_722c8d56560652(value_46, False)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _roots.keep(_Vector([value_45, value_48], 2))
                                local_t2p_l3689_84e1075ce4_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l3689_84e1075ce4_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, value_39, value_53)
                        _stmt_stack[-1].append(value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = local_t2p_l3687_2ba5ad0a65_8
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _roots.operands[0].append(value_56)
                        return value_56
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
                value_57 = local_t2p_l3687_2ba5ad0a65_8
                if value_57.tag != 7:
                    raise PortableFault(1, None)
                value_58 = value_57._read(0)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l3688_073cd97c23_13
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_61, value_64)
                if value_65:
                    try:
                        value_66 = local_t2p_l3687_2ba5ad0a65_8
                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                        _roots.operands[0].append(value_67)
                        return value_67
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
                value_68 = local_t2p_l3687_2ba5ad0a65_8
                if value_68.tag != 7:
                    raise PortableFault(1, None)
                value_69 = value_68._read(0)
                _stmt_stack[-1].append(value_69)
                value_70 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _reference_identity(value_69) == _reference_identity(value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = _Cell("Immutable prototype object 'Object.prototype' cannot have their prototype set")
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_72)
                        _stmt_stack[-1].append(value_73)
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
                value_74 = local_t2p_l3687_2ba5ad0a65_8
                if value_74.tag != 7:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                _stmt_stack[-1].append(value_77)
                value_78 = _storage._read_tag_bd2038ed2e069f(value_77, _roots.operands[-1])
                value_79 = value_78 == 35
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = _Cell("Immutable prototype object '#<Window>' cannot have their prototype set")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_80)
                        _stmt_stack[-1].append(value_81)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l3687_2ba5ad0a65_8
                if value_82.tag != 7:
                    raise PortableFault(1, None)
                value_83 = value_82._read(0)
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = (value_84._fields[6].get() if value_84._addressed & (1 << 6) else value_84._fields[6])
                _stmt_stack[-1].append(value_85)
                value_86 = _storage._read_tag_bd2038ed2e069f(value_85, _roots.operands[-1])
                value_87 = value_86 == 36
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = _Cell("Immutable prototype object '#<EventTarget>' cannot have their prototype set")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_88)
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
                value_90 = local_t2p_l3687_2ba5ad0a65_8
                if value_90.tag != 7:
                    raise PortableFault(1, None)
                value_91 = value_90._read(0)
                _stmt_stack[-1].append(value_91)
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _stmt_stack[-1].append(value_92)
                value_93 = (value_92._fields[9].get() if value_92._addressed & (1 << 9) else value_92._fields[9])
                value_94 = not (value_93)
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l3687_2ba5ad0a65_8
                        if value_95.tag != 7:
                            raise PortableFault(1, None)
                        value_96 = value_95._read(0)
                        _stmt_stack[-1].append(value_96)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = (value_97._fields[6].get() if value_97._addressed & (1 << 6) else value_97._fields[6])
                        _stmt_stack[-1].append(value_98)
                        value_99 = _storage._read_tag_bd2038ed2e069f(value_98, _roots.operands[-1])
                        value_100 = value_99 == 30
                        if value_100:
                            value_101 = "[object Module] is not extensible"
                        else:
                            value_101 = "#<Object> is not extensible"
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        _roots.operands[0].append(value_103)
                        return value_103
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l3688_073cd97c23_13
                value_105 = _storage._copy_722c8d56560652(value_104, False)
                local_t2p_l3690_f85fe5c0f9_105 = _roots.bind(_Cell(value_105))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_107 = local_t2p_l3690_f85fe5c0f9_105.get()
                        value_108 = _storage._read_tag_722c8d56560652(value_107, None)
                        value_109 = value_108 == 7
                        value_110 = value_109
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_110:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_111 = local_t2p_l3690_f85fe5c0f9_105.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = _storage._copy_722c8d56560652(value_111, False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l3687_2ba5ad0a65_8
                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_113, value_116)
                            if value_117:
                                _stmt_stack.append([])
                                try:
                                    value_118 = _Cell("Cyclic __proto__ value")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_118)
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
                            value_120 = local_t2p_l3690_f85fe5c0f9_105.get()
                            _stmt_stack[-1].append(value_120)
                            if value_120.tag != 7:
                                raise PortableFault(1, None)
                            value_121 = value_120._read(0)
                            _stmt_stack[-1].append(value_121)
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                            _stmt_stack[-1].append(value_123)
                            value_124 = _storage._read_tag_bd2038ed2e069f(value_123, _roots.operands[-1])
                            value_125 = value_124 == 1
                            if value_125:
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
                            value_126 = local_t2p_l3690_f85fe5c0f9_105.get()
                            _stmt_stack[-1].append(value_126)
                            if value_126.tag != 7:
                                raise PortableFault(1, None)
                            value_127 = value_126._read(0)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_128)
                            _stmt_stack[-1].append(value_129)
                            local_t2p_l3690_f85fe5c0f9_105.value = _storage._store_722c8d56560652(local_t2p_l3690_f85fe5c0f9_105.value, value_129)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_130 = None
                try:
                    value_132 = local_t2p_l3687_2ba5ad0a65_8
                    if value_132.tag != 7:
                        raise PortableFault(1, None)
                    value_133 = value_132._read(0)
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133.get()
                    value_131 = value_134
                except PortableFault as value_135:
                    value_130 = value_135
                    value_131 = None
                value_136 = local_t2p_l3688_073cd97c23_13
                value_137 = _storage._copy_722c8d56560652(value_136, False)
                if value_130 is not None:
                    raise value_130
                value_131._cell(0).value = _storage._store_722c8d56560652(value_131._cell(0).value, value_137)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_138 = local_t2p_l3687_2ba5ad0a65_8
                value_139 = _storage._copy_722c8d56560652(value_138, False)
                _roots.operands[0].append(value_139)
                return value_139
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

_linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037 = False
def fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037(state, local_t2p_l3827_ad535620fe_0, local_t2p_l3828_e5aa75ccfc_1):
    "Generated function: fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037"
    global _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037 = True
    with state._heap.frame(state, (local_t2p_l3827_ad535620fe_0, local_t2p_l3828_e5aa75ccfc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3828_e5aa75ccfc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3829_357f39158a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3829_357f39158a_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3829_357f39158a_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.preventExtensions called on non-object")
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
                value_13 = local_t2p_l3829_357f39158a_6
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942 = False
def fn_t2p_rt_core_ts_objectEntries_352031____576c946942(state, local_t2p_l3837_a4ca136f03_0, local_t2p_l3838_65d1a4a85a_1):
    "Generated function: fn_t2p_rt_core_ts_objectEntries_352031____576c946942"
    global _linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942 = True
    with state._heap.frame(state, (local_t2p_l3837_a4ca136f03_0, local_t2p_l3838_65d1a4a85a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3838_65d1a4a85a_1.get()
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
                local_t2p_l3839_b13d9719b8_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3839_b13d9719b8_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3840_a6c43235c6_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l3841_36d9ac32e6_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l3841_36d9ac32e6_15)
                    value_18 = value_17
                local_t2p_l3842_f330ca5038_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3842_f330ca5038_18)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3843_43470a6081_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l3843_43470a6081_19
                            value_22 = local_t2p_l3840_a6c43235c6_13.get()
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
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l3839_b13d9719b8_8.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l3840_a6c43235c6_13.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l3843_43470a6081_19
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
                                        value_41 = local_t2p_l3842_f330ca5038_18
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        def value_43():
                                            nonlocal local_t2p_l3843_43470a6081_19
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_44 = local_t2p_l3840_a6c43235c6_13.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    if value_44 is None:
                                                        raise PortableFault(1, None)
                                                    value_45 = value_44.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l3843_43470a6081_19
                                                    value_47 = value_46
                                                    if math.isnan(value_47):
                                                        value_47 = 0
                                                    elif math.isinf(value_47):
                                                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                                    else:
                                                        value_47 = int(value_47)
                                                    value_48 = int(value_47) & ((1 << 64) - 1)
                                                    if value_48 < 0 or value_48 >= len(value_45.cells):
                                                        raise PortableFault(1, None)
                                                    value_49 = value_45.cells[value_48].get()
                                                    value_50 = value_49
                                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = local_t2p_l3839_b13d9719b8_8.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _storage._copy_722c8d56560652(value_53, False)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = _Cell(value_54)
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = local_t2p_l3840_a6c43235c6_13.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    if value_56 is None:
                                                        raise PortableFault(1, None)
                                                    value_57 = value_56.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l3843_43470a6081_19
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
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _roots.keep(_Vector([value_52, value_64], 2))
                                                    local_t2p_l3844_202d9632a3_65 = _roots.bind(_Cell(value_65))
                                                value_67 = _roots.keep(local_t2p_l3844_202d9632a3_65)
                                                value_68 = value_67
                                            return value_68
                                        value_69 = _roots.keep(value_43())
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = value_42.capacity
                                        try:
                                            value_42.cells.append(_Cell(value_71))
                                            value_73 = len(value_42.cells)
                                            value_42.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                                            if value_42.capacity != value_72:
                                                value_42.owner = object()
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
                                value_74 = local_t2p_l3843_43470a6081_19
                                value_75 = value_74 + 1.0
                                local_t2p_l3843_43470a6081_19 = value_75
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
                value_76 = local_t2p_l3842_f330ca5038_18
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_77)
                _stmt_stack[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2 = False
def fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2"
    global _linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Array")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l3972_7f885f5225_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l3972_7f885f5225_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3972_7f885f5225_12
                            value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                            value_16 = value_15 == 7
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l3972_7f885f5225_12
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("isArray")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe), (state, ))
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
                                    value_25 = local_t2p_l3972_7f885f5225_12
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("from")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac), (state, ))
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
                                    value_33 = local_t2p_l3972_7f885f5225_12
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, value_36, value_40, value_41, value_42, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_45 = local_t2p_l3972_7f885f5225_12
                            value_46 = _storage._read_tag_722c8d56560652(value_45, _roots.operands[-1])
                            value_47 = value_46 == 7
                            if value_47:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l3972_7f885f5225_12
                                    if value_48.tag != 7:
                                        raise PortableFault(1, None)
                                    value_49 = value_48._read(0)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("Array")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_50, value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_53 = local_t2p_l3972_7f885f5225_12
                            value_54 = _storage._copy_722c8d56560652(value_53, False)
                            state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.value, value_54)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l3972_7f885f5225_12
                            value_56 = _storage._copy_722c8d56560652(value_55, False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_57)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_59 = state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.get()
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _roots.operands[0].append(value_60)
                return value_60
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

_linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212 = False
def fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212"
    global _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212, unit_232313f05355, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("isNaN")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de.get()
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

_linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367 = False
def fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, local_t2p_l4245_34010e6767_0, local_t2p_l4246_c3654b9083_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367"
    global _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367 = True
    with state._heap.frame(state, (local_t2p_l4245_34010e6767_0, local_t2p_l4246_c3654b9083_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4246_c3654b9083_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l4246_c3654b9083_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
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
                value_10 = local_t2p_l4245_34010e6767_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4246_c3654b9083_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l4247_bf538428bc_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l4247_bf538428bc_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, value_12, value_15, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15 = False
def fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3 = False
def fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3 = True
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
                value_3 = _Cell("at")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1), (state, ))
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

_linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d = False
def fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d(state):
    "Generated function: fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d"
    global _linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_moduleFunctionValues_7135_0bd4664ade(state):
    "Generated function: fn_t2p_rt_core_ts_moduleFunctionValues_7135_0bd4664ade"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71361_a4ba344340_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71361_a4ba344340_1)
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

def fn_t2p_rt_core_ts_errorStacks_106021___init_15e967c118(state):
    "Generated function: fn_t2p_rt_core_ts_errorStacks_106021___init_15e967c118"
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

def fn_t2p_rt_core_ts_sortMinGallop_215422___in_dce5bf8ada(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortMinGallop_215422___in_dce5bf8ada"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 7.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13 = False
def fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3 = False
def fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315 = False
def fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a = False
def fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1 = False
def fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48 = False
def fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_274505____06659a737e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11 = False
def fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47 = False
def fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9 = False
def fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66(state)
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

def fn_t2p_rt_core_ts_weakRefTargets_294036___i_947c571e14(state):
    "Generated function: fn_t2p_rt_core_ts_weakRefTargets_294036___i_947c571e14"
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

_linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7 = False
def fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7(state):
    "Generated function: fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7"
    global _linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state)
                    def clone():
                        return value_1()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712 = False
def fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d = False
def fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_df2c73258d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_df2c73258d(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_df2c73258d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_df2c73258d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_df2c73258d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_df2c73258d = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3ceb10107e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3ceb10107e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3ceb10107e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3ceb10107e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3ceb10107e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3ceb10107e = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49cc28a925 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49cc28a925(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49cc28a925"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49cc28a925, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49cc28a925:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_49cc28a925 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fc9ccf351 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fc9ccf351(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fc9ccf351"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fc9ccf351, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fc9ccf351:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fc9ccf351 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolPrototype_116343____a138d024ea(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8e78acb14 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8e78acb14(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8e78acb14"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8e78acb14, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8e78acb14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8e78acb14 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ec96e9a97 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ec96e9a97(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ec96e9a97"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ec96e9a97, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ec96e9a97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9ec96e9a97 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_asciiCollation_180489___i_aea4be1b49(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_60f55ccd35 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_60f55ccd35(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_60f55ccd35"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_60f55ccd35, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_60f55ccd35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_60f55ccd35 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ignorableRanges_189416____646f77f041(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0cb0d0c6b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0cb0d0c6b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0cb0d0c6b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0cb0d0c6b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0cb0d0c6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0cb0d0c6b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a55f294976 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a55f294976(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a55f294976"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a55f294976, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a55f294976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a55f294976 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_273523_done___ini_56060b2338(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6fb93c2897 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6fb93c2897(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6fb93c2897"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6fb93c2897, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6fb93c2897:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6fb93c2897 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_195bd14895 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_195bd14895(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_195bd14895"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_195bd14895, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_195bd14895:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_195bd14895 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_939f1da194 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_939f1da194(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_939f1da194"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_939f1da194, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_939f1da194:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_939f1da194 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3692865b9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3692865b9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3692865b9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3692865b9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3692865b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b3692865b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839(state)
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
