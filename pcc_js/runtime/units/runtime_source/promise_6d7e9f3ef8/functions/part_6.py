# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a = False
def fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a(state, local_t2p_l3159_1899719eaf_0):
    "Generated function: fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a"
    global _linked_fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a, unit_14232b3dff1b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a = True
    with state._heap.frame(state, (local_t2p_l3159_1899719eaf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3159_1899719eaf_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSpeciesConstructor_5639_acdec99226(state, value_4, value_6)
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

_linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3 = False
def fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3(state, local_t2p_l3186_8ceb180a2d_0, local_t2p_l3187_dca8c4f939_1, local_t2p_l3188_4fe2df96cb_2, local_t2p_l3189_a2b5e28346_3) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3, unit_10a897eda7c4, unit_14232b3dff1b, unit_73e301235121, unit_894a00b7c76c
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        _linked_fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__d2696048b3 = True
    with state._heap.frame(state, (local_t2p_l3186_8ceb180a2d_0, local_t2p_l3187_dca8c4f939_1, local_t2p_l3188_4fe2df96cb_2, local_t2p_l3189_a2b5e28346_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l3186_8ceb180a2d_0.get()
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        value_9 = _Cell(value_8)
                        value_10 = _Vector([value_9], 1)
                        local_t2p_l3190_f6a9bad66b_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l3190_f6a9bad66b_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseResolve_14082___f1faa1cd25(state, value_6, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3191_8c5e46d609_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3191_8c5e46d609_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3189_a2b5e28346_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l3192_06a636a8fc_19 = value_19
                _roots.scopes[-1].append(local_t2p_l3192_06a636a8fc_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l3191_8c5e46d609_15
                            value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l3187_dca8c4f939_1.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l3188_4fe2df96cb_2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_25, value_28, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_22:
                        raise
                except BaseException as value_22:
                    value_21 = value_22
                if not isinstance(value_21, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_21):
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l3192_06a636a8fc_19
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, value_34)
                                _stmt_stack[-1].append(value_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_22:
                        value_21 = value_22
                if value_21 is not None:
                    raise value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382(state, local_t2p_l3310_6abd56cffb_0):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382 = True
    with state._heap.frame(state, (local_t2p_l3310_6abd56cffb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3310_6abd56cffb_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_4)
                return value_4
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

def fn_t2p_rt_promise_ts_t2p_static_fn_1898____4a3a23b7b3(state, local_t2p_l3311_1e7ef4ad66_0, local_t2p_l3312_45632b74b8_1) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_1898____4a3a23b7b3"
    with state._heap.frame(state, (local_t2p_l3311_1e7ef4ad66_0, local_t2p_l3312_45632b74b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3312_45632b74b8_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3311_1e7ef4ad66_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke():
                        return fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382(state, capture0)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        return value_8(value_11)
                    return _Function(fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_t2p_static_fn_1921____afad67f382), (state, capture0,))
                value_12 = _roots.keep(value_8(value_7))
                if value_5 is None:
                    raise PortableFault(1, None)
                value_13 = value_5.invoke(value_12)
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
            return None
        except _Return as returned:
            return returned.value
