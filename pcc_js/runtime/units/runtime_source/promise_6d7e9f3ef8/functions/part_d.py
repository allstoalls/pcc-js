# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_resolveValue_3695____8bbae8e41d = False
def fn_t2p_rt_promise_ts_resolveValue_3695____8bbae8e41d(state, local_t2p_l3123_8779e9e419_0, local_t2p_l3124_e78ff10980_1) -> None:
    "Generated function: fn_t2p_rt_promise_ts_resolveValue_3695____8bbae8e41d"
    global _linked_fn_t2p_rt_promise_ts_resolveValue_3695____8bbae8e41d, unit_894a00b7c76c, unit_8bbb157562b1, unit_912eeadc70ed, unit_a3f5c78ce292, unit_d6b98c02d7a7, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_resolveValue_3695____8bbae8e41d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_resolveValue_3695____8bbae8e41d = True
    with state._heap.frame(state, (local_t2p_l3123_8779e9e419_0, local_t2p_l3124_e78ff10980_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3123_8779e9e419_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3124_e78ff10980_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._equal_37f69ecb266d05(value_4, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l3123_8779e9e419_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("Chaining cycle detected for promise #<Promise>")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_settle_2407____85e9637232(state, value_10, value_15, value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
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
                value_18 = local_t2p_l3124_e78ff10980_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 6
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3123_8779e9e419_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l3124_e78ff10980_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_settle_2407____85e9637232(state, value_23, value_26, value_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                local_t2p_l3125_a94cffe735_29 = _roots.bind(_Cell(value_29))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l3124_e78ff10980_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("then")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l3125_a94cffe735_29.value = _storage._store_37f69ecb266d05(local_t2p_l3125_a94cffe735_29.value, value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_32:
                        if value_32.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l3126_7f01332f94_37 = _roots.bind(_Cell(value_32.value))
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l3123_8779e9e419_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l3126_7f01332f94_37.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(True)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_settle_2407____85e9637232(state, value_41, value_44, value_45)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                        else:
                            raise
                except BaseException as value_32:
                    value_31 = value_32
                if not isinstance(value_31, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_31):
                            pass
                    except BaseException as value_32:
                        value_31 = value_32
                if value_31 is not None:
                    raise value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l3125_a94cffe735_29.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_49)
                value_51 = not (value_50)
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l3123_8779e9e419_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l3124_e78ff10980_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_settle_2407____85e9637232(state, value_54, value_57, value_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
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
                value_60 = local_t2p_l3125_a94cffe735_29.get()
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                local_t2p_l3127_07d2b2bf3b_61 = value_61
                _roots.scopes[-1].append(local_t2p_l3127_07d2b2bf3b_61)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l3123_8779e9e419_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l3124_e78ff10980_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3127_07d2b2bf3b_61
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2):
                    def invoke():
                        return unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618(state, capture0, capture1, capture2)
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _storage._copy_37f69ecb266d05(value_73, True)
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _storage._copy_37f69ecb266d05(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture2.get()
                        value_80 = _storage._copy_37f69ecb266d05(value_79, True)
                        value_81 = _Cell(value_80)
                        return value_72(value_75, value_78, value_81)
                    return _Function(unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618, invoke, clone, state._function_code(unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_static_fn_4320____9302d41618), (state, capture0, capture1, capture2,))
                value_82 = _roots.keep(value_72(value_65, value_68, value_71))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d(state, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c(state, value_85)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_many_18064____0ad0e53fed = False
def fn_t2p_rt_promise_ts_many_18064____0ad0e53fed(state, local_t2p_l3249_def8bdce5f_0, local_t2p_l3250_07b3ddc1e1_1, local_t2p_l3251_10fe7ea290_2):
    "Generated function: fn_t2p_rt_promise_ts_many_18064____0ad0e53fed"
    global _linked_fn_t2p_rt_promise_ts_many_18064____0ad0e53fed, unit_10a897eda7c4, unit_276a81d31fb4, unit_314b80af8b0c, unit_65cf4c55b078, unit_894a00b7c76c, unit_8a73b480b428, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b5e5486ca7f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_many_18064____0ad0e53fed:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_many_18064____0ad0e53fed = True
    with state._heap.frame(state, (local_t2p_l3249_def8bdce5f_0, local_t2p_l3250_07b3ddc1e1_1, local_t2p_l3251_10fe7ea290_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3249_def8bdce5f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3252_199b5cb9bc_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                local_t2p_l3253_937408518c_9 = _roots.bind(_Cell(value_9))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_11 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l3249_def8bdce5f_0.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell("resolve")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                                _stmt_stack[-1].append(value_17)
                                local_t2p_l3254_959eb5e5ea_17 = _roots.bind(_Cell(value_17))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l3254_959eb5e5ea_17.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_21)
                                value_23 = not (value_22)
                                if value_23:
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = _Cell("Promise resolve is not callable")
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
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
                                value_26 = local_t2p_l3250_07b3ddc1e1_1.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(0.0)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l3253_937408518c_9.value = _storage._store_37f69ecb266d05(local_t2p_l3253_937408518c_9.value, value_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_32 = _Vector([], 0)
                                        local_t2p_l3255_b5ae313434_32 = _roots.bind(_Cell(value_32))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_34 = _roots.keep(local_t2p_l3255_b5ae313434_32)
                                    value_35 = value_34
                                local_t2p_l3256_7af833cd4c_35 = _roots.bind(_Cell(value_35))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_37 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1086____0ac661f52f(1.0)
                                        local_t2p_l3257_9ebeba6641_37 = _roots.bind(_Cell(value_37))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_39 = _roots.keep(local_t2p_l3257_9ebeba6641_37)
                                    value_40 = value_39
                                local_t2p_l3258_b260416300_40 = _roots.bind(_Cell(value_40))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l3253_937408518c_9.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(0.0)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_44, value_45)
                                local_t2p_l3259_144c9f9242_46 = value_46
                            except (_Return, _Thrown) as _stmt_error:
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
                                while True:
                                    try:
                                        value_48 = local_t2p_l3259_144c9f9242_46
                                        value_49 = value_48 >= 0.0
                                        value_50 = value_49
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_50:
                                        break
                                    try:
                                        def value_51():
                                            nonlocal local_t2p_l3259_144c9f9242_46
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_52 = local_t2p_l3253_937408518c_9.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l3259_144c9f9242_46
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_54, value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    local_t2p_l3260_453502d88b_57 = value_57
                                                    _roots.scopes[-1].append(local_t2p_l3260_453502d88b_57)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_59 = local_t2p_l3256_7af833cd4c_35.get()
                                                    if value_59 is None:
                                                        raise PortableFault(1, None)
                                                    value_60 = value_59.get()
                                                    value_61 = len(value_60.cells)
                                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                                    value_63 = float(value_62)
                                                    local_t2p_l3261_f34926ec41_63 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_65 = local_t2p_l3256_7af833cd4c_35.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
                                                try:
                                                    value_70 = None
                                                    try:
                                                        value_72 = local_t2p_l3258_b260416300_40.get()
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        value_71 = value_73
                                                    except PortableFault as value_74:
                                                        value_70 = value_74
                                                        value_71 = None
                                                    value_75 = local_t2p_l3258_b260416300_40.get()
                                                    if value_75 is None:
                                                        raise PortableFault(1, None)
                                                    value_76 = value_75.get()
                                                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                    value_78 = value_77 + 1.0
                                                    if value_70 is not None:
                                                        raise value_70
                                                    value_71._cell(0).value = value_78
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_79 = local_t2p_l3254_959eb5e5ea_17.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l3249_def8bdce5f_0.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_85 = local_t2p_l3260_453502d88b_57
                                                            value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                                            value_87 = _Cell(value_86)
                                                            value_88 = _Vector([value_87], 1)
                                                            local_t2p_l3262_f0e64142cb_88 = _roots.bind(_Cell(value_88))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_90 = _roots.keep(local_t2p_l3262_f0e64142cb_88)
                                                        value_91 = value_90
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_81, value_84, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    local_t2p_l3263_280108fc7f_93 = value_93
                                                    _roots.scopes[-1].append(local_t2p_l3263_280108fc7f_93)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_95 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1046____a28f1c44f0(False)
                                                            local_t2p_l3264_8a226ad5bb_95 = _roots.bind(_Cell(value_95))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_97 = _roots.keep(local_t2p_l3264_8a226ad5bb_95)
                                                        value_98 = value_97
                                                    local_t2p_l3265_9f7e57829d_98 = value_98
                                                    _roots.scopes[-1].append(local_t2p_l3265_9f7e57829d_98)
                                                with _roots.heap.statement_context:
                                                    value_100 = local_t2p_l3251_10fe7ea290_2.get()
                                                    value_101 = value_100 == 1.0
                                                    value_102 = value_101
                                                    if not value_101:
                                                        value_103 = local_t2p_l3251_10fe7ea290_2.get()
                                                        value_104 = value_103 == 3.0
                                                        value_102 = value_104
                                                    if value_102:
                                                        value_106 = local_t2p_l3252_199b5cb9bc_7.get()
                                                        _stmt_stack[-1].append(value_106)
                                                        if value_106 is None:
                                                            raise PortableFault(1, None)
                                                        value_107 = value_106.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_105 = value_109
                                                    else:
                                                        value_110 = _Cell("")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l3251_10fe7ea290_2.get()
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = local_t2p_l3252_199b5cb9bc_7.get()
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l3256_7af833cd4c_35.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = local_t2p_l3258_b260416300_40.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = local_t2p_l3261_f34926ec41_63
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = local_t2p_l3265_9f7e57829d_98
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        def value_124(capture0, capture1, capture2, capture3, capture4, capture5):
                                                            def invoke(argument6, argument7):
                                                                return unit_10a897eda7c4.fn_t2p_rt_promise_ts_t2p_static_fn_18867____b69f5e3912(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_125 = capture0.get()
                                                                value_126 = _Cell(value_125)
                                                                value_127 = capture1.get()
                                                                value_128 = _Cell(value_127)
                                                                value_129 = capture2.get()
                                                                value_130 = _Cell(value_129)
                                                                value_131 = capture3.get()
                                                                value_132 = _Cell(value_131)
                                                                value_133 = capture4.get()
                                                                value_134 = _Cell(value_133)
                                                                value_135 = capture5.get()
                                                                value_136 = _Cell(value_135)
                                                                return value_124(value_126, value_128, value_130, value_132, value_134, value_136)
                                                            return _Function(unit_10a897eda7c4.fn_t2p_rt_promise_ts_t2p_static_fn_18867____b69f5e3912, invoke, clone, state._function_code(unit_10a897eda7c4.fn_t2p_rt_promise_ts_t2p_static_fn_18867____b69f5e3912), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                        value_137 = _roots.keep(value_124(value_113, value_115, value_117, value_119, value_121, value_123))
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_110, value_111, value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_105 = value_139
                                                    local_t2p_l3266_a268427019_139 = value_105
                                                    _roots.scopes[-1].append(local_t2p_l3266_a268427019_139)
                                                with _roots.heap.statement_context:
                                                    value_141 = local_t2p_l3251_10fe7ea290_2.get()
                                                    value_142 = value_141 == 0.0
                                                    value_143 = value_142
                                                    if not value_142:
                                                        value_144 = local_t2p_l3251_10fe7ea290_2.get()
                                                        value_145 = value_144 == 1.0
                                                        value_143 = value_145
                                                    if value_143:
                                                        value_147 = local_t2p_l3252_199b5cb9bc_7.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        if value_147 is None:
                                                            raise PortableFault(1, None)
                                                        value_148 = value_147.get()
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = (value_148._fields[2].get() if value_148._addressed & (1 << 2) else value_148._fields[2])
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                                                        _stmt_stack[-1].append(value_150)
                                                        value_146 = value_150
                                                    else:
                                                        value_151 = _Cell("")
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l3251_10fe7ea290_2.get()
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = local_t2p_l3252_199b5cb9bc_7.get()
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l3256_7af833cd4c_35.get()
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l3258_b260416300_40.get()
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = local_t2p_l3261_f34926ec41_63
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l3265_9f7e57829d_98
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        def value_165(capture0, capture1, capture2, capture3, capture4, capture5):
                                                            def invoke(argument6, argument7):
                                                                return unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_166 = capture0.get()
                                                                value_167 = _Cell(value_166)
                                                                value_168 = capture1.get()
                                                                value_169 = _Cell(value_168)
                                                                value_170 = capture2.get()
                                                                value_171 = _Cell(value_170)
                                                                value_172 = capture3.get()
                                                                value_173 = _Cell(value_172)
                                                                value_174 = capture4.get()
                                                                value_175 = _Cell(value_174)
                                                                value_176 = capture5.get()
                                                                value_177 = _Cell(value_176)
                                                                return value_165(value_167, value_169, value_171, value_173, value_175, value_177)
                                                            return _Function(unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add, invoke, clone, state._function_code(unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_static_fn_19254____93b0fa9add), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                        value_178 = _roots.keep(value_165(value_154, value_156, value_158, value_160, value_162, value_164))
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_151, value_152, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_146 = value_180
                                                    local_t2p_l3267_09875f257f_180 = value_146
                                                    _roots.scopes[-1].append(local_t2p_l3267_09875f257f_180)
                                                with _roots.heap.statement_context:
                                                    value_182 = local_t2p_l3263_280108fc7f_93
                                                    value_183 = _storage._copy_37f69ecb266d05(value_182, False)
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = _Cell(value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell("then")
                                                    _stmt_stack[-1].append(value_185)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_186 = local_t2p_l3266_a268427019_139
                                                            value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                                            value_188 = _Cell(value_187)
                                                            value_189 = local_t2p_l3267_09875f257f_180
                                                            value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                                                            value_191 = _Cell(value_190)
                                                            value_192 = _Vector([value_188, value_191], 2)
                                                            local_t2p_l3268_acd627d0bb_192 = _roots.bind(_Cell(value_192))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_194 = _roots.keep(local_t2p_l3268_acd627d0bb_192)
                                                        value_195 = value_194
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_invoke_7943____857c2c2647(state, value_184, value_185, value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                _stmt_stack.append([])
                                                try:
                                                    value_198 = local_t2p_l3253_937408518c_9.get()
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l3259_144c9f9242_46
                                                    value_202 = value_201 + 1.0
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_200, value_203)
                                                    local_t2p_l3259_144c9f9242_46 = value_204
                                                except (_Return, _Thrown) as _stmt_error:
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
                                value_205 = local_t2p_l3251_10fe7ea290_2.get()
                                value_206 = value_205 == 3.0
                                if value_206:
                                    try:
                                        value_207 = None
                                        try:
                                            value_209 = local_t2p_l3258_b260416300_40.get()
                                            if value_209 is None:
                                                raise PortableFault(1, None)
                                            value_210 = value_209.get()
                                            value_208 = value_210
                                        except PortableFault as value_211:
                                            value_207 = value_211
                                            value_208 = None
                                        value_212 = local_t2p_l3258_b260416300_40.get()
                                        if value_212 is None:
                                            raise PortableFault(1, None)
                                        value_213 = value_212.get()
                                        value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                                        value_215 = value_214 - 1.0
                                        if value_207 is not None:
                                            raise value_207
                                        value_208._cell(0).value = value_215
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_216 = local_t2p_l3258_b260416300_40.get()
                                        _stmt_stack[-1].append(value_216)
                                        if value_216 is None:
                                            raise PortableFault(1, None)
                                        value_217 = value_216.get()
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                                        value_219 = value_218 == 0.0
                                        if value_219:
                                            def value_220():
                                                nonlocal local_t2p_l3259_144c9f9242_46
                                                _stmt_stack.append([])
                                                try:
                                                    value_221 = local_t2p_l3256_7af833cd4c_35.get()
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_8a73b480b428.fn_t2p_rt_promise_ts_anyError_16765____2376d66239(state, value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_220()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_226 = local_t2p_l3251_10fe7ea290_2.get()
                                        value_227 = value_226 != 1.0
                                        if value_227:
                                            def value_228():
                                                nonlocal local_t2p_l3259_144c9f9242_46
                                                _stmt_stack.append([])
                                                try:
                                                    value_229 = local_t2p_l3252_199b5cb9bc_7.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = local_t2p_l3256_7af833cd4c_35.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = local_t2p_l3258_b260416300_40.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = local_t2p_l3251_10fe7ea290_2.get()
                                                    value_236 = _Cell(value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_completeMany_16942____71318ed357(state, value_230, value_232, value_234, value_236)
                                                    _stmt_stack[-1].append(value_237)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_228()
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
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l3269_da3862c4f4_237 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_239 = None
                                    try:
                                        try:
                                            def value_241():
                                                _stmt_stack.append([])
                                                try:
                                                    value_242 = local_t2p_l3253_937408518c_9.get()
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = _storage._copy_37f69ecb266d05(value_242, False)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_244)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_241()
                                        except _Thrown as value_240:
                                            if value_240.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l3270_edac18ac07_245 = _roots.bind(_Cell(value_240.value))
                                            else:
                                                raise
                                    except BaseException as value_240:
                                        value_239 = value_240
                                    if not isinstance(value_239, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_239):
                                                pass
                                        except BaseException as value_240:
                                            value_239 = value_240
                                    if value_239 is not None:
                                        raise value_239
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_247 = local_t2p_l3252_199b5cb9bc_7.get()
                                    _stmt_stack[-1].append(value_247)
                                    if value_247 is None:
                                        raise PortableFault(1, None)
                                    value_248 = value_247.get()
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = (value_248._fields[2].get() if value_248._addressed & (1 << 2) else value_248._fields[2])
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _storage._copy_37f69ecb266d05(value_249, False)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_254 = local_t2p_l3269_da3862c4f4_237.get()
                                            value_255 = _storage._copy_37f69ecb266d05(value_254, False)
                                            value_256 = _Cell(value_255)
                                            value_257 = _Vector([value_256], 1)
                                            local_t2p_l3271_64631f0be1_257 = _roots.bind(_Cell(value_257))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_259 = _roots.keep(local_t2p_l3271_64631f0be1_257)
                                        value_260 = value_259
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_251, value_253, value_261)
                                    _stmt_stack[-1].append(value_262)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            _stmt_stack.append([])
            try:
                value_263 = local_t2p_l3252_199b5cb9bc_7.get()
                _stmt_stack[-1].append(value_263)
                if value_263 is None:
                    raise PortableFault(1, None)
                value_264 = value_263.get()
                _stmt_stack[-1].append(value_264)
                value_265 = (value_264._fields[0].get() if value_264._addressed & (1 << 0) else value_264._fields[0])
                _stmt_stack[-1].append(value_265)
                value_266 = _storage._copy_37f69ecb266d05(value_265, False)
                _stmt_stack[-1].append(value_266)
                raise _Return(value_266)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e, unit_314b80af8b0c
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_8005c8d13e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_promisePrototype_1448__0bc62b205e(state)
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
