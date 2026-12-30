# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3 = False
def fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3, unit_10a897eda7c4, unit_4d89f1d7a209, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3 = True
    with state._heap.frame(state, (local_t2p_l87_b8501ed3b0_0, local_t2p_l88_53a4f681e3_1, local_t2p_l89_8ab40717a2_2, local_t2p_l90_7eadb0def4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l87_b8501ed3b0_0.get()
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l91_73f9084c56_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l91_73f9084c56_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_6, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l92_887e886a3b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l90_7eadb0def4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l93_bae8f70828_18 = value_18
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l92_887e886a3b_14
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l88_53a4f681e3_1.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l89_8ab40717a2_2.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_23, value_25, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_21:
                        raise
                except BaseException as value_21:
                    value_20 = value_21
                if not isinstance(value_20, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_20):
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l93_bae8f70828_18
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, value_30)
                                _stmt_stack[-1].append(value_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_21:
                        value_20 = value_21
                if value_20 is not None:
                    raise value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9 = False
def fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9, unit_276a81d31fb4, unit_4f0fc2f83cfb, unit_912eeadc70ed, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9 = True
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l97_710aa6b62f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l95_83189293b8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l97_710aa6b62f_6
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        return value_12(value_15, value_17)
                    return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd), (state, capture0, capture1,))
                value_18 = _roots.keep(value_12(value_9, value_11))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l98_fb80d8a83a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l96_15cb31a92e_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l97_710aa6b62f_6
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1):
                    def invoke():
                        return unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_12238____7742e160ca(state, capture0, capture1)
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_26(value_29, value_31)
                    return _Function(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_12238____7742e160ca, invoke, clone, state._function_code(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_12238____7742e160ca), (state, capture0, capture1,))
                value_32 = _roots.keep(value_26(value_23, value_25))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l99_92f082e013_34 = value_34
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_34)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_38 = local_t2p_l97_710aa6b62f_6
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                if value_36 is not None:
                    raise value_36
                value_37._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l97_710aa6b62f_6
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                value_44 = value_43 >= 0.0
                if value_44:
                    try:
                        value_45 = None
                        try:
                            value_47 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            value_46 = value_48
                        except PortableFault as value_49:
                            value_45 = value_49
                            value_46 = None
                        value_50 = local_t2p_l97_710aa6b62f_6
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        value_52 = (value_51._fields[5].get() if value_51._addressed & (1 << 5) else value_51._fields[5])
                        value_53 = value_52
                        if math.isnan(value_53):
                            value_53 = 0
                        elif math.isinf(value_53):
                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                        else:
                            value_53 = int(value_53)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        if value_45 is not None:
                            raise value_45
                        if value_54 < 0 or value_54 >= len(value_46.cells):
                            raise PortableFault(1, None)
                        value_46.cells[value_54].value = value_55
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_56 = None
                        try:
                            value_58 = local_t2p_l97_710aa6b62f_6
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58.get()
                            value_57 = value_59
                        except PortableFault as value_60:
                            value_56 = value_60
                            value_57 = None
                        value_61 = -(1.0)
                        if value_56 is not None:
                            raise value_56
                        value_57._cell(5).value = value_61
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
                value_62 = local_t2p_l97_710aa6b62f_6
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                value_65 = value_64 == 0.0
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l97_710aa6b62f_6
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                        _stmt_stack[-1].append(value_68)
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l98_fb80d8a83a_20
                        value_71 = value_69.capacity
                        try:
                            value_69.cells.append(_Cell(value_70))
                            value_72 = len(value_69.cells)
                            value_69.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                            if value_69.capacity != value_71:
                                value_69.owner = object()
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
                        value_73 = local_t2p_l97_710aa6b62f_6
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
                        value_77 = local_t2p_l99_92f082e013_34
                        value_78 = value_76.capacity
                        try:
                            value_76.cells.append(_Cell(value_77))
                            value_79 = len(value_76.cells)
                            value_76.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                            if value_76.capacity != value_78:
                                value_76.owner = object()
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
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l97_710aa6b62f_6
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                        value_83 = value_82 == 1.0
                        if value_83:
                            value_85 = local_t2p_l98_fb80d8a83a_20
                            value_84 = value_85
                        else:
                            value_86 = local_t2p_l99_92f082e013_34
                            value_84 = value_86
                        value_87 = _Cell(value_84)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsEnqueueJob_402290____06319bc7e7(state, value_87)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945 = False
def fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1):
    "Generated function: fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945"
    global _linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945 = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l141_870182163f_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(1.0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l141_870182163f_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(2.0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_11, value_16], 2))
                        local_t2p_l142_7614050236_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l142_7614050236_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstruct_96858____0977d747d1(state, value_4, value_6, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l143_6d81c35155_28 = value_28
                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l144_afba9a0f90_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l144_afba9a0f90_30)
                    value_33 = value_32
                local_t2p_l145_0cd52f4c23_33 = value_33
                _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l143_6d81c35155_28
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(0.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_36, value_37)
                local_t2p_l146_e0c98ecf34_38 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_40 = local_t2p_l146_e0c98ecf34_38
                        value_41 = value_40 >= 0.0
                        value_42 = value_41
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_42:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l145_0cd52f4c23_33
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l143_6d81c35155_28
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l146_e0c98ecf34_38
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_46, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = value_44.capacity
                            try:
                                value_44.cells.append(_Cell(value_49))
                                value_51 = len(value_44.cells)
                                value_44.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                if value_44.capacity != value_50:
                                    value_44.owner = object()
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
                            value_52 = local_t2p_l143_6d81c35155_28
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l146_e0c98ecf34_38
                            value_55 = value_54 + 1.0
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_53, value_56)
                            local_t2p_l146_e0c98ecf34_38 = value_57
                        except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = value_58.tag
                value_60 = value_59 == 7
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l140_e536a2cffc_0.get()
                        _stmt_stack[-1].append(value_61)
                        if value_61.tag != 7:
                            raise PortableFault(1, None)
                        value_62 = value_61._read(0)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("errors")
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l145_0cd52f4c23_33
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(False)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(True)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(True)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_63, value_64, value_68, value_69, value_70, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_73)
                return value_73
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

_linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e = False
def fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e(state):
    "Generated function: fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e"
    global _linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_aggregateErrorConstruc_640ad7f41e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
