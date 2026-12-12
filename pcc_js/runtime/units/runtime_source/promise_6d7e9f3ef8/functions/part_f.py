# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_reaction_9070____01781886ff = False
def fn_t2p_rt_promise_ts_reaction_9070____01781886ff(state, local_t2p_l3160_2ef7bd4e38_0, local_t2p_l3161_8ef69239fd_1, local_t2p_l3162_cce26b36bb_2, local_t2p_l3163_557b80c921_3) -> None:
    "Generated function: fn_t2p_rt_promise_ts_reaction_9070____01781886ff"
    global _linked_fn_t2p_rt_promise_ts_reaction_9070____01781886ff, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_reaction_9070____01781886ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_reaction_9070____01781886ff = True
    with state._heap.frame(state, (local_t2p_l3160_2ef7bd4e38_0, local_t2p_l3161_8ef69239fd_1, local_t2p_l3162_cce26b36bb_2, local_t2p_l3163_557b80c921_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l3160_2ef7bd4e38_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                local_t2p_l3164_ac9d3cfd14_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l3163_557b80c921_3.get()
                local_t2p_l3165_b1fa7984a6_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3161_8ef69239fd_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l3161_8ef69239fd_1.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_23 = local_t2p_l3160_2ef7bd4e38_0.get()
                                            if value_23 is None:
                                                raise PortableFault(1, None)
                                            value_24 = value_23.get()
                                            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                                            value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                            value_27 = _Cell(value_26)
                                            value_28 = _Vector([value_27], 1)
                                            local_t2p_l3166_51f7872747_28 = _roots.bind(_Cell(value_28))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_30 = _roots.keep(local_t2p_l3166_51f7872747_28)
                                        value_31 = value_30
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_20, value_22, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l3164_ac9d3cfd14_8.value = _storage._store_37f69ecb266d05(local_t2p_l3164_ac9d3cfd14_8.value, value_33)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l3165_b1fa7984a6_10 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_17:
                                if value_17.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3167_bb8f56a009_33 = _roots.bind(_Cell(value_17.value))
                                        try:
                                            value_35 = local_t2p_l3167_bb8f56a009_33.get()
                                            value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                            local_t2p_l3164_ac9d3cfd14_8.value = _storage._store_37f69ecb266d05(local_t2p_l3164_ac9d3cfd14_8.value, value_36)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            local_t2p_l3165_b1fa7984a6_10 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_17:
                            value_16 = value_17
                        if not isinstance(value_16, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_16):
                                    pass
                            except BaseException as value_17:
                                value_16 = value_17
                        if value_16 is not None:
                            raise value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l3165_b1fa7984a6_10
                if value_37:
                    value_39 = local_t2p_l3162_cce26b36bb_2.get()
                    _stmt_stack[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                    _stmt_stack[-1].append(value_41)
                    value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                    _stmt_stack[-1].append(value_42)
                    value_38 = value_42
                else:
                    value_43 = local_t2p_l3162_cce26b36bb_2.get()
                    _stmt_stack[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                    _stmt_stack[-1].append(value_45)
                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                    _stmt_stack[-1].append(value_46)
                    value_38 = value_46
                value_47 = _Cell(value_38)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        value_50 = local_t2p_l3164_ac9d3cfd14_8.get()
                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                        value_52 = _Cell(value_51)
                        value_53 = _Vector([value_52], 1)
                        local_t2p_l3168_2214c4ec3c_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l3168_2214c4ec3c_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_47, value_49, value_57)
                _stmt_stack[-1].append(value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2 = False
def fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2(state, local_t2p_l3204_6d3c2657b4_0, local_t2p_l3205_57510d8be1_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2"
    global _linked_fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2, unit_314b80af8b0c, unit_3709fadcad49, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b5e5486ca7f1, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2 = True
    with state._heap.frame(state, (local_t2p_l3204_6d3c2657b4_0, local_t2p_l3205_57510d8be1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3204_6d3c2657b4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Promise.prototype.finally called on non-object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_6)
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
                value_8 = local_t2p_l3204_6d3c2657b4_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3206_86e2320245_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3206_86e2320245_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3205_57510d8be1_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l3207_a50bf9ca46_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3207_a50bf9ca46_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3207_a50bf9ca46_16
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_20)
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l3204_6d3c2657b4_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("then")
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l3207_a50bf9ca46_16
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                value_29 = _Cell(value_28)
                                value_30 = local_t2p_l3207_a50bf9ca46_16
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                value_32 = _Cell(value_31)
                                value_33 = _Vector([value_29, value_32], 2)
                                local_t2p_l3208_8c1ef64650_33 = _roots.bind(_Cell(value_33))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = _roots.keep(local_t2p_l3208_8c1ef64650_33)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_invoke_7943____857c2c2647(state, value_25, value_26, value_37)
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
                value_39 = _Cell("")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(1.0)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3206_86e2320245_11
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3207_a50bf9ca46_16
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_314b80af8b0c.fn_t2p_rt_promise_ts_t2p_static_fn_13234____c14e5225ae(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _storage._copy_37f69ecb266d05(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _storage._copy_37f69ecb266d05(value_51, True)
                        value_53 = _Cell(value_52)
                        return value_47(value_50, value_53)
                    return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_t2p_static_fn_13234____c14e5225ae, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_t2p_static_fn_13234____c14e5225ae), (state, capture0, capture1,))
                value_54 = _roots.keep(value_47(value_43, value_46))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_39, value_40, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l3209_b4a043f9b4_56 = value_56
                _roots.scopes[-1].append(local_t2p_l3209_b4a043f9b4_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = _Cell("")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(1.0)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l3206_86e2320245_11
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l3207_a50bf9ca46_16
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _storage._copy_37f69ecb266d05(value_67, True)
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _storage._copy_37f69ecb266d05(value_70, True)
                        value_72 = _Cell(value_71)
                        return value_66(value_69, value_72)
                    return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7), (state, capture0, capture1,))
                value_73 = _roots.keep(value_66(value_62, value_65))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_58, value_59, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l3210_afda40da82_75 = value_75
                _roots.scopes[-1].append(local_t2p_l3210_afda40da82_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l3204_6d3c2657b4_0.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("then")
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = local_t2p_l3209_b4a043f9b4_56
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        value_83 = _Cell(value_82)
                        value_84 = local_t2p_l3210_afda40da82_75
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = _Vector([value_83, value_86], 2)
                        local_t2p_l3211_90eb69b7e1_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l3211_90eb69b7e1_87)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_invoke_7943____857c2c2647(state, value_79, value_80, value_91)
                _stmt_stack[-1].append(value_92)
                _roots.operands[0].append(value_92)
                return value_92
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16(state, local_t2p_l3337_33c6651242_0, local_t2p_l3338_42aff3d467_1) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_11665____d68a2f7e16 = True
    with state._heap.frame(state, (local_t2p_l3337_33c6651242_0, local_t2p_l3338_42aff3d467_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3337_33c6651242_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l3338_42aff3d467_1.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l3339_92be4676c5_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l3339_92be4676c5_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_5, value_7, value_17)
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
            return None
        except _Return as returned:
            return returned.value
