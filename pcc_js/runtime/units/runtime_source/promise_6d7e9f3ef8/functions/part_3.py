# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7 = False
def fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, local_t2p_l3193_041b641ba6_0, local_t2p_l3194_6a413ece88_1, local_t2p_l3195_833c4616c9_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7, unit_1939b7e81368, unit_4f0fc2f83cfb, unit_85e7203d7b78, unit_912eeadc70ed, unit_a3f5c78ce292, unit_d6b98c02d7a7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7 = True
    with state._heap.frame(state, (local_t2p_l3193_041b641ba6_0, local_t2p_l3194_6a413ece88_1, local_t2p_l3195_833c4616c9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3193_041b641ba6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_1939b7e81368.fn_t2p_rt_promise_ts_stateOf_1981____973465c491(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3196_207b7dbd25_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3196_207b7dbd25_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3194_6a413ece88_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3196_207b7dbd25_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke():
                        return unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16(state, capture0, capture1)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_14(value_17, value_19)
                    return _Function(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16, invoke, clone, state._function_code(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16), (state, capture0, capture1,))
                value_20 = _roots.keep(value_14(value_11, value_13))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3197_f2851362a1_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3197_f2851362a1_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3195_833c4616c9_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3196_207b7dbd25_7
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke():
                        return unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_static_fn_11768____e271eb5cf0(state, capture0, capture1)
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _storage._copy_37f69ecb266d05(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        return value_29(value_32, value_34)
                    return _Function(unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_static_fn_11768____e271eb5cf0, invoke, clone, state._function_code(unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_static_fn_11768____e271eb5cf0), (state, capture0, capture1,))
                value_35 = _roots.keep(value_29(value_26, value_28))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d(state, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l3198_29602ec731_37 = value_37
                _roots.scopes[-1].append(local_t2p_l3198_29602ec731_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = None
                try:
                    value_41 = local_t2p_l3196_207b7dbd25_7
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l3196_207b7dbd25_7
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                value_47 = value_46 >= 0.0
                if value_47:
                    try:
                        value_48 = None
                        try:
                            value_50 = state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.get()
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_49 = value_51
                        except PortableFault as value_52:
                            value_48 = value_52
                            value_49 = None
                        value_53 = local_t2p_l3196_207b7dbd25_7
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        value_55 = (value_54._fields[5].get() if value_54._addressed & (1 << 5) else value_54._fields[5])
                        value_56 = value_55
                        if math.isnan(value_56):
                            value_56 = 0
                        elif math.isinf(value_56):
                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                        else:
                            value_56 = int(value_56)
                        value_57 = int(value_56) & ((1 << 64) - 1)
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        if value_48 is not None:
                            raise value_48
                        if value_57 < 0 or value_57 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_49.cells[value_57].value = _storage._store_37f69ecb266d05(value_49.cells[value_57].value, value_58)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_59 = None
                        try:
                            value_61 = local_t2p_l3196_207b7dbd25_7
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_60 = value_62
                        except PortableFault as value_63:
                            value_59 = value_63
                            value_60 = None
                        value_64 = -(1.0)
                        if value_59 is not None:
                            raise value_59
                        value_60._cell(5).value = value_64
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
                value_65 = local_t2p_l3196_207b7dbd25_7
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                value_68 = value_67 == 0.0
                if value_68:
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l3196_207b7dbd25_7
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                        _stmt_stack[-1].append(value_71)
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l3197_f2851362a1_22
                        value_74 = value_72.capacity
                        try:
                            value_72.cells.append(_Cell(value_73))
                            value_75 = len(value_72.cells)
                            value_72.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                            if value_72.capacity != value_74:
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
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l3196_207b7dbd25_7
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                        _stmt_stack[-1].append(value_78)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l3198_29602ec731_37
                        value_81 = value_79.capacity
                        try:
                            value_79.cells.append(_Cell(value_80))
                            value_82 = len(value_79.cells)
                            value_79.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                            if value_79.capacity != value_81:
                                value_79.owner = object()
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
                        value_83 = local_t2p_l3196_207b7dbd25_7
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                        value_86 = value_85 == 1.0
                        if value_86:
                            value_88 = local_t2p_l3197_f2851362a1_22
                            value_87 = value_88
                        else:
                            value_89 = local_t2p_l3198_29602ec731_37
                            value_87 = value_89
                        value_90 = _Cell(value_87)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c(state, value_90)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a = False
def fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a(state):
    "Generated function: fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a"
    global _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a, unit_1939b7e81368, unit_276a81d31fb4, unit_4f0fc2f83cfb, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("AggregateError")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_276a81d31fb4.fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_153_24df68dd8e(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_153_24df68dd8e, invoke, clone, state._function_code(unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_153_24df68dd8e), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l3235_8ad622198f_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l3235_8ad622198f_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("prototype")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            local_t2p_l3236_51ea311a8c_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l3236_51ea311a8c_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l3236_51ea311a8c_17
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_21, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l3237_7843472b51_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l3237_7843472b51_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l3237_7843472b51_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("constructor")
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l3235_8ad622198f_12
                            value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_27, value_28, value_31, value_32, value_33, value_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l3237_7843472b51_24
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("name")
                            _stmt_stack[-1].append(value_38)
                            value_39 = "AggregateError"
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_39,))
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(False)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(True)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(True)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_37, value_38, value_41, value_42, value_43, value_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l3237_7843472b51_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("message")
                            _stmt_stack[-1].append(value_48)
                            value_49 = ""
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_47, value_48, value_51, value_52, value_53, value_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l3235_8ad622198f_12
                            value_57 = _storage._read_tag_37f69ecb266d05(value_56, _roots.operands[-1])
                            value_58 = value_57 == 6
                            if value_58:
                                _stmt_stack.append([])
                                try:
                                    value_59 = None
                                    try:
                                        value_61 = local_t2p_l3235_8ad622198f_12
                                        if value_61.tag != 6:
                                            raise PortableFault(1, None)
                                        value_62 = value_61._read(0)
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_60 = value_63
                                    except PortableFault as value_64:
                                        value_59 = value_64
                                        value_60 = None
                                    value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                                    _stmt_stack[-1].append(value_65)
                                    if value_59 is not None:
                                        raise value_59
                                    value_60._cell(0).value = _storage._store_37f69ecb266d05(value_60._cell(0).value, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l3235_8ad622198f_12
                                    if value_66.tag != 6:
                                        raise PortableFault(1, None)
                                    value_67 = value_66._read(0)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l3237_7843472b51_24
                                    value_71 = value_70
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_71,))
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(False)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(False)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_68, value_69, value_73, value_74, value_75, value_76)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_78 = local_t2p_l3235_8ad622198f_12
                            value_79 = _storage._read_tag_37f69ecb266d05(value_78, _roots.operands[-1])
                            value_80 = value_79 == 6
                            if value_80:
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l3235_8ad622198f_12
                                    if value_81.tag != 6:
                                        raise PortableFault(1, None)
                                    value_82 = value_81._read(0)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("AggregateError")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_83, value_84)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_86 = local_t2p_l3235_8ad622198f_12
                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                            state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76.value, value_87)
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
                value_88 = state.global_t2p_rt_promise_ts_aggregateErrorConstruc_23a604ec76.get()
                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                _roots.operands[0].append(value_89)
                return value_89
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618(state, local_t2p_l3321_1313c503ec_0, local_t2p_l3322_67e6dba040_1, local_t2p_l3323_94f13788cc_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618, unit_3709fadcad49, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618 = True
    with state._heap.frame(state, (local_t2p_l3321_1313c503ec_0, local_t2p_l3322_67e6dba040_1, local_t2p_l3323_94f13788cc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3321_1313c503ec_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3709fadcad49.fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3324_37eb72f12d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3324_37eb72f12d_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3323_94f13788cc_2.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l3322_67e6dba040_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l3324_37eb72f12d_7
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                    value_21 = _Cell(value_20)
                                    value_22 = local_t2p_l3324_37eb72f12d_7
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                    value_26 = _Cell(value_25)
                                    value_27 = _Vector([value_21, value_26], 2)
                                    local_t2p_l3325_9e6930b6bb_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l3325_9e6930b6bb_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_13, value_16, value_31)
                            _stmt_stack[-1].append(value_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l3326_d331f9726f_32 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l3324_37eb72f12d_7
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_41 = local_t2p_l3326_d331f9726f_32.get()
                                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                            value_43 = _Cell(value_42)
                                            value_44 = _Vector([value_43], 1)
                                            local_t2p_l3327_91aa1147b3_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l3327_91aa1147b3_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_38, value_40, value_48)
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
                        else:
                            raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add = False
def fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add(state, local_t2p_l3379_48cb190f7e_0, local_t2p_l3380_1cb33f4ac3_1, local_t2p_l3381_f96a8287c5_2, local_t2p_l3382_7dea389c6c_3, local_t2p_l3383_f5da89935e_4, local_t2p_l3384_6e52bfec22_5, local_t2p_l3385_0b80a254b6_6, local_t2p_l3386_3f66ed46ab_7):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add, unit_314b80af8b0c, unit_3709fadcad49, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add = True
    with state._heap.frame(state, (local_t2p_l3379_48cb190f7e_0, local_t2p_l3380_1cb33f4ac3_1, local_t2p_l3381_f96a8287c5_2, local_t2p_l3382_7dea389c6c_3, local_t2p_l3383_f5da89935e_4, local_t2p_l3384_6e52bfec22_5, local_t2p_l3385_0b80a254b6_6, local_t2p_l3386_3f66ed46ab_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3384_6e52bfec22_5.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                if value_11:
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l3384_6e52bfec22_5.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l3381_f96a8287c5_2.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = local_t2p_l3383_f5da89935e_4.get()
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = local_t2p_l3379_48cb190f7e_0.get()
                value_27 = value_26 == 2.0
                if value_27:
                    value_29 = local_t2p_l3386_3f66ed46ab_7.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(0.0)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(True)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_3709fadcad49.fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4(state, value_33, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_28 = value_35
                else:
                    value_36 = local_t2p_l3386_3f66ed46ab_7.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(0.0)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_28 = value_39
                if value_18 is not None:
                    raise value_18
                if value_25 < 0 or value_25 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_19.cells[value_25].value = _storage._store_37f69ecb266d05(value_19.cells[value_25].value, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l3380_1cb33f4ac3_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3381_f96a8287c5_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3382_7dea389c6c_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3379_48cb190f7e_0.get()
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_completeMany_16942____71318ed357(state, value_41, value_43, value_45, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3 = False
def fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3, unit_b5e5486ca7f1
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        _linked_fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_top_1543____4902621d94(state)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441 = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441, unit_1939b7e81368
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_75b40c0441 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateErrorConstruc_2bbf0df469(state)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d, unit_912eeadc70ed
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_737aeaa48d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_rejectedPromises_1409__c3b57ac432(state)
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
