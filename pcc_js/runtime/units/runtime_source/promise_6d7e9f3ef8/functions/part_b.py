# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd = False
def fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, local_t2p_l4405_75c0f6c74e_0):
    "Generated function: fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd"
    global _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd, unit_232313f05355, unit_3709fadcad49, unit_65cf4c55b078, unit_73e301235121, unit_8a73b480b428, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd = True
    with state._heap.frame(state, (local_t2p_l4405_75c0f6c74e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4405_75c0f6c74e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_4)
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l4405_75c0f6c74e_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                        value_9 = value_8 == 7
                        value_10 = value_9
                        if value_9:
                            value_11 = local_t2p_l4405_75c0f6c74e_0.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11.tag != 7:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._read_tag_bd2038ed2e069f(value_14, _roots.operands[-1])
                            value_16 = value_15 == 4
                            value_10 = value_16
                        if value_10:
                            _stmt_stack.append([])
                            try:
                                value_17 = _Cell("t2p: Promise capability needs the source function constructor protocol")
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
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
                        value_19 = local_t2p_l4405_75c0f6c74e_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_21)
                        value_23 = value_22 + " is not a constructor"
                        value_24 = "" + value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
                        _stmt_stack[-1].append(value_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_30 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_27, value_28, value_29)
                                local_t2p_l4406_26619f6434_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l4406_26619f6434_30)
                            value_33 = value_32
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_37 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_34, value_35, value_36)
                        local_t2p_l4407_579d757210_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l4407_579d757210_37)
                    value_40 = value_39
                local_t2p_l4408_d220908eca_40 = value_40
                _roots.scopes[-1].append(local_t2p_l4408_d220908eca_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = _Cell("")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(2.0)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4408_d220908eca_40
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1, argument2):
                        return unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e), (state, capture0,))
                value_49 = _roots.keep(value_46(value_45))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_42, value_43, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l4409_57a0b27358_51 = value_51
                _roots.scopes[-1].append(local_t2p_l4409_57a0b27358_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = None
                try:
                    value_55 = local_t2p_l4408_d220908eca_40
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                value_58 = local_t2p_l4405_75c0f6c74e_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    try:
                        value_61 = local_t2p_l4409_57a0b27358_51
                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                        value_63 = _Cell(value_62)
                        value_64 = _Vector([value_63], 1)
                        local_t2p_l4410_1923f92988_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l4410_1923f92988_64)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_60, value_68)
                _stmt_stack[-1].append(value_69)
                if value_53 is not None:
                    raise value_53
                value_54._cell(0).value = _storage._store_722c8d56560652(value_54._cell(0).value, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l4408_d220908eca_40
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                _stmt_stack[-1].append(value_72)
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_74)
                value_76 = not (value_75)
                value_77 = value_76
                if not value_76:
                    value_78 = local_t2p_l4408_d220908eca_40
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78.get()
                    _stmt_stack[-1].append(value_79)
                    value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                    _stmt_stack[-1].append(value_80)
                    value_81 = _storage._copy_722c8d56560652(value_80, False)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_82)
                    value_84 = not (value_83)
                    value_77 = value_84
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_85 = _Cell("Promise resolve or reject function is not callable")
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_85)
                        _stmt_stack[-1].append(value_86)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l4408_d220908eca_40
                _roots.operands[0].append(value_87)
                return value_87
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
    global _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19, unit_14232b3dff1b, unit_276a81d31fb4, unit_314b80af8b0c, unit_4f0fc2f83cfb, unit_51fda80c043a, unit_65cf4c55b078, unit_7b3fe7ddb961, unit_83e9fd0f714b, unit_894a00b7c76c, unit_8a73b480b428, unit_912eeadc70ed, unit_a3f5c78ce292, unit_b5e5486ca7f1, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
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
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l4572_7b752aff0a_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l4572_7b752aff0a_12)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = local_t2p_l4572_7b752aff0a_12
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.value = _storage._store_722c8d56560652(state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.value, value_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l4572_7b752aff0a_12
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_18)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell("constructor")
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l4572_7b752aff0a_12
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(False)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, value_22, value_25, value_26, value_27, value_28)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_30 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                            value_31 = value_30
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_31,))
                            local_t2p_l4573_e8eed5d047_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l4573_e8eed5d047_32)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l4573_e8eed5d047_32
                            value_35 = _storage._copy_722c8d56560652(value_34, False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("then")
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(2.0)
                            _stmt_stack[-1].append(value_38)
                            def value_39():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_39()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad), (state, ))
                            value_40 = _roots.keep(value_39())
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_36, value_37, value_38, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l4573_e8eed5d047_32
                            value_44 = _storage._copy_722c8d56560652(value_43, False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("catch")
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(1.0)
                            _stmt_stack[-1].append(value_47)
                            def value_48():
                                def invoke(argument0, argument1):
                                    return unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_48()
                                return _Function(unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2, invoke, clone, state._function_code(unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2), (state, ))
                            value_49 = _roots.keep(value_48())
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_45, value_46, value_47, value_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l4573_e8eed5d047_32
                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("finally")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(1.0)
                            _stmt_stack[-1].append(value_56)
                            def value_57():
                                def invoke(argument0, argument1):
                                    return unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_57()
                                return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995), (state, ))
                            value_58 = _roots.keep(value_57())
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_54, value_55, value_56, value_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l4572_7b752aff0a_12
                            value_62 = _storage._copy_722c8d56560652(value_61, False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("resolve")
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(1.0)
                            _stmt_stack[-1].append(value_65)
                            def value_66():
                                def invoke(argument0, argument1):
                                    return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_66()
                                return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070), (state, ))
                            value_67 = _roots.keep(value_66())
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_63, value_64, value_65, value_68)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l4572_7b752aff0a_12
                            value_71 = _storage._copy_722c8d56560652(value_70, False)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("reject")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(1.0)
                            _stmt_stack[-1].append(value_74)
                            def value_75():
                                def invoke(argument0, argument1):
                                    return unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_75()
                                return _Function(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1, invoke, clone, state._function_code(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1), (state, ))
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
                            value_79 = local_t2p_l4572_7b752aff0a_12
                            value_80 = _storage._copy_722c8d56560652(value_79, False)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell("all")
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(1.0)
                            _stmt_stack[-1].append(value_83)
                            def value_84():
                                def invoke(argument0, argument1):
                                    return unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_84()
                                return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3), (state, ))
                            value_85 = _roots.keep(value_84())
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_81, value_82, value_83, value_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l4572_7b752aff0a_12
                            value_89 = _storage._copy_722c8d56560652(value_88, False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("race")
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(1.0)
                            _stmt_stack[-1].append(value_92)
                            def value_93():
                                def invoke(argument0, argument1):
                                    return unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_93()
                                return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3), (state, ))
                            value_94 = _roots.keep(value_93())
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_90, value_91, value_92, value_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l4572_7b752aff0a_12
                            value_98 = _storage._copy_722c8d56560652(value_97, False)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell("allSettled")
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(1.0)
                            _stmt_stack[-1].append(value_101)
                            def value_102():
                                def invoke(argument0, argument1):
                                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_102()
                                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245), (state, ))
                            value_103 = _roots.keep(value_102())
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_99, value_100, value_101, value_104)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_106 = local_t2p_l4572_7b752aff0a_12
                            value_107 = _storage._copy_722c8d56560652(value_106, False)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("any")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(1.0)
                            _stmt_stack[-1].append(value_110)
                            def value_111():
                                def invoke(argument0, argument1):
                                    return unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_111()
                                return _Function(unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce, invoke, clone, state._function_code(unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce), (state, ))
                            value_112 = _roots.keep(value_111())
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_108, value_109, value_110, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_115 = local_t2p_l4572_7b752aff0a_12
                            value_116 = _storage._copy_722c8d56560652(value_115, False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("withResolvers")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(0.0)
                            _stmt_stack[-1].append(value_119)
                            def value_120():
                                def invoke(argument0, argument1):
                                    return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_120()
                                return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786), (state, ))
                            value_121 = _roots.keep(value_120())
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_117, value_118, value_119, value_122)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_124 = local_t2p_l4572_7b752aff0a_12
                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell("try")
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(1.0)
                            _stmt_stack[-1].append(value_128)
                            def value_129():
                                def invoke(argument0, argument1):
                                    return unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_129()
                                return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c), (state, ))
                            value_130 = _roots.keep(value_129())
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_126, value_127, value_128, value_131)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_133 = local_t2p_l4572_7b752aff0a_12
                            value_134 = _storage._read_tag_722c8d56560652(value_133, _roots.operands[-1])
                            value_135 = value_134 == 7
                            if value_135:
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l4572_7b752aff0a_12
                                    if value_136.tag != 7:
                                        raise PortableFault(1, None)
                                    value_137 = value_136._read(0)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = local_t2p_l4573_e8eed5d047_32
                                    value_141 = _storage._copy_722c8d56560652(value_140, False)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(False)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(False)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(False)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_138, value_139, value_142, value_143, value_144, value_145)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l4572_7b752aff0a_12
                                    if value_147.tag != 7:
                                        raise PortableFault(1, None)
                                    value_148 = value_147._read(0)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("Promise")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_149, value_150)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_152 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell("Promise.prototype")
                            _stmt_stack[-1].append(value_154)
                            value_155 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_153, value_154)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_156 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71.get()
                                    value_157 = _Cell(value_156)
                                    value_158 = _Vector([value_157], 1)
                                    local_t2p_l4574_1c62f61de2_158 = _roots.bind(_Cell(value_158))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_160 = _roots.keep(local_t2p_l4574_1c62f61de2_158)
                                value_161 = value_160
                            local_t2p_l4575_36995dc953_161 = _roots.bind(_Cell(value_161))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_163 = local_t2p_l4572_7b752aff0a_12
                            value_164 = _storage._read_tag_722c8d56560652(value_163, _roots.operands[-1])
                            value_165 = value_164 == 7
                            if value_165:
                                _stmt_stack.append([])
                                try:
                                    value_166 = local_t2p_l4575_36995dc953_161.get()
                                    _stmt_stack[-1].append(value_166)
                                    if value_166 is None:
                                        raise PortableFault(1, None)
                                    value_167 = value_166.get()
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = local_t2p_l4572_7b752aff0a_12
                                    if value_168.tag != 7:
                                        raise PortableFault(1, None)
                                    value_169 = value_168._read(0)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = value_167.capacity
                                    try:
                                        value_167.cells.append(_Cell(value_169))
                                        value_171 = len(value_167.cells)
                                        value_167.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                                        if value_167.capacity != value_170:
                                            value_167.owner = object()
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
                                local_t2p_l4576_b7de41d094_171 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_173 = local_t2p_l4576_b7de41d094_171
                                        value_174 = local_t2p_l4575_36995dc953_161.get()
                                        if value_174 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_174.get()
                                        value_176 = len(value_175.cells)
                                        value_177 = int(value_176) & ((1 << 64) - 1)
                                        value_178 = float(value_177)
                                        value_179 = value_173 < value_178
                                        value_180 = value_179
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_180:
                                        break
                                    try:
                                        def value_181():
                                            nonlocal local_t2p_l4576_b7de41d094_171
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l4577_d04a71739e_181 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_183 = local_t2p_l4577_d04a71739e_181
                                                            value_184 = local_t2p_l4575_36995dc953_161.get()
                                                            if value_184 is None:
                                                                raise PortableFault(1, None)
                                                            value_185 = value_184.get()
                                                            value_186 = local_t2p_l4576_b7de41d094_171
                                                            value_187 = value_186
                                                            if math.isnan(value_187):
                                                                value_187 = 0
                                                            elif math.isinf(value_187):
                                                                value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                                            else:
                                                                value_187 = int(value_187)
                                                            value_188 = int(value_187) & ((1 << 64) - 1)
                                                            if value_188 < 0 or value_188 >= len(value_185.cells):
                                                                raise PortableFault(1, None)
                                                            value_189 = value_185.cells[value_188].get()
                                                            if value_189 is None:
                                                                raise PortableFault(1, None)
                                                            value_190 = value_189.get()
                                                            value_191 = (value_190._fields[3].get() if value_190._addressed & (1 << 3) else value_190._fields[3])
                                                            if value_191 is None:
                                                                raise PortableFault(1, None)
                                                            value_192 = value_191.get()
                                                            value_193 = len(value_192.cells)
                                                            value_194 = int(value_193) & ((1 << 64) - 1)
                                                            value_195 = float(value_194)
                                                            value_196 = value_183 < value_195
                                                            value_197 = value_196
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_197:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_198 = local_t2p_l4575_36995dc953_161.get()
                                                                    if value_198 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_199 = value_198.get()
                                                                    value_200 = local_t2p_l4576_b7de41d094_171
                                                                    value_201 = value_200
                                                                    if math.isnan(value_201):
                                                                        value_201 = 0
                                                                    elif math.isinf(value_201):
                                                                        value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                                                    else:
                                                                        value_201 = int(value_201)
                                                                    value_202 = int(value_201) & ((1 << 64) - 1)
                                                                    if value_202 < 0 or value_202 >= len(value_199.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_203 = value_199.cells[value_202].get()
                                                                    if value_203 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_204 = value_203.get()
                                                                    value_205 = (value_204._fields[3].get() if value_204._addressed & (1 << 3) else value_204._fields[3])
                                                                    if value_205 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_206 = value_205.get()
                                                                    value_207 = local_t2p_l4577_d04a71739e_181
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
                                                                    local_t2p_l4578_cfcb481626_210 = value_210
                                                                    _roots.scopes[-1].append(local_t2p_l4578_cfcb481626_210)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_212 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.get()
                                                                    _stmt_stack[-1].append(value_212)
                                                                    if value_212 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_213 = value_212.get()
                                                                    _stmt_stack[-1].append(value_213)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_214 = local_t2p_l4575_36995dc953_161.get()
                                                                            if value_214 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_215 = value_214.get()
                                                                            value_216 = local_t2p_l4576_b7de41d094_171
                                                                            value_217 = value_216
                                                                            if math.isnan(value_217):
                                                                                value_217 = 0
                                                                            elif math.isinf(value_217):
                                                                                value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                                                                            else:
                                                                                value_217 = int(value_217)
                                                                            value_218 = int(value_217) & ((1 << 64) - 1)
                                                                            if value_218 < 0 or value_218 >= len(value_215.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_219 = value_215.cells[value_218].get()
                                                                            value_220 = local_t2p_l4578_cfcb481626_210
                                                                            if value_220 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_221 = value_220.get()
                                                                            value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                                                                            value_223 = _storage._copy_722c8d56560652(value_222, False)
                                                                            value_224 = local_t2p_l4578_cfcb481626_210
                                                                            if value_224 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_225 = value_224.get()
                                                                            value_226 = (value_225._fields[1].get() if value_225._addressed & (1 << 1) else value_225._fields[1])
                                                                            value_227 = _storage._copy_722c8d56560652(value_226, False)
                                                                            value_228 = local_t2p_l4578_cfcb481626_210
                                                                            if value_228 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_229 = value_228.get()
                                                                            value_230 = (value_229._fields[2].get() if value_229._addressed & (1 << 2) else value_229._fields[2])
                                                                            value_231 = _storage._copy_722c8d56560652(value_230, False)
                                                                            value_232 = local_t2p_l4578_cfcb481626_210
                                                                            if value_232 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_233 = value_232.get()
                                                                            value_234 = (value_233._fields[3].get() if value_233._addressed & (1 << 3) else value_233._fields[3])
                                                                            value_235 = _storage._copy_722c8d56560652(value_234, False)
                                                                            value_236 = local_t2p_l4578_cfcb481626_210
                                                                            if value_236 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_237 = value_236.get()
                                                                            value_238 = (value_237._fields[4].get() if value_237._addressed & (1 << 4) else value_237._fields[4])
                                                                            value_239 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(value_219, value_223, value_227, value_231, value_235, value_238)
                                                                            local_t2p_l4579_3b74ec5157_239 = _roots.bind(_Cell(value_239))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_241 = _roots.keep(local_t2p_l4579_3b74ec5157_239)
                                                                        value_242 = value_241
                                                                    value_243 = value_213.capacity
                                                                    try:
                                                                        value_213.cells.append(_Cell(value_242))
                                                                        value_244 = len(value_213.cells)
                                                                        value_213.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
                                                                        if value_213.capacity != value_243:
                                                                            value_213.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_245 = local_t2p_l4577_d04a71739e_181
                                                                value_246 = value_245 + 1.0
                                                                local_t2p_l4577_d04a71739e_181 = value_246
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_181()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_247():
                                            nonlocal local_t2p_l4576_b7de41d094_171
                                            try:
                                                value_248 = local_t2p_l4576_b7de41d094_171
                                                value_249 = value_248 + 1.0
                                                local_t2p_l4576_b7de41d094_171 = value_249
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_247()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            try:
                value_250 = state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.get()
                value_251 = _storage._copy_722c8d56560652(value_250, False)
                _roots.operands[0].append(value_251)
                return value_251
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
def fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f(state, local_t2p_l4580_6ed740489d_0) -> str:
    "Generated function: fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f"
    global _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f = True
    with state._heap.frame(state, (local_t2p_l4580_6ed740489d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4580_6ed740489d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = local_t2p_l4580_6ed740489d_0.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _storage._copy_722c8d56560652(value_5, False)
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("name")
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l4581_0c68212ae6_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l4581_0c68212ae6_9)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l4580_6ed740489d_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _storage._copy_722c8d56560652(value_11, False)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("message")
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, value_14)
                            _stmt_stack[-1].append(value_15)
                            local_t2p_l4582_84a9024757_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l4582_84a9024757_15)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l4581_0c68212ae6_9
                            value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                            value_19 = value_18 == 4
                            if value_19:
                                value_21 = local_t2p_l4581_0c68212ae6_9
                                if value_21.tag != 4:
                                    raise PortableFault(1, None)
                                value_22 = value_21._read(0)
                                value_20 = value_22
                            else:
                                value_20 = "object"
                            value_23 = value_20 + ": "
                            value_24 = local_t2p_l4582_84a9024757_15
                            value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                            value_26 = value_25 == 4
                            if value_26:
                                value_28 = local_t2p_l4582_84a9024757_15
                                if value_28.tag != 4:
                                    raise PortableFault(1, None)
                                value_29 = value_28._read(0)
                                value_27 = value_29
                            else:
                                value_27 = ""
                            value_30 = value_23 + value_27
                            return value_30
                        except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l4580_6ed740489d_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 == 4
                if value_33:
                    try:
                        value_34 = local_t2p_l4580_6ed740489d_0.get()
                        if value_34.tag != 4:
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
                value_36 = local_t2p_l4580_6ed740489d_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_38)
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
