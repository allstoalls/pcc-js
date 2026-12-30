# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd = False
def fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, local_t2p_l29_4c5d1997b2_0):
    "Generated function: fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd"
    global _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd, unit_232313f05355, unit_3709fadcad49, unit_65cf4c55b078, unit_8a73b480b428, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_3)
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = value_6.tag
                        value_8 = value_7 == 7
                        value_9 = value_8
                        if value_8:
                            value_10 = local_t2p_l29_4c5d1997b2_0.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10.tag != 7:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                            value_15 = value_14 == 4
                            value_9 = value_15
                        if value_9:
                            _stmt_stack.append([])
                            try:
                                value_16 = _Cell("t2p: Promise capability needs the source function constructor protocol")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_16)
                                _stmt_stack[-1].append(value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_19)
                        value_21 = value_20 + " is not a constructor"
                        value_22 = "" + value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
                        _stmt_stack[-1].append(value_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_28 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_25, value_26, value_27)
                                local_t2p_l30_f4b3324412_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l30_f4b3324412_28)
                            value_31 = value_30
                        _roots.operands[0].append(value_31)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_35 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_32, value_33, value_34)
                        local_t2p_l31_c45a39a612_35 = _roots.bind(_Cell(value_35))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l31_c45a39a612_35)
                    value_38 = value_37
                local_t2p_l32_adacdc6612_38 = value_38
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(2.0)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l32_adacdc6612_38
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0):
                    def invoke(argument1, argument2):
                        return unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        return value_44(value_46)
                    return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e), (state, capture0,))
                value_47 = _roots.keep(value_44(value_43))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_40, value_41, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l33_2273933e52_49 = value_49
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = None
                try:
                    value_53 = local_t2p_l32_adacdc6612_38
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_52 = value_54
                except PortableFault as value_55:
                    value_51 = value_55
                    value_52 = None
                value_56 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l33_2273933e52_49
                        value_59 = _Cell(value_58)
                        value_60 = _Vector([value_59], 1)
                        local_t2p_l34_ff37ecc8ca_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l34_ff37ecc8ca_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_57, value_64)
                _stmt_stack[-1].append(value_65)
                if value_51 is not None:
                    raise value_51
                value_52._cell(0).value = value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l32_adacdc6612_38
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_69)
                value_71 = not (value_70)
                value_72 = value_71
                if not value_71:
                    value_73 = local_t2p_l32_adacdc6612_38
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73.get()
                    _stmt_stack[-1].append(value_74)
                    value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_76)
                    value_78 = not (value_77)
                    value_72 = value_78
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_79 = _Cell("Promise resolve or reject function is not callable")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_79)
                        _stmt_stack[-1].append(value_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l32_adacdc6612_38
                _roots.operands[0].append(value_81)
                return value_81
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

_linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19 = False
def fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19, unit_14232b3dff1b, unit_232313f05355, unit_276a81d31fb4, unit_314b80af8b0c, unit_4f0fc2f83cfb, unit_65cf4c55b078, unit_7b3fe7ddb961, unit_83e9fd0f714b, unit_894a00b7c76c, unit_8a73b480b428, unit_912eeadc70ed, unit_978244ecfe9e, unit_b5e5486ca7f1, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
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
                                    return unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l196_c7afb23433_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l196_c7afb23433_12)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = local_t2p_l196_c7afb23433_12
                            state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.value = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l196_c7afb23433_12
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f(state, value_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("constructor")
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l196_c7afb23433_12
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(True)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_19, value_20, value_22, value_23, value_24, value_25)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_27 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                            value_28 = value_27
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_28,))
                            local_t2p_l197_205f8a75d2_29 = value_29
                            _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_29)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l197_205f8a75d2_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("then")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(2.0)
                            _stmt_stack[-1].append(value_34)
                            def value_35():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_35()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad), (state, ))
                            value_36 = _roots.keep(value_35())
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_32, value_33, value_34, value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l197_205f8a75d2_29
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("catch")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            def value_43():
                                def invoke(argument0, argument1):
                                    return unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_43()
                                return _Function(unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2, invoke, clone, state._function_code(unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2), (state, ))
                            value_44 = _roots.keep(value_43())
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_40, value_41, value_42, value_45)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l197_205f8a75d2_29
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("finally")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(1.0)
                            _stmt_stack[-1].append(value_50)
                            def value_51():
                                def invoke(argument0, argument1):
                                    return unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_51()
                                return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995), (state, ))
                            value_52 = _roots.keep(value_51())
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_48, value_49, value_50, value_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l196_c7afb23433_12
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("resolve")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(1.0)
                            _stmt_stack[-1].append(value_58)
                            def value_59():
                                def invoke(argument0, argument1):
                                    return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_59()
                                return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070), (state, ))
                            value_60 = _roots.keep(value_59())
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_56, value_57, value_58, value_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l196_c7afb23433_12
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell("reject")
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(1.0)
                            _stmt_stack[-1].append(value_66)
                            def value_67():
                                def invoke(argument0, argument1):
                                    return unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_67()
                                return _Function(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1, invoke, clone, state._function_code(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1), (state, ))
                            value_68 = _roots.keep(value_67())
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_64, value_65, value_66, value_69)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l196_c7afb23433_12
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("all")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(1.0)
                            _stmt_stack[-1].append(value_74)
                            def value_75():
                                def invoke(argument0, argument1):
                                    return unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_75()
                                return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3), (state, ))
                            value_76 = _roots.keep(value_75())
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_72, value_73, value_74, value_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l196_c7afb23433_12
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell("race")
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(1.0)
                            _stmt_stack[-1].append(value_82)
                            def value_83():
                                def invoke(argument0, argument1):
                                    return unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_83()
                                return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3), (state, ))
                            value_84 = _roots.keep(value_83())
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_80, value_81, value_82, value_85)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_87 = local_t2p_l196_c7afb23433_12
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("allSettled")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(1.0)
                            _stmt_stack[-1].append(value_90)
                            def value_91():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_91()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245), (state, ))
                            value_92 = _roots.keep(value_91())
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_88, value_89, value_90, value_93)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l196_c7afb23433_12
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell("any")
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(1.0)
                            _stmt_stack[-1].append(value_98)
                            def value_99():
                                def invoke(argument0, argument1):
                                    return unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_99()
                                return _Function(unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce, invoke, clone, state._function_code(unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce), (state, ))
                            value_100 = _roots.keep(value_99())
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_96, value_97, value_98, value_101)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_103 = local_t2p_l196_c7afb23433_12
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("withResolvers")
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(0.0)
                            _stmt_stack[-1].append(value_106)
                            def value_107():
                                def invoke(argument0, argument1):
                                    return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_107()
                                return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786), (state, ))
                            value_108 = _roots.keep(value_107())
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_104, value_105, value_106, value_109)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_111 = local_t2p_l196_c7afb23433_12
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("try")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(1.0)
                            _stmt_stack[-1].append(value_114)
                            def value_115():
                                def invoke(argument0, argument1):
                                    return unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_115()
                                return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c), (state, ))
                            value_116 = _roots.keep(value_115())
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_112, value_113, value_114, value_117)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_119 = local_t2p_l196_c7afb23433_12
                            value_120 = value_119.tag
                            value_121 = value_120 == 7
                            if value_121:
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l196_c7afb23433_12
                                    if value_122.tag != 7:
                                        raise PortableFault(1, None)
                                    value_123 = value_122._read(0)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l197_205f8a75d2_29
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(False)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(False)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(False)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_124, value_125, value_127, value_128, value_129, value_130)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l196_c7afb23433_12
                                    if value_132.tag != 7:
                                        raise PortableFault(1, None)
                                    value_133 = value_132._read(0)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell("Promise")
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_134, value_135)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_137 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell("Promise.prototype")
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_138, value_139)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_141 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                                    value_142 = _Cell(value_141)
                                    value_143 = _Vector([value_142], 1)
                                    local_t2p_l198_da5bf2b888_143 = _roots.bind(_Cell(value_143))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = _roots.keep(local_t2p_l198_da5bf2b888_143)
                                value_146 = value_145
                            local_t2p_l199_7c77063e68_146 = _roots.bind(_Cell(value_146))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_148 = local_t2p_l196_c7afb23433_12
                            value_149 = value_148.tag
                            value_150 = value_149 == 7
                            if value_150:
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l199_7c77063e68_146.get()
                                    _stmt_stack[-1].append(value_151)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = local_t2p_l196_c7afb23433_12
                                    if value_153.tag != 7:
                                        raise PortableFault(1, None)
                                    value_154 = value_153._read(0)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = value_152.capacity
                                    try:
                                        value_152.cells.append(_Cell(value_154))
                                        value_156 = len(value_152.cells)
                                        value_152.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                        if value_152.capacity != value_155:
                                            value_152.owner = object()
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
                                local_t2p_l200_41909c15b8_156 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_158 = local_t2p_l200_41909c15b8_156
                                        value_159 = local_t2p_l199_7c77063e68_146.get()
                                        if value_159 is None:
                                            raise PortableFault(1, None)
                                        value_160 = value_159.get()
                                        value_161 = len(value_160.cells)
                                        value_162 = int(value_161) & ((1 << 64) - 1)
                                        value_163 = float(value_162)
                                        value_164 = value_158 < value_163
                                        value_165 = value_164
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_165:
                                        break
                                    try:
                                        def value_166():
                                            nonlocal local_t2p_l200_41909c15b8_156
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l201_6cec617665_166 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_168 = local_t2p_l201_6cec617665_166
                                                            value_169 = local_t2p_l199_7c77063e68_146.get()
                                                            if value_169 is None:
                                                                raise PortableFault(1, None)
                                                            value_170 = value_169.get()
                                                            value_171 = local_t2p_l200_41909c15b8_156
                                                            value_172 = value_171
                                                            if math.isnan(value_172):
                                                                value_172 = 0
                                                            elif math.isinf(value_172):
                                                                value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                                            else:
                                                                value_172 = int(value_172)
                                                            value_173 = int(value_172) & ((1 << 64) - 1)
                                                            if value_173 < 0 or value_173 >= len(value_170.cells):
                                                                raise PortableFault(1, None)
                                                            value_174 = value_170.cells[value_173].get()
                                                            if value_174 is None:
                                                                raise PortableFault(1, None)
                                                            value_175 = value_174.get()
                                                            value_176 = (value_175._fields[3].get() if value_175._addressed & (1 << 3) else value_175._fields[3])
                                                            if value_176 is None:
                                                                raise PortableFault(1, None)
                                                            value_177 = value_176.get()
                                                            value_178 = len(value_177.cells)
                                                            value_179 = int(value_178) & ((1 << 64) - 1)
                                                            value_180 = float(value_179)
                                                            value_181 = value_168 < value_180
                                                            value_182 = value_181
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_182:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_183 = local_t2p_l199_7c77063e68_146.get()
                                                                    if value_183 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_184 = value_183.get()
                                                                    value_185 = local_t2p_l200_41909c15b8_156
                                                                    value_186 = value_185
                                                                    if math.isnan(value_186):
                                                                        value_186 = 0
                                                                    elif math.isinf(value_186):
                                                                        value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                                                                    else:
                                                                        value_186 = int(value_186)
                                                                    value_187 = int(value_186) & ((1 << 64) - 1)
                                                                    if value_187 < 0 or value_187 >= len(value_184.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_188 = value_184.cells[value_187].get()
                                                                    if value_188 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_189 = value_188.get()
                                                                    value_190 = (value_189._fields[3].get() if value_189._addressed & (1 << 3) else value_189._fields[3])
                                                                    if value_190 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_191 = value_190.get()
                                                                    value_192 = local_t2p_l201_6cec617665_166
                                                                    value_193 = value_192
                                                                    if math.isnan(value_193):
                                                                        value_193 = 0
                                                                    elif math.isinf(value_193):
                                                                        value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                                                    else:
                                                                        value_193 = int(value_193)
                                                                    value_194 = int(value_193) & ((1 << 64) - 1)
                                                                    if value_194 < 0 or value_194 >= len(value_191.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_195 = value_191.cells[value_194].get()
                                                                    local_t2p_l202_29620d5fd4_195 = value_195
                                                                    _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_195)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_197 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.get()
                                                                    _stmt_stack[-1].append(value_197)
                                                                    if value_197 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_198 = value_197.get()
                                                                    _stmt_stack[-1].append(value_198)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_199 = local_t2p_l199_7c77063e68_146.get()
                                                                            if value_199 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_200 = value_199.get()
                                                                            value_201 = local_t2p_l200_41909c15b8_156
                                                                            value_202 = value_201
                                                                            if math.isnan(value_202):
                                                                                value_202 = 0
                                                                            elif math.isinf(value_202):
                                                                                value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                                                                            else:
                                                                                value_202 = int(value_202)
                                                                            value_203 = int(value_202) & ((1 << 64) - 1)
                                                                            if value_203 < 0 or value_203 >= len(value_200.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_204 = value_200.cells[value_203].get()
                                                                            value_205 = local_t2p_l202_29620d5fd4_195
                                                                            if value_205 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_206 = value_205.get()
                                                                            value_207 = (value_206._fields[0].get() if value_206._addressed & (1 << 0) else value_206._fields[0])
                                                                            value_208 = local_t2p_l202_29620d5fd4_195
                                                                            if value_208 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_209 = value_208.get()
                                                                            value_210 = (value_209._fields[1].get() if value_209._addressed & (1 << 1) else value_209._fields[1])
                                                                            value_211 = local_t2p_l202_29620d5fd4_195
                                                                            if value_211 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_212 = value_211.get()
                                                                            value_213 = (value_212._fields[2].get() if value_212._addressed & (1 << 2) else value_212._fields[2])
                                                                            value_214 = local_t2p_l202_29620d5fd4_195
                                                                            if value_214 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_215 = value_214.get()
                                                                            value_216 = (value_215._fields[3].get() if value_215._addressed & (1 << 3) else value_215._fields[3])
                                                                            value_217 = local_t2p_l202_29620d5fd4_195
                                                                            if value_217 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_218 = value_217.get()
                                                                            value_219 = (value_218._fields[4].get() if value_218._addressed & (1 << 4) else value_218._fields[4])
                                                                            value_220 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(value_204, value_207, value_210, value_213, value_216, value_219)
                                                                            local_t2p_l203_4e0e49947a_220 = _roots.bind(_Cell(value_220))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_222 = _roots.keep(local_t2p_l203_4e0e49947a_220)
                                                                        value_223 = value_222
                                                                    value_224 = value_198.capacity
                                                                    try:
                                                                        value_198.cells.append(_Cell(value_223))
                                                                        value_225 = len(value_198.cells)
                                                                        value_198.capacity = value_224 if value_225 <= value_224 else max(value_225, max(1, value_224 * 2))
                                                                        if value_198.capacity != value_224:
                                                                            value_198.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_226 = local_t2p_l201_6cec617665_166
                                                                value_227 = value_226 + 1.0
                                                                local_t2p_l201_6cec617665_166 = value_227
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_166()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_228():
                                            nonlocal local_t2p_l200_41909c15b8_156
                                            try:
                                                value_229 = local_t2p_l200_41909c15b8_156
                                                value_230 = value_229 + 1.0
                                                local_t2p_l200_41909c15b8_156 = value_230
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_228()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            try:
                value_231 = state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.get()
                _roots.operands[0].append(value_231)
                return value_231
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

_linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f = False
def fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f(state, local_t2p_l204_5d2babe075_0) -> str:
    "Generated function: fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f"
    global _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = local_t2p_l204_5d2babe075_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell("name")
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                            _stmt_stack[-1].append(value_8)
                            local_t2p_l205_1523613f66_8 = value_8
                            _roots.scopes[-1].append(local_t2p_l205_1523613f66_8)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l204_5d2babe075_0.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("message")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l206_5d7f623191_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l206_5d7f623191_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l205_1523613f66_8
                            value_16 = value_15.tag
                            value_17 = value_16 == 4
                            if value_17:
                                value_19 = local_t2p_l205_1523613f66_8
                                if value_19.tag != 4:
                                    raise PortableFault(1, None)
                                value_20 = value_19._read(0)
                                value_18 = value_20
                            else:
                                value_18 = "object"
                            value_21 = value_18 + ": "
                            value_22 = local_t2p_l206_5d7f623191_13
                            value_23 = value_22.tag
                            value_24 = value_23 == 4
                            if value_24:
                                value_26 = local_t2p_l206_5d7f623191_13
                                if value_26.tag != 4:
                                    raise PortableFault(1, None)
                                value_27 = value_26._read(0)
                                value_25 = value_27
                            else:
                                value_25 = ""
                            value_28 = value_21 + value_25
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
                value_29 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = value_29.tag
                value_31 = value_30 == 4
                if value_31:
                    try:
                        value_32 = local_t2p_l204_5d2babe075_0.get()
                        if value_32.tag != 4:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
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
                value_34 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_35)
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
