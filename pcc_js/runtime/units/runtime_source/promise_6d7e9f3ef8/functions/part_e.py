# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5 = False
def fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, local_t2p_l3181_7b1289f2a0_0, local_t2p_l3182_aa5aa39658_1, local_t2p_l3183_acf21de5dd_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5, unit_10a897eda7c4, unit_894a00b7c76c
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5 = True
    with state._heap.frame(state, (local_t2p_l3181_7b1289f2a0_0, local_t2p_l3182_aa5aa39658_1, local_t2p_l3183_acf21de5dd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l3181_7b1289f2a0_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l3184_c8889b45c8_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l3184_c8889b45c8_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseResolve_14082___f1faa1cd25(state, value_5, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3185_a63379f993_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3185_a63379f993_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3185_a63379f993_14
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3182_aa5aa39658_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3183_acf21de5dd_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_18, value_21, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7 = False
def fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7(state, local_t2p_l3274_746213927d_0, local_t2p_l3275_c15127d773_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7"
    global _linked_fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7 = True
    with state._heap.frame(state, (local_t2p_l3274_746213927d_0, local_t2p_l3275_c15127d773_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3274_746213927d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3275_c15127d773_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_many_18064____0ad0e53fed(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9 = False
def fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9(state, local_t2p_l3276_4568ea5a5a_0, local_t2p_l3277_bf08cdcc57_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9"
    global _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9 = True
    with state._heap.frame(state, (local_t2p_l3276_4568ea5a5a_0, local_t2p_l3277_bf08cdcc57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3276_4568ea5a5a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3277_bf08cdcc57_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_many_18064____0ad0e53fed(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df = False
def fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df(state):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df, unit_10a897eda7c4, unit_13172fe69da3, unit_276a81d31fb4, unit_314b80af8b0c, unit_3709fadcad49, unit_4f0fc2f83cfb, unit_65cf4c55b078, unit_7b3fe7ddb961, unit_85e7203d7b78, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Promise")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseCall_5752____1570eb2d24(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseCall_5752____1570eb2d24, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseCall_5752____1570eb2d24), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_3709fadcad49.fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNativeFunctionNew_66637_c06b413d87(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l3284_e369f983cb_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l3284_e369f983cb_12)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = local_t2p_l3284_e369f983cb_12
                            value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                            state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980.value, value_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l3284_e369f983cb_12
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4(state, value_18)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("constructor")
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l3284_e369f983cb_12
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(False)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_21, value_22, value_25, value_26, value_27, value_28)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_30 = state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002.get()
                            value_31 = value_30
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_31,))
                            local_t2p_l3285_c56f8236ee_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l3285_c56f8236ee_32)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l3285_c56f8236ee_32
                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("then")
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(2.0)
                            _stmt_stack[-1].append(value_38)
                            def value_39():
                                def invoke(argument0, argument1):
                                    return unit_13172fe69da3.fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_39()
                                return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5), (state, ))
                            value_40 = _roots.keep(value_39())
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_36, value_37, value_38, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l3285_c56f8236ee_32
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("catch")
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(1.0)
                            _stmt_stack[-1].append(value_47)
                            def value_48():
                                def invoke(argument0, argument1):
                                    return unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseCatch_12726____11b22f742a(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_48()
                                return _Function(unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseCatch_12726____11b22f742a, invoke, clone, state._function_code(unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseCatch_12726____11b22f742a), (state, ))
                            value_49 = _roots.keep(value_48())
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_45, value_46, value_47, value_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l3285_c56f8236ee_32
                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("finally")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(1.0)
                            _stmt_stack[-1].append(value_56)
                            def value_57():
                                def invoke(argument0, argument1):
                                    return unit_85e7203d7b78.fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_57()
                                return _Function(unit_85e7203d7b78.fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2, invoke, clone, state._function_code(unit_85e7203d7b78.fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2), (state, ))
                            value_58 = _roots.keep(value_57())
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_54, value_55, value_56, value_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l3284_e369f983cb_12
                            value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("resolve")
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(1.0)
                            _stmt_stack[-1].append(value_65)
                            def value_66():
                                def invoke(argument0, argument1):
                                    return unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseResolve_14082___f1faa1cd25(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_66()
                                return _Function(unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseResolve_14082___f1faa1cd25, invoke, clone, state._function_code(unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseResolve_14082___f1faa1cd25), (state, ))
                            value_67 = _roots.keep(value_66())
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_63, value_64, value_65, value_68)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l3284_e369f983cb_12
                            value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("reject")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(1.0)
                            _stmt_stack[-1].append(value_74)
                            def value_75():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseReject_14575____f0cf23090b(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_75()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseReject_14575____f0cf23090b, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseReject_14575____f0cf23090b), (state, ))
                            value_76 = _roots.keep(value_75())
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_72, value_73, value_74, value_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l3284_e369f983cb_12
                            value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell("all")
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(1.0)
                            _stmt_stack[-1].append(value_83)
                            def value_84():
                                def invoke(argument0, argument1):
                                    return unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_84()
                                return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61), (state, ))
                            value_85 = _roots.keep(value_84())
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_81, value_82, value_83, value_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l3284_e369f983cb_12
                            value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("race")
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(1.0)
                            _stmt_stack[-1].append(value_92)
                            def value_93():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_93()
                                return _Function(fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_promiseRace_20322____90f30cfdf7), (state, ))
                            value_94 = _roots.keep(value_93())
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_90, value_91, value_92, value_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l3284_e369f983cb_12
                            value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell("allSettled")
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(1.0)
                            _stmt_stack[-1].append(value_101)
                            def value_102():
                                def invoke(argument0, argument1):
                                    return fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_102()
                                return _Function(fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_promiseAllSettled_2041_a3a43f75b9), (state, ))
                            value_103 = _roots.keep(value_102())
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_99, value_100, value_101, value_104)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_106 = local_t2p_l3284_e369f983cb_12
                            value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("any")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(1.0)
                            _stmt_stack[-1].append(value_110)
                            def value_111():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAny_20514____eff4e9bf29(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_111()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAny_20514____eff4e9bf29, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAny_20514____eff4e9bf29), (state, ))
                            value_112 = _roots.keep(value_111())
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_108, value_109, value_110, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_115 = local_t2p_l3284_e369f983cb_12
                            value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("withResolvers")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(0.0)
                            _stmt_stack[-1].append(value_119)
                            def value_120():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseWithResolvers_1_71abcedfd6(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_120()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseWithResolvers_1_71abcedfd6, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseWithResolvers_1_71abcedfd6), (state, ))
                            value_121 = _roots.keep(value_120())
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_installMethod_20607____968d230c1c(state, value_117, value_118, value_119, value_122)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_124 = local_t2p_l3284_e369f983cb_12
                            value_125 = _storage._read_tag_37f69ecb266d05(value_124, _roots.operands[-1])
                            value_126 = value_125 == 6
                            if value_126:
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l3284_e369f983cb_12
                                    if value_127.tag != 6:
                                        raise PortableFault(1, None)
                                    value_128 = value_127._read(0)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = local_t2p_l3285_c56f8236ee_32
                                    value_132 = _storage._copy_37f69ecb266d05(value_131, False)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(False)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(False)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(False)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_129, value_130, value_133, value_134, value_135, value_136)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_138 = local_t2p_l3284_e369f983cb_12
                                    if value_138.tag != 6:
                                        raise PortableFault(1, None)
                                    value_139 = value_138._read(0)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell("Promise")
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_140, value_141)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_143 = state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002.get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell("Promise.prototype")
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_144, value_145)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_147 = state.global_t2p_rt_promise_ts_promisePrototype_1448__1e6f3f3002.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = _Vector([value_148], 1)
                                    local_t2p_l3286_ba44afa505_149 = _roots.bind(_Cell(value_149))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = _roots.keep(local_t2p_l3286_ba44afa505_149)
                                value_152 = value_151
                            local_t2p_l3287_9701f60321_152 = _roots.bind(_Cell(value_152))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_154 = local_t2p_l3284_e369f983cb_12
                            value_155 = _storage._read_tag_37f69ecb266d05(value_154, _roots.operands[-1])
                            value_156 = value_155 == 6
                            if value_156:
                                _stmt_stack.append([])
                                try:
                                    value_157 = local_t2p_l3287_9701f60321_152.get()
                                    _stmt_stack[-1].append(value_157)
                                    if value_157 is None:
                                        raise PortableFault(1, None)
                                    value_158 = value_157.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = local_t2p_l3284_e369f983cb_12
                                    if value_159.tag != 6:
                                        raise PortableFault(1, None)
                                    value_160 = value_159._read(0)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = value_158.capacity
                                    try:
                                        value_158.cells.append(_Cell(value_160))
                                        value_162 = len(value_158.cells)
                                        value_158.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                                        if value_158.capacity != value_161:
                                            value_158.owner = object()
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
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3288_8952e1f7b5_162 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_164 = local_t2p_l3288_8952e1f7b5_162
                                        value_165 = local_t2p_l3287_9701f60321_152.get()
                                        if value_165 is None:
                                            raise PortableFault(1, None)
                                        value_166 = value_165.get()
                                        value_167 = len(value_166.cells)
                                        value_168 = int(value_167) & ((1 << 64) - 1)
                                        value_169 = float(value_168)
                                        value_170 = value_164 < value_169
                                        value_171 = value_170
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_171:
                                        break
                                    try:
                                        def value_172():
                                            nonlocal local_t2p_l3288_8952e1f7b5_162
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l3289_9e43a8427a_172 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_174 = local_t2p_l3289_9e43a8427a_172
                                                            value_175 = local_t2p_l3287_9701f60321_152.get()
                                                            if value_175 is None:
                                                                raise PortableFault(1, None)
                                                            value_176 = value_175.get()
                                                            value_177 = local_t2p_l3288_8952e1f7b5_162
                                                            value_178 = value_177
                                                            if math.isnan(value_178):
                                                                value_178 = 0
                                                            elif math.isinf(value_178):
                                                                value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                                                            else:
                                                                value_178 = int(value_178)
                                                            value_179 = int(value_178) & ((1 << 64) - 1)
                                                            if value_179 < 0 or value_179 >= len(value_176.cells):
                                                                raise PortableFault(1, None)
                                                            value_180 = value_176.cells[value_179].get()
                                                            if value_180 is None:
                                                                raise PortableFault(1, None)
                                                            value_181 = value_180.get()
                                                            value_182 = (value_181._fields[3].get() if value_181._addressed & (1 << 3) else value_181._fields[3])
                                                            if value_182 is None:
                                                                raise PortableFault(1, None)
                                                            value_183 = value_182.get()
                                                            value_184 = len(value_183.cells)
                                                            value_185 = int(value_184) & ((1 << 64) - 1)
                                                            value_186 = float(value_185)
                                                            value_187 = value_174 < value_186
                                                            value_188 = value_187
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_188:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_189 = local_t2p_l3287_9701f60321_152.get()
                                                                    if value_189 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_190 = value_189.get()
                                                                    value_191 = local_t2p_l3288_8952e1f7b5_162
                                                                    value_192 = value_191
                                                                    if math.isnan(value_192):
                                                                        value_192 = 0
                                                                    elif math.isinf(value_192):
                                                                        value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                                                    else:
                                                                        value_192 = int(value_192)
                                                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                                                    if value_193 < 0 or value_193 >= len(value_190.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_194 = value_190.cells[value_193].get()
                                                                    if value_194 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_195 = value_194.get()
                                                                    value_196 = (value_195._fields[3].get() if value_195._addressed & (1 << 3) else value_195._fields[3])
                                                                    if value_196 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_197 = value_196.get()
                                                                    value_198 = local_t2p_l3289_9e43a8427a_172
                                                                    value_199 = value_198
                                                                    if math.isnan(value_199):
                                                                        value_199 = 0
                                                                    elif math.isinf(value_199):
                                                                        value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                                                                    else:
                                                                        value_199 = int(value_199)
                                                                    value_200 = int(value_199) & ((1 << 64) - 1)
                                                                    if value_200 < 0 or value_200 >= len(value_197.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_201 = value_197.cells[value_200].get()
                                                                    local_t2p_l3290_a0e75e4445_201 = value_201
                                                                    _roots.scopes[-1].append(local_t2p_l3290_a0e75e4445_201)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_203 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bc74e60156.get()
                                                                    _stmt_stack[-1].append(value_203)
                                                                    if value_203 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_204 = value_203.get()
                                                                    _stmt_stack[-1].append(value_204)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_205 = local_t2p_l3287_9701f60321_152.get()
                                                                            if value_205 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_206 = value_205.get()
                                                                            value_207 = local_t2p_l3288_8952e1f7b5_162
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
                                                                            value_211 = local_t2p_l3290_a0e75e4445_201
                                                                            if value_211 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_212 = value_211.get()
                                                                            value_213 = (value_212._fields[0].get() if value_212._addressed & (1 << 0) else value_212._fields[0])
                                                                            value_214 = _storage._copy_37f69ecb266d05(value_213, False)
                                                                            value_215 = local_t2p_l3290_a0e75e4445_201
                                                                            if value_215 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_216 = value_215.get()
                                                                            value_217 = (value_216._fields[1].get() if value_216._addressed & (1 << 1) else value_216._fields[1])
                                                                            value_218 = _storage._copy_37f69ecb266d05(value_217, False)
                                                                            value_219 = local_t2p_l3290_a0e75e4445_201
                                                                            if value_219 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_220 = value_219.get()
                                                                            value_221 = (value_220._fields[2].get() if value_220._addressed & (1 << 2) else value_220._fields[2])
                                                                            value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                                                                            value_223 = local_t2p_l3290_a0e75e4445_201
                                                                            if value_223 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_224 = value_223.get()
                                                                            value_225 = (value_224._fields[3].get() if value_224._addressed & (1 << 3) else value_224._fields[3])
                                                                            value_226 = _storage._copy_37f69ecb266d05(value_225, False)
                                                                            value_227 = local_t2p_l3290_a0e75e4445_201
                                                                            if value_227 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_228 = value_227.get()
                                                                            value_229 = (value_228._fields[4].get() if value_228._addressed & (1 << 4) else value_228._fields[4])
                                                                            value_230 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_11_4f0fdbb3e9(value_210, value_214, value_218, value_222, value_226, value_229)
                                                                            local_t2p_l3291_be3d168630_230 = _roots.bind(_Cell(value_230))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_232 = _roots.keep(local_t2p_l3291_be3d168630_230)
                                                                        value_233 = value_232
                                                                    value_234 = value_204.capacity
                                                                    try:
                                                                        value_204.cells.append(_Cell(value_233))
                                                                        value_235 = len(value_204.cells)
                                                                        value_204.capacity = value_234 if value_235 <= value_234 else max(value_235, max(1, value_234 * 2))
                                                                        if value_204.capacity != value_234:
                                                                            value_204.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_236 = local_t2p_l3289_9e43a8427a_172
                                                                value_237 = value_236 + 1.0
                                                                local_t2p_l3289_9e43a8427a_172 = value_237
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_172()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_238():
                                            nonlocal local_t2p_l3288_8952e1f7b5_162
                                            try:
                                                value_239 = local_t2p_l3288_8952e1f7b5_162
                                                value_240 = value_239 + 1.0
                                                local_t2p_l3288_8952e1f7b5_162 = value_240
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_238()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            try:
                value_241 = state.global_t2p_rt_promise_ts_promiseConstructor_111_8f3aff1980.get()
                value_242 = _storage._copy_37f69ecb266d05(value_241, False)
                _roots.operands[0].append(value_242)
                return value_242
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
