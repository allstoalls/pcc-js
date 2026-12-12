# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5 = False
def fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5(state, local_t2p_l3169_a3689205f2_0, local_t2p_l3170_ad4b4d301a_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5"
    global _linked_fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5, unit_1939b7e81368, unit_276a81d31fb4, unit_3709fadcad49, unit_4f0fc2f83cfb, unit_912eeadc70ed, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_promiseThen_9521____a384b6acb5 = True
    with state._heap.frame(state, (local_t2p_l3169_a3689205f2_0, local_t2p_l3170_ad4b4d301a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3169_a3689205f2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_1939b7e81368.fn_t2p_rt_promise_ts_stateOf_1981____973465c491(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3171_a9d1554442_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3171_a9d1554442_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l3169_a3689205f2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_speciesConstructor_895_ac99cb7c7a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_newCapability_4551____139a7c68a9(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3172_7fe50d621f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3172_7fe50d621f_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l3170_ad4b4d301a_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3173_821a3e4d8e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3173_821a3e4d8e_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l3170_ad4b4d301a_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l3174_247a6b1ad1_23 = value_23
                _roots.scopes[-1].append(local_t2p_l3174_247a6b1ad1_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l3171_a9d1554442_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3172_7fe50d621f_13
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3173_821a3e4d8e_18
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke():
                        return unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a(state, capture0, capture1, capture2)
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture2.get()
                        value_38 = _storage._copy_37f69ecb266d05(value_37, True)
                        value_39 = _Cell(value_38)
                        return value_32(value_34, value_36, value_39)
                    return _Function(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a, invoke, clone, state._function_code(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_t2p_static_fn_9761____1ef355947a), (state, capture0, capture1, capture2,))
                value_40 = _roots.keep(value_32(value_26, value_28, value_31))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l3175_ddd25f9eec_42 = value_42
                _roots.scopes[-1].append(local_t2p_l3175_ddd25f9eec_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l3171_a9d1554442_6
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3172_7fe50d621f_13
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l3174_247a6b1ad1_23
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2):
                    def invoke():
                        return unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2(state, capture0, capture1, capture2)
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _storage._copy_37f69ecb266d05(value_56, True)
                        value_58 = _Cell(value_57)
                        return value_51(value_53, value_55, value_58)
                    return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_9854____e1b27c51d2), (state, capture0, capture1, capture2,))
                value_59 = _roots.keep(value_51(value_45, value_47, value_50))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d(state, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l3176_6234fea182_61 = value_61
                _roots.scopes[-1].append(local_t2p_l3176_6234fea182_61)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = None
                try:
                    value_65 = local_t2p_l3171_a9d1554442_6
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                if value_63 is not None:
                    raise value_63
                value_64._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l3171_a9d1554442_6
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                value_71 = value_70 >= 0.0
                if value_71:
                    try:
                        value_72 = None
                        try:
                            value_74 = state.global_t2p_rt_promise_ts_rejectedPromises_1409__06144d141a.get()
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_73 = value_75
                        except PortableFault as value_76:
                            value_72 = value_76
                            value_73 = None
                        value_77 = local_t2p_l3171_a9d1554442_6
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[5].get() if value_78._addressed & (1 << 5) else value_78._fields[5])
                        value_80 = value_79
                        if math.isnan(value_80):
                            value_80 = 0
                        elif math.isinf(value_80):
                            value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                        else:
                            value_80 = int(value_80)
                        value_81 = int(value_80) & ((1 << 64) - 1)
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        if value_72 is not None:
                            raise value_72
                        if value_81 < 0 or value_81 >= len(value_73.cells):
                            raise PortableFault(1, None)
                        value_73.cells[value_81].value = _storage._store_37f69ecb266d05(value_73.cells[value_81].value, value_82)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_83 = None
                        try:
                            value_85 = local_t2p_l3171_a9d1554442_6
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_84 = value_86
                        except PortableFault as value_87:
                            value_83 = value_87
                            value_84 = None
                        value_88 = -(1.0)
                        if value_83 is not None:
                            raise value_83
                        value_84._cell(5).value = value_88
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
                value_89 = local_t2p_l3171_a9d1554442_6
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                value_92 = value_91 == 0.0
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l3171_a9d1554442_6
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = (value_94._fields[2].get() if value_94._addressed & (1 << 2) else value_94._fields[2])
                        _stmt_stack[-1].append(value_95)
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l3175_ddd25f9eec_42
                        value_98 = value_96.capacity
                        try:
                            value_96.cells.append(_Cell(value_97))
                            value_99 = len(value_96.cells)
                            value_96.capacity = value_98 if value_99 <= value_98 else max(value_99, max(1, value_98 * 2))
                            if value_96.capacity != value_98:
                                value_96.owner = object()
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
                        value_100 = local_t2p_l3171_a9d1554442_6
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = (value_101._fields[3].get() if value_101._addressed & (1 << 3) else value_101._fields[3])
                        _stmt_stack[-1].append(value_102)
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l3176_6234fea182_61
                        value_105 = value_103.capacity
                        try:
                            value_103.cells.append(_Cell(value_104))
                            value_106 = len(value_103.cells)
                            value_103.capacity = value_105 if value_106 <= value_105 else max(value_106, max(1, value_105 * 2))
                            if value_103.capacity != value_105:
                                value_103.owner = object()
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
                        value_107 = local_t2p_l3171_a9d1554442_6
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                        value_110 = value_109 == 1.0
                        if value_110:
                            value_112 = local_t2p_l3175_ddd25f9eec_42
                            value_111 = value_112
                        else:
                            value_113 = local_t2p_l3176_6234fea182_61
                            value_111 = value_113
                        value_114 = _Cell(value_111)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c(state, value_114)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_116 = local_t2p_l3172_7fe50d621f_13
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                _roots.operands[0].append(value_119)
                return value_119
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

_linked_fn_t2p_rt_promise_ts_t2p_top_22898____38f31f3a8f = False
def fn_t2p_rt_promise_ts_t2p_top_22898____38f31f3a8f(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_22898____38f31f3a8f"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_22898____38f31f3a8f, unit_232313f05355, unit_3709fadcad49
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_22898____38f31f3a8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        _linked_fn_t2p_rt_promise_ts_t2p_top_22898____38f31f3a8f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_3709fadcad49.fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29(state)
                    def clone():
                        return value_1()
                    return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_checkUnhandled_22496___b3dfa0bf29), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallJobFinalizer_289_f24c2b0cb6(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e, unit_276a81d31fb4
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_bf5d76cc7e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_hostPromiseProperties__b2be108225(state)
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
