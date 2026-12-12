# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855 = False
def fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855(state, local_t2p_l3117_5fc5e3bfd6_0):
    "Generated function: fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855"
    global _linked_fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855, unit_314b80af8b0c, unit_65cf4c55b078, unit_d6b98c02d7a7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855 = True
    with state._heap.frame(state, (local_t2p_l3117_5fc5e3bfd6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1046____a28f1c44f0(False)
                        local_t2p_l3118_3b84a237d3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l3118_3b84a237d3_2)
                    value_5 = value_4
                local_t2p_l3119_29b6ccba9a_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3119_29b6ccba9a_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3117_5fc5e3bfd6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3119_29b6ccba9a_5
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_static_fn_3209____b9f8683a1f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_14(value_17, value_19)
                    return _Function(unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_static_fn_3209____b9f8683a1f, invoke, clone, state._function_code(unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_static_fn_3209____b9f8683a1f), (state, capture0, capture1,))
                value_20 = _roots.keep(value_14(value_11, value_13))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_7, value_8, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3120_f328fcec97_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3120_f328fcec97_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3117_5fc5e3bfd6_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3119_29b6ccba9a_5
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_314b80af8b0c.fn_t2p_rt_promise_ts_t2p_static_fn_3449____1f098fa8f7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _storage._copy_37f69ecb266d05(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        return value_31(value_34, value_36)
                    return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_t2p_static_fn_3449____1f098fa8f7, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_t2p_static_fn_3449____1f098fa8f7), (state, capture0, capture1,))
                value_37 = _roots.keep(value_31(value_28, value_30))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_24, value_25, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l3121_ba47a88579_39 = value_39
                _roots.scopes[-1].append(local_t2p_l3121_ba47a88579_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l3117_5fc5e3bfd6_0.get()
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        value_43 = local_t2p_l3120_f328fcec97_22
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        value_45 = local_t2p_l3121_ba47a88579_39
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        value_47 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(value_42, value_44, value_46)
                        local_t2p_l3122_b8f189c34b_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l3122_b8f189c34b_47)
                    value_50 = value_49
                _roots.operands[0].append(value_50)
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

