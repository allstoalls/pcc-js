# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9 = False
def fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9(state, local_t2p_l3128_288a314170_0):
    "Generated function: fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9"
    global _linked_fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9, unit_1939b7e81368, unit_65cf4c55b078, unit_73e301235121, unit_ac2a4879f67a, unit_b8709d0b44bc, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9 = True
    with state._heap.frame(state, (local_t2p_l3128_288a314170_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3128_288a314170_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_4)
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3128_288a314170_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                        value_9 = value_8 == 6
                        value_10 = value_9
                        if value_9:
                            value_11 = local_t2p_l3128_288a314170_0.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11.tag != 6:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                            _stmt_stack[-1].append(value_14)
                            value_16 = _storage._read_tag_798546d244897c(value_14, _stmt_stack[-1])
                            value_17 = value_16 == 4
                            value_10 = value_17
                        if value_10:
                            _stmt_stack.append([])
                            try:
                                value_18 = _Cell("t2p: Promise capability needs the source function constructor protocol")
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                                _stmt_stack[-1].append(value_19)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l3128_288a314170_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_executorDiagnostic_605_517d23b7fe(state, value_22)
                        value_24 = "" + value_23
                        value_25 = value_24 + " is not a constructor"
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_26)
                        _stmt_stack[-1].append(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_31 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(value_28, value_29, value_30)
                                local_t2p_l3129_0def057774_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l3129_0def057774_31)
                            value_34 = value_33
                        _roots.operands[0].append(value_34)
                        return value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_38 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_957__e22de67d80(value_35, value_36, value_37)
                        local_t2p_l3130_8f4c83a7d4_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l3130_8f4c83a7d4_38)
                    value_41 = value_40
                local_t2p_l3131_e1b3bfe0e1_41 = value_41
                _roots.scopes[-1].append(local_t2p_l3131_e1b3bfe0e1_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = _Cell("")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(2.0)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l3131_e1b3bfe0e1_41
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0):
                    def invoke(argument1, argument2):
                        return unit_1939b7e81368.fn_t2p_rt_promise_ts_t2p_static_fn_5191____add776b2dd(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        return value_47(value_49)
                    return _Function(unit_1939b7e81368.fn_t2p_rt_promise_ts_t2p_static_fn_5191____add776b2dd, invoke, clone, state._function_code(unit_1939b7e81368.fn_t2p_rt_promise_ts_t2p_static_fn_5191____add776b2dd), (state, capture0,))
                value_50 = _roots.keep(value_47(value_46))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_43, value_44, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l3132_f69f176201_52 = value_52
                _roots.scopes[-1].append(local_t2p_l3132_f69f176201_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = None
                try:
                    value_56 = local_t2p_l3131_e1b3bfe0e1_41
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_55 = value_57
                except PortableFault as value_58:
                    value_54 = value_58
                    value_55 = None
                value_59 = local_t2p_l3128_288a314170_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    try:
                        value_62 = local_t2p_l3132_f69f176201_52
                        value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                        value_64 = _Cell(value_63)
                        value_65 = _Vector([value_64], 1)
                        local_t2p_l3133_a75fd1c092_65 = _roots.bind(_Cell(value_65))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l3133_a75fd1c092_65)
                    value_68 = value_67
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_61, value_69)
                _stmt_stack[-1].append(value_70)
                if value_54 is not None:
                    raise value_54
                value_55._cell(0).value = _storage._store_37f69ecb266d05(value_55._cell(0).value, value_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l3131_e1b3bfe0e1_41
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                _stmt_stack[-1].append(value_73)
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_75)
                value_77 = not (value_76)
                value_78 = value_77
                if not value_77:
                    value_79 = local_t2p_l3131_e1b3bfe0e1_41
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
                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_83)
                    value_85 = not (value_84)
                    value_78 = value_85
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_86 = _Cell("Promise resolve or reject function is not callable")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_86)
                        _stmt_stack[-1].append(value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l3131_e1b3bfe0e1_41
                _roots.operands[0].append(value_88)
                return value_88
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

_linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40 = False
def fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40(state, local_t2p_l3199_0194c6e4d2_0) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40, unit_1939b7e81368, unit_4f0fc2f83cfb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40 = True
    with state._heap.frame(state, (local_t2p_l3199_0194c6e4d2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3199_0194c6e4d2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1939b7e81368.fn_t2p_rt_promise_ts_stateOf_1981____973465c491(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3200_6ee2bbf2f7_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3200_6ee2bbf2f7_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = None
                try:
                    value_9 = local_t2p_l3200_6ee2bbf2f7_5
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                if value_7 is not None:
                    raise value_7
                value_8._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3200_6ee2bbf2f7_5
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = value_14 >= 0.0
                if value_15:
                    try:
                        value_16 = None
                        try:
                            value_18 = state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_17 = value_19
                        except PortableFault as value_20:
                            value_16 = value_20
                            value_17 = None
                        value_21 = local_t2p_l3200_6ee2bbf2f7_5
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                        value_24 = value_23
                        if math.isnan(value_24):
                            value_24 = 0
                        elif math.isinf(value_24):
                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                        else:
                            value_24 = int(value_24)
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        if value_16 is not None:
                            raise value_16
                        if value_25 < 0 or value_25 >= len(value_17.cells):
                            raise PortableFault(1, None)
                        value_17.cells[value_25].value = _storage._store_37f69ecb266d05(value_17.cells[value_25].value, value_26)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_27 = None
                        try:
                            value_29 = local_t2p_l3200_6ee2bbf2f7_5
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_28 = value_30
                        except PortableFault as value_31:
                            value_27 = value_31
                            value_28 = None
                        value_32 = -(1.0)
                        if value_27 is not None:
                            raise value_27
                        value_28._cell(5).value = value_32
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc = False
def fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc(state, local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1):
    "Generated function: fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc"
    global _linked_fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc, unit_894a00b7c76c, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_aggregateCall_15179____1b516b1edc = True
    with state._heap.frame(state, (local_t2p_l3226_5037ae6c20_0, local_t2p_l3227_038c017f9f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3227_038c017f9f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_4, value_6)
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

_linked_fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61 = False
def fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61(state, local_t2p_l3272_6e70aa32de_0, local_t2p_l3273_93467d3db2_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61"
    global _linked_fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_promiseAll_20230____fb8f145c61 = True
    with state._heap.frame(state, (local_t2p_l3272_6e70aa32de_0, local_t2p_l3273_93467d3db2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3272_6e70aa32de_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3273_93467d3db2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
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

_linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251 = False
def fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251, unit_14232b3dff1b, unit_232313f05355, unit_4f0fc2f83cfb, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2 = [_Cell(item) for item in ("then", "encoding", "flag", "mode", "flush", "signal", "buffer",)]
                        value_3 = _Vector(value_2, 7)
                        local_t2p_l3296_79c1228758_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l3296_79c1228758_3)
                    value_6 = value_5
                local_t2p_l3297_4ae10a3053_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3298_24bdbc7fc2_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l3298_24bdbc7fc2_7
                            value_10 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l3299_adbb96c145_18 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_20 = local_t2p_l3299_adbb96c145_18
                                            value_21 = local_t2p_l3297_4ae10a3053_6.get()
                                            if value_21 is None:
                                                raise PortableFault(1, None)
                                            value_22 = value_21.get()
                                            value_23 = len(value_22.cells)
                                            value_24 = int(value_23) & ((1 << 64) - 1)
                                            value_25 = float(value_24)
                                            value_26 = value_20 < value_25
                                            value_27 = value_26
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_27:
                                            break
                                        try:
                                            def value_28():
                                                nonlocal local_t2p_l3298_24bdbc7fc2_7, local_t2p_l3299_adbb96c145_18
                                                with _roots.heap.statement_context:
                                                    value_29 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                                    _stmt_stack[-1].append(value_29)
                                                    if value_29 is None:
                                                        raise PortableFault(1, None)
                                                    value_30 = value_29.get()
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                                                    _stmt_stack[-1].append(value_31)
                                                    if value_31 is None:
                                                        raise PortableFault(1, None)
                                                    value_32 = value_31.get()
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = local_t2p_l3298_24bdbc7fc2_7
                                                    value_34 = value_33
                                                    if math.isnan(value_34):
                                                        value_34 = 0
                                                    elif math.isinf(value_34):
                                                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                                    else:
                                                        value_34 = int(value_34)
                                                    value_35 = int(value_34) & ((1 << 64) - 1)
                                                    if value_35 < 0 or value_35 >= len(value_32.cells):
                                                        raise PortableFault(1, None)
                                                    value_36 = value_32.cells[value_35].get()
                                                    _stmt_stack[-1].append(value_36)
                                                    if value_36 is None:
                                                        raise PortableFault(1, None)
                                                    value_37 = value_36.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l3297_4ae10a3053_6.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    if value_41 is None:
                                                        raise PortableFault(1, None)
                                                    value_42 = value_41.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = local_t2p_l3299_adbb96c145_18
                                                    value_44 = value_43
                                                    if math.isnan(value_44):
                                                        value_44 = 0
                                                    elif math.isinf(value_44):
                                                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                                    else:
                                                        value_44 = int(value_44)
                                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                                    if value_45 < 0 or value_45 >= len(value_42.cells):
                                                        raise PortableFault(1, None)
                                                    value_46 = value_42.cells[value_45].get()
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_40, value_47)
                                                    if value_48:
                                                        with _roots.heap.statement_context:
                                                            value_49 = _Cell("t2p: native filesystem option/thenable prototype hooks are not admitted")
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                                                            _stmt_stack[-1].append(value_50)
                                                    else:
                                                        pass
                                            value_28()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_51():
                                                nonlocal local_t2p_l3298_24bdbc7fc2_7, local_t2p_l3299_adbb96c145_18
                                                try:
                                                    value_52 = local_t2p_l3299_adbb96c145_18
                                                    value_53 = value_52 + 1.0
                                                    local_t2p_l3299_adbb96c145_18 = value_53
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_51()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_54 = local_t2p_l3298_24bdbc7fc2_7
                                value_55 = value_54 + 1.0
                                local_t2p_l3298_24bdbc7fc2_7 = value_55
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3300_7db9375bac_55 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_57 = local_t2p_l3300_7db9375bac_55
                            value_58 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bc74e60156.get()
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58.get()
                            value_60 = len(value_59.cells)
                            value_61 = int(value_60) & ((1 << 64) - 1)
                            value_62 = float(value_61)
                            value_63 = value_57 < value_62
                            value_64 = value_63
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_64:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_65 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bc74e60156.get()
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    value_67 = local_t2p_l3300_7db9375bac_55
                                    value_68 = value_67
                                    if math.isnan(value_68):
                                        value_68 = 0
                                    elif math.isinf(value_68):
                                        value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                    else:
                                        value_68 = int(value_68)
                                    value_69 = int(value_68) & ((1 << 64) - 1)
                                    if value_69 < 0 or value_69 >= len(value_66.cells):
                                        raise PortableFault(1, None)
                                    value_70 = value_66.cells[value_69].get()
                                    local_t2p_l3301_3ebd075ef5_70 = _roots.bind(_Cell(value_70))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l3302_0fb35d07b8_71 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l3303_ce5fb1c96b_72 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_74 = local_t2p_l3303_ce5fb1c96b_72
                                                value_75 = local_t2p_l3301_3ebd075ef5_70.get()
                                                if value_75 is None:
                                                    raise PortableFault(1, None)
                                                value_76 = value_75.get()
                                                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                if value_77 is None:
                                                    raise PortableFault(1, None)
                                                value_78 = value_77.get()
                                                value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
                                                if value_79 is None:
                                                    raise PortableFault(1, None)
                                                value_80 = value_79.get()
                                                value_81 = len(value_80.cells)
                                                value_82 = int(value_81) & ((1 << 64) - 1)
                                                value_83 = float(value_82)
                                                value_84 = value_74 < value_83
                                                value_85 = value_84
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_85:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l3300_7db9375bac_55, local_t2p_l3302_0fb35d07b8_71, local_t2p_l3303_ce5fb1c96b_72
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_87 = local_t2p_l3301_3ebd075ef5_70.get()
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                                            if value_89 is None:
                                                                raise PortableFault(1, None)
                                                            value_90 = value_89.get()
                                                            value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                                            if value_91 is None:
                                                                raise PortableFault(1, None)
                                                            value_92 = value_91.get()
                                                            value_93 = local_t2p_l3303_ce5fb1c96b_72
                                                            value_94 = value_93
                                                            if math.isnan(value_94):
                                                                value_94 = 0
                                                            elif math.isinf(value_94):
                                                                value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                            else:
                                                                value_94 = int(value_94)
                                                            value_95 = int(value_94) & ((1 << 64) - 1)
                                                            if value_95 < 0 or value_95 >= len(value_92.cells):
                                                                raise PortableFault(1, None)
                                                            value_96 = value_92.cells[value_95].get()
                                                            local_t2p_l3304_8f1b7861fd_96 = value_96
                                                            _roots.scopes[-1].append(local_t2p_l3304_8f1b7861fd_96)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_98 = local_t2p_l3304_8f1b7861fd_96
                                                            if value_98 is None:
                                                                raise PortableFault(1, None)
                                                            value_99 = value_98.get()
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = local_t2p_l3301_3ebd075ef5_70.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            if value_103 is None:
                                                                raise PortableFault(1, None)
                                                            value_104 = value_103.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = _Cell(value_106)
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_102, value_107)
                                                            if value_108:
                                                                with _roots.heap.statement_context:
                                                                    value_109 = local_t2p_l3304_8f1b7861fd_96
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = (value_110._fields[4].get() if value_110._addressed & (1 << 4) else value_110._fields[4])
                                                                    value_112 = local_t2p_l3301_3ebd075ef5_70.get()
                                                                    _stmt_stack[-1].append(value_112)
                                                                    if value_112 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_113 = value_112.get()
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = (value_113._fields[5].get() if value_113._addressed & (1 << 5) else value_113._fields[5])
                                                                    value_115 = value_111 != value_114
                                                                    value_116 = value_115
                                                                    if not value_115:
                                                                        value_117 = local_t2p_l3304_8f1b7861fd_96
                                                                        if value_117 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_118 = value_117.get()
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = local_t2p_l3301_3ebd075ef5_70.get()
                                                                        _stmt_stack[-1].append(value_122)
                                                                        if value_122 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_123 = value_122.get()
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = (value_123._fields[2].get() if value_123._addressed & (1 << 2) else value_123._fields[2])
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                                                        _stmt_stack[-1].append(value_125)
                                                                        value_126 = _Cell(value_125)
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_121, value_126)
                                                                        value_128 = not (value_127)
                                                                        value_116 = value_128
                                                                    value_129 = value_116
                                                                    if not value_116:
                                                                        value_130 = local_t2p_l3304_8f1b7861fd_96
                                                                        if value_130 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_131 = value_130.get()
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = local_t2p_l3301_3ebd075ef5_70.get()
                                                                        _stmt_stack[-1].append(value_135)
                                                                        if value_135 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_136 = value_135.get()
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_134, value_139)
                                                                        value_141 = not (value_140)
                                                                        value_129 = value_141
                                                                    value_142 = value_129
                                                                    if not value_129:
                                                                        value_143 = local_t2p_l3304_8f1b7861fd_96
                                                                        if value_143 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_144 = value_143.get()
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = _storage._copy_37f69ecb266d05(value_145, False)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = _Cell(value_146)
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = local_t2p_l3301_3ebd075ef5_70.get()
                                                                        _stmt_stack[-1].append(value_148)
                                                                        if value_148 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_149 = value_148.get()
                                                                        _stmt_stack[-1].append(value_149)
                                                                        value_150 = (value_149._fields[4].get() if value_149._addressed & (1 << 4) else value_149._fields[4])
                                                                        _stmt_stack[-1].append(value_150)
                                                                        value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                                                        _stmt_stack[-1].append(value_151)
                                                                        value_152 = _Cell(value_151)
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_147, value_152)
                                                                        value_154 = not (value_153)
                                                                        value_142 = value_154
                                                                    if value_142:
                                                                        with _roots.heap.statement_context:
                                                                            value_155 = _Cell("t2p: native filesystem Promise prototype hooks are not admitted")
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_155)
                                                                            _stmt_stack[-1].append(value_156)
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l3302_0fb35d07b8_71 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                value_86()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_157():
                                                    nonlocal local_t2p_l3300_7db9375bac_55, local_t2p_l3302_0fb35d07b8_71, local_t2p_l3303_ce5fb1c96b_72
                                                    try:
                                                        value_158 = local_t2p_l3303_ce5fb1c96b_72
                                                        value_159 = value_158 + 1.0
                                                        local_t2p_l3303_ce5fb1c96b_72 = value_159
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_157()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_160 = local_t2p_l3302_0fb35d07b8_71
                                    value_161 = not (value_160)
                                    if value_161:
                                        def value_162():
                                            nonlocal local_t2p_l3300_7db9375bac_55, local_t2p_l3302_0fb35d07b8_71
                                            _stmt_stack.append([])
                                            try:
                                                value_163 = _Cell("t2p: native filesystem Promise prototype hooks are not admitted")
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_163)
                                                _stmt_stack[-1].append(value_164)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_162()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_165 = local_t2p_l3300_7db9375bac_55
                                value_166 = value_165 + 1.0
                                local_t2p_l3300_7db9375bac_55 = value_166
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de = False
def fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de(state, local_t2p_l3305_ec3a25ea52_0, local_t2p_l3306_19165e2f02_1):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de, unit_85e7203d7b78
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de = True
    with state._heap.frame(state, (local_t2p_l3305_ec3a25ea52_0, local_t2p_l3306_19165e2f02_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3305_ec3a25ea52_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l3306_19165e2f02_1.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l3307_40083859ad_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l3307_40083859ad_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_85e7203d7b78.fn_t2p_rt_promise_ts_promiseFinally_12865___e7cbe533b2(state, value_5, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_promise_ts_hostPromiseProperties__b2be108225(state):
    "Generated function: fn_t2p_rt_promise_ts_hostPromiseProperties__b2be108225"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45807_3edc0e8076_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45807_3edc0e8076_1)
                    value_4 = value_3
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c, unit_314b80af8b0c
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_fdf432c13c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseConstructor_111_ec508fc733(state)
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
