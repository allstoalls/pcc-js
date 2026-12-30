# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a = False
def fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, local_t2p_l4394_59d64e4a19_0):
    "Generated function: fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a"
    global _linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a, unit_13172fe69da3, unit_232313f05355, unit_65cf4c55b078
    if not _linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        _linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a = True
    with state._heap.frame(state, (local_t2p_l4394_59d64e4a19_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(False)
                        local_t2p_l4395_dfd8ef36df_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l4395_dfd8ef36df_2)
                    value_5 = value_4
                local_t2p_l4396_912d7539aa_5 = value_5
                _roots.scopes[-1].append(local_t2p_l4396_912d7539aa_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_9 = local_t2p_l4394_59d64e4a19_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4396_912d7539aa_5
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_722c8d56560652(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_14(value_17, value_19)
                    return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a), (state, capture0, capture1,))
                value_20 = _roots.keep(value_14(value_11, value_13))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_7, value_8, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l4397_fa1a301610_22 = value_22
                _roots.scopes[-1].append(local_t2p_l4397_fa1a301610_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_26 = local_t2p_l4394_59d64e4a19_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4396_912d7539aa_5
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _storage._copy_722c8d56560652(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        return value_31(value_34, value_36)
                    return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c), (state, capture0, capture1,))
                value_37 = _roots.keep(value_31(value_28, value_30))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_24, value_25, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l4398_d58d484934_39 = value_39
                _roots.scopes[-1].append(local_t2p_l4398_d58d484934_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l4394_59d64e4a19_0.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        value_43 = local_t2p_l4397_fa1a301610_22
                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                        value_45 = local_t2p_l4398_d58d484934_39
                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                        value_47 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_42, value_44, value_46)
                        local_t2p_l4399_5040843cd2_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l4399_5040843cd2_47)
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

_linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07 = False
def fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07(state, local_t2p_l4411_2d2ba2cc9b_0, local_t2p_l4412_7e36dbdda2_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07"
    global _linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07 = True
    with state._heap.frame(state, (local_t2p_l4411_2d2ba2cc9b_0, local_t2p_l4412_7e36dbdda2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Promise constructor cannot be invoked without 'new'")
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

_linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc = False
def fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, local_t2p_l4458_43e0632b4b_0, local_t2p_l4459_8ac8729edc_1, local_t2p_l4460_da3259dc5f_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc, unit_10a897eda7c4, unit_1939b7e81368, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc = True
    with state._heap.frame(state, (local_t2p_l4458_43e0632b4b_0, local_t2p_l4459_8ac8729edc_1, local_t2p_l4460_da3259dc5f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l4458_43e0632b4b_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l4461_3a8ba8cc10_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l4461_3a8ba8cc10_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_5, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l4462_8e720061ae_14 = value_14
                _roots.scopes[-1].append(local_t2p_l4462_8e720061ae_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l4462_8e720061ae_14
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4459_8ac8729edc_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4460_da3259dc5f_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_18, value_21, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995 = False
def fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, local_t2p_l4481_b2022ef107_0, local_t2p_l4482_a2d4d9a5e4_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995"
    global _linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995, unit_13172fe69da3, unit_232313f05355, unit_51fda80c043a, unit_83e9fd0f714b, unit_894a00b7c76c, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995 = True
    with state._heap.frame(state, (local_t2p_l4481_b2022ef107_0, local_t2p_l4482_a2d4d9a5e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4481_b2022ef107_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Promise.prototype.finally called on non-object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6)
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
                value_8 = local_t2p_l4481_b2022ef107_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l4483_97db60f39c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l4483_97db60f39c_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4482_a2d4d9a5e4_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l4484_89303c79b1_16 = value_16
                _roots.scopes[-1].append(local_t2p_l4484_89303c79b1_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l4484_89303c79b1_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_20)
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l4481_b2022ef107_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("then")
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l4484_89303c79b1_16
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                value_29 = _Cell(value_28)
                                value_30 = local_t2p_l4484_89303c79b1_16
                                value_31 = _storage._copy_722c8d56560652(value_30, False)
                                value_32 = _Cell(value_31)
                                value_33 = _Vector([value_29, value_32], 2)
                                local_t2p_l4485_e420d978ed_33 = _roots.bind(_Cell(value_33))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = _roots.keep(local_t2p_l4485_e420d978ed_33)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_25, value_26, value_37)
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
                value_41 = local_t2p_l4483_97db60f39c_11
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4484_89303c79b1_16
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _storage._copy_722c8d56560652(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _storage._copy_722c8d56560652(value_51, True)
                        value_53 = _Cell(value_52)
                        return value_47(value_50, value_53)
                    return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3), (state, capture0, capture1,))
                value_54 = _roots.keep(value_47(value_43, value_46))
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_39, value_40, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l4486_f42f974e33_56 = value_56
                _roots.scopes[-1].append(local_t2p_l4486_f42f974e33_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_60 = local_t2p_l4483_97db60f39c_11
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l4484_89303c79b1_16
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _storage._copy_722c8d56560652(value_67, True)
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _storage._copy_722c8d56560652(value_70, True)
                        value_72 = _Cell(value_71)
                        return value_66(value_69, value_72)
                    return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e), (state, capture0, capture1,))
                value_73 = _roots.keep(value_66(value_62, value_65))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_58, value_59, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l4487_d5d5704fa8_75 = value_75
                _roots.scopes[-1].append(local_t2p_l4487_d5d5704fa8_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l4481_b2022ef107_0.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _storage._copy_722c8d56560652(value_77, False)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("then")
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = local_t2p_l4486_f42f974e33_56
                        value_82 = _storage._copy_722c8d56560652(value_81, False)
                        value_83 = _Cell(value_82)
                        value_84 = local_t2p_l4487_d5d5704fa8_75
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = _Vector([value_83, value_86], 2)
                        local_t2p_l4488_b8c2178a11_87 = _roots.bind(_Cell(value_87))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l4488_b8c2178a11_87)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_79, value_80, value_91)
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

_linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0 = False
def fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, local_t2p_l4568_7391e9cef0_0, local_t2p_l4569_a9b56d4d59_1, local_t2p_l4570_d5d98b2e2f_2, local_t2p_l4571_9dff60c1c3_3) -> None:
    "Generated function: fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0"
    global _linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0 = True
    with state._heap.frame(state, (local_t2p_l4568_7391e9cef0_0, local_t2p_l4569_a9b56d4d59_1, local_t2p_l4570_d5d98b2e2f_2, local_t2p_l4571_9dff60c1c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4568_7391e9cef0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4568_7391e9cef0_0.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8.tag != 7:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l4569_a9b56d4d59_1.get()
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l4569_a9b56d4d59_1.get()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l4570_d5d98b2e2f_2.get()
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l4571_9dff60c1c3_3.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_14, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_10, value_12, value_20, value_21, value_22, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943(state, local_t2p_l4639_6461d112d1_0, local_t2p_l4640_b303617992_1, local_t2p_l4641_4565587707_2):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l4639_6461d112d1_0.get()
            value_5 = _storage._copy_722c8d56560652(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4639_6461d112d1_0, local_t2p_l4640_b303617992_1, local_t2p_l4641_4565587707_2, _leaf_result))

_linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150 = False
def fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e(state)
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