_linked_fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85 = False
def fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85(state, local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85"
    global _linked_fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_promiseConstruct_8064__e133366d85 = True
    with state._heap.frame(state, (local_t2p_l3148_6f6045b7e7_0, local_t2p_l3149_b822c2e052_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3149_b822c2e052_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3150_e6c8b2b259_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3150_e6c8b2b259_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3150_e6c8b2b259_6
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l3150_e6c8b2b259_6
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe(state, value_15)
                        value_17 = "Promise resolver " + value_16
                        value_18 = value_17 + " is not a function"
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        raise _Return(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l3148_6f6045b7e7_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 != 6
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("t2p: Promise construction needs its allocated receiver")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        raise _Return(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l3151_dfbaa1d4ad_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l3151_dfbaa1d4ad_27)
                            value_30 = value_29
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Vector([], 0)
                                local_t2p_l3152_f7d00e373d_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l3152_f7d00e373d_31)
                            value_34 = value_33
                        value_35 = -(1.0)
                        value_36 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_7517____a07b7be4cd(0.0, value_26, value_30, value_34, False, value_35))
                        local_t2p_l3153_374439c096_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l3153_374439c096_36)
                    value_39 = value_38
                local_t2p_l3154_7cdae9ef5a_39 = value_39
                _roots.scopes[-1].append(local_t2p_l3154_7cdae9ef5a_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = None
                try:
                    value_43 = local_t2p_l3148_6f6045b7e7_0.get()
                    if value_43.tag != 6:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_42 = value_45
                except PortableFault as value_46:
                    value_41 = value_46
                    value_42 = None
                value_47 = local_t2p_l3154_7cdae9ef5a_39
                value_48 = _Cell(value_47)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(23, [value_48])
                if value_41 is not None:
                    raise value_41
                value_42._cell(5).value = _storage._store_798546d244897c(value_42._cell(5).value, value_49)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l3148_6f6045b7e7_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = fn_t2p_rt_promise_ts_resolvingFunctions_306_1cad376855(state, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l3155_6f830824e2_53 = value_53
                _roots.scopes[-1].append(local_t2p_l3155_6f830824e2_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l3150_e6c8b2b259_6
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            with _roots.heap.scope_context:
                                try:
                                    value_62 = local_t2p_l3155_6f830824e2_53
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                    value_66 = _Cell(value_65)
                                    value_67 = local_t2p_l3155_6f830824e2_53
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                    value_71 = _Cell(value_70)
                                    value_72 = _Vector([value_66, value_71], 2)
                                    local_t2p_l3156_e573643a58_72 = _roots.bind(_Cell(value_72))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_74 = _roots.keep(local_t2p_l3156_e573643a58_72)
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_59, value_61, value_76)
                            _stmt_stack[-1].append(value_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_56:
                        if value_56.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l3157_c341b06b76_77 = _roots.bind(_Cell(value_56.value))
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l3155_6f830824e2_53
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_86 = local_t2p_l3157_c341b06b76_77.get()
                                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                            value_88 = _Cell(value_87)
                                            value_89 = _Vector([value_88], 1)
                                            local_t2p_l3158_8691571d4f_89 = _roots.bind(_Cell(value_89))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_91 = _roots.keep(local_t2p_l3158_8691571d4f_89)
                                        value_92 = value_91
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_83, value_85, value_93)
                                    _stmt_stack[-1].append(value_94)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_56:
                    value_55 = value_56
                if not isinstance(value_55, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_55):
                            pass
                    except BaseException as value_56:
                        value_55 = value_56
                if value_55 is not None:
                    raise value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_95)
                raise _Return(value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4 = False
def fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4(state, local_t2p_l3246_930081bc08_0, local_t2p_l3247_7657c92deb_1):
    "Generated function: fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4"
    global _linked_fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_settledResult_17570____4c960c18c4 = True
    with state._heap.frame(state, (local_t2p_l3246_930081bc08_0, local_t2p_l3247_7657c92deb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3248_bc24b03d78_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3248_bc24b03d78_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3248_bc24b03d78_3
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("status")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3247_7657c92deb_1.get()
                if value_9:
                    value_10 = "rejected"
                else:
                    value_10 = "fulfilled"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_7, value_8, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3248_bc24b03d78_3
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3247_7657c92deb_1.get()
                if value_18:
                    value_19 = "reason"
                else:
                    value_19 = "value"
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3246_930081bc08_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_17, value_20, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l3248_bc24b03d78_3
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[0].append(value_26)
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

_linked_fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29 = False
def fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29"
    global _linked_fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29, unit_4f0fc2f83cfb, unit_73e301235121
    if not _linked_fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29:
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3292_0ac763669d_0 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l3292_0ac763669d_0
                            value_3 = state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.get()
                            if value_3 is None:
                                raise PortableFault(1, None)
                            value_4 = value_3.get()
                            value_5 = len(value_4.cells)
                            value_6 = int(value_5) & ((1 << 64) - 1)
                            value_7 = float(value_6)
                            value_8 = value_2 < value_7
                            value_9 = value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.get()
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = local_t2p_l3292_0ac763669d_0
                                    value_13 = value_12
                                    if math.isnan(value_13):
                                        value_13 = 0
                                    elif math.isinf(value_13):
                                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                                    else:
                                        value_13 = int(value_13)
                                    value_14 = int(value_13) & ((1 << 64) - 1)
                                    if value_14 < 0 or value_14 >= len(value_11.cells):
                                        raise PortableFault(1, None)
                                    value_15 = value_11.cells[value_14].get()
                                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                    local_t2p_l3293_21507ef8c5_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_18 = local_t2p_l3293_21507ef8c5_16.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                                    value_20 = value_19 == 6
                                    if value_20:
                                        def value_21():
                                            nonlocal local_t2p_l3292_0ac763669d_0
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_22 = local_t2p_l3293_21507ef8c5_16.get()
                                                    if value_22.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_23 = value_22._read(0)
                                                    if value_23 is None:
                                                        raise PortableFault(1, None)
                                                    value_24 = value_23.get()
                                                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                                                    value_26 = _storage._copy_798546d244897c(value_25, False)
                                                    local_t2p_l3294_5eb8c8f3f4_26 = value_26
                                                    _roots.scopes[-1].append(local_t2p_l3294_5eb8c8f3f4_26)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_28 = local_t2p_l3294_5eb8c8f3f4_26
                                                    value_30 = _storage._read_tag_798546d244897c(value_28, _stmt_stack[-1])
                                                    value_31 = value_30 == 23
                                                    value_32 = value_31
                                                    if value_31:
                                                        value_33 = local_t2p_l3294_5eb8c8f3f4_26
                                                        if value_33.tag != 23:
                                                            raise PortableFault(1, None)
                                                        value_34 = value_33.cells[0].get()
                                                        _stmt_stack[-1].append(value_34)
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_35 = value_34.get()
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                                                        value_37 = not (value_36)
                                                        value_32 = value_37
                                                    if value_32:
                                                        with _roots.heap.statement_context:
                                                            value_38 = _Cell("t2p: unhandled Promise rejection diagnostics and process hooks are not translated yet")
                                                            _stmt_stack[-1].append(value_38)
                                                            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                                                            _stmt_stack[-1].append(value_39)
                                                    else:
                                                        pass
                                        value_21()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_40 = local_t2p_l3292_0ac763669d_0
                                value_41 = value_40 + 1.0
                                local_t2p_l3292_0ac763669d_0 = value_41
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
                        value_42 = _Vector([], 0)
                        local_t2p_l3295_3bf6f7cfa3_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l3295_3bf6f7cfa3_42)
                    value_45 = value_44
                state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.value = value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2(state, local_t2p_l3334_6023e9d619_0, local_t2p_l3335_fc2ee58157_1, local_t2p_l3336_39d487ea1c_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2, unit_85e7203d7b78
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2 = True
    with state._heap.frame(state, (local_t2p_l3334_6023e9d619_0, local_t2p_l3335_fc2ee58157_1, local_t2p_l3336_39d487ea1c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3334_6023e9d619_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3336_39d487ea1c_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3335_fc2ee58157_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_85e7203d7b78.fn_t2p_rt_promise_ts_reaction_9070____01781886ff(state, value_5, value_8, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7(state, local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1, local_t2p_l3362_08d795fbff_2, local_t2p_l3363_e13e180e3d_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7, unit_10a897eda7c4, unit_978244ecfe9e, unit_b5e5486ca7f1, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13646____5125b2e2e7 = True
    with state._heap.frame(state, (local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1, local_t2p_l3362_08d795fbff_2, local_t2p_l3363_e13e180e3d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3363_e13e180e3d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3364_5f23bf9acb_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3364_5f23bf9acb_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3361_8882c635ea_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l3365_7063b1b2c3_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l3365_7063b1b2c3_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_12, value_14, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l3366_581440afe5_20 = value_20
                _roots.scopes[-1].append(local_t2p_l3366_581440afe5_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3360_c1c6c3d2ea_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l3366_581440afe5_20
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l3367_be212fd8c5_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l3367_be212fd8c5_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_promiseResolve_14082___f1faa1cd25(state, value_24, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l3368_dc984f49db_33 = value_33
                _roots.scopes[-1].append(local_t2p_l3368_dc984f49db_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = _Cell("")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3364_5f23bf9acb_8
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0):
                    def invoke(argument1, argument2):
                        return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_13902____ec015f9a2c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_37f69ecb266d05(value_41, True)
                        value_43 = _Cell(value_42)
                        return value_40(value_43)
                    return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_13902____ec015f9a2c, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_13902____ec015f9a2c), (state, capture0,))
                value_44 = _roots.keep(value_40(value_39))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_35, value_36, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l3369_acfb73e2cc_46 = value_46
                _roots.scopes[-1].append(local_t2p_l3369_acfb73e2cc_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l3368_dc984f49db_33
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("then")
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    try:
                        value_52 = local_t2p_l3369_acfb73e2cc_46
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        value_54 = _Cell(value_53)
                        value_55 = _Vector([value_54], 1)
                        local_t2p_l3370_96cb4c03b2_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l3370_96cb4c03b2_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_invoke_7943____857c2c2647(state, value_50, value_51, value_59)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd, unit_10a897eda7c4
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_88f29e52dd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_t2p_top_22898_done___i_ed8fd08af5(state)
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
