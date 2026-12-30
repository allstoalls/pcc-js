# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad = False
def fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad"
    global _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad, unit_10a897eda7c4, unit_276a81d31fb4, unit_3709fadcad49, unit_4f0fc2f83cfb, unit_894a00b7c76c, unit_b8709d0b44bc, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l72_8a8b358134_5 = value_5
                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l73_0c46b7f83c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l74_dfd2936577_16 = value_16
                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l75_8904cfc5f1_21 = value_21
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l72_8a8b358134_5
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l73_0c46b7f83c_11
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l74_dfd2936577_16
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1, capture2):
                    def invoke():
                        return unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1(state, capture0, capture1, capture2)
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        return value_29(value_31, value_33, value_36)
                    return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1), (state, capture0, capture1, capture2,))
                value_37 = _roots.keep(value_29(value_24, value_26, value_28))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l76_7abea40ec6_39 = value_39
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l72_8a8b358134_5
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l73_0c46b7f83c_11
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l75_8904cfc5f1_21
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2):
                    def invoke():
                        return unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e(state, capture0, capture1, capture2)
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                        value_54 = _Cell(value_53)
                        return value_47(value_49, value_51, value_54)
                    return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e), (state, capture0, capture1, capture2,))
                value_55 = _roots.keep(value_47(value_42, value_44, value_46))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l77_93acd82ba8_57 = value_57
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_57)
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = None
                try:
                    value_61 = local_t2p_l72_8a8b358134_5
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                if value_59 is not None:
                    raise value_59
                value_60._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l72_8a8b358134_5
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = (value_65._fields[5].get() if value_65._addressed & (1 << 5) else value_65._fields[5])
                value_67 = value_66 >= 0.0
                if value_67:
                    try:
                        value_68 = None
                        try:
                            value_70 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            value_69 = value_71
                        except PortableFault as value_72:
                            value_68 = value_72
                            value_69 = None
                        value_73 = local_t2p_l72_8a8b358134_5
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        value_75 = (value_74._fields[5].get() if value_74._addressed & (1 << 5) else value_74._fields[5])
                        value_76 = value_75
                        if math.isnan(value_76):
                            value_76 = 0
                        elif math.isinf(value_76):
                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                        else:
                            value_76 = int(value_76)
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        if value_68 is not None:
                            raise value_68
                        if value_77 < 0 or value_77 >= len(value_69.cells):
                            raise PortableFault(1, None)
                        value_69.cells[value_77].value = value_78
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_79 = None
                        try:
                            value_81 = local_t2p_l72_8a8b358134_5
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_80 = value_82
                        except PortableFault as value_83:
                            value_79 = value_83
                            value_80 = None
                        value_84 = -(1.0)
                        if value_79 is not None:
                            raise value_79
                        value_80._cell(5).value = value_84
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
                value_85 = local_t2p_l72_8a8b358134_5
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                value_88 = value_87 == 0.0
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l72_8a8b358134_5
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                        _stmt_stack[-1].append(value_91)
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l76_7abea40ec6_39
                        value_94 = value_92.capacity
                        try:
                            value_92.cells.append(_Cell(value_93))
                            value_95 = len(value_92.cells)
                            value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                            if value_92.capacity != value_94:
                                value_92.owner = object()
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
                        value_96 = local_t2p_l72_8a8b358134_5
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = (value_97._fields[3].get() if value_97._addressed & (1 << 3) else value_97._fields[3])
                        _stmt_stack[-1].append(value_98)
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l77_93acd82ba8_57
                        value_101 = value_99.capacity
                        try:
                            value_99.cells.append(_Cell(value_100))
                            value_102 = len(value_99.cells)
                            value_99.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                            if value_99.capacity != value_101:
                                value_99.owner = object()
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
                        value_103 = local_t2p_l72_8a8b358134_5
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
                        value_106 = value_105 == 1.0
                        if value_106:
                            value_108 = local_t2p_l76_7abea40ec6_39
                            value_107 = value_108
                        else:
                            value_109 = local_t2p_l77_93acd82ba8_57
                            value_107 = value_109
                        value_110 = _Cell(value_107)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsEnqueueJob_402290____06319bc7e7(state, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l73_0c46b7f83c_11
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                _roots.operands[0].append(value_114)
                return value_114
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

_linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245 = False
def fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245"
    global _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245 = True
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l189_8a5c294126_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_13172fe69da3.fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, value_4, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074 = False
def fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074, unit_10a897eda7c4, unit_4d89f1d7a209, unit_4f0fc2f83cfb, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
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
                        local_t2p_l211_804722c2e7_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l211_804722c2e7_3)
                    value_6 = value_5
                local_t2p_l212_c44a312e45_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l213_82c75efeee_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l213_82c75efeee_7
                            value_10 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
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
                                    local_t2p_l214_0cab2ba1c0_18 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_20 = local_t2p_l214_0cab2ba1c0_18
                                            value_21 = local_t2p_l212_c44a312e45_6.get()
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
                                                nonlocal local_t2p_l213_82c75efeee_7, local_t2p_l214_0cab2ba1c0_18
                                                with _roots.heap.statement_context:
                                                    value_29 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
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
                                                    value_33 = local_t2p_l213_82c75efeee_7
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
                                                    value_39 = _Cell(value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = local_t2p_l212_c44a312e45_6.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    if value_40 is None:
                                                        raise PortableFault(1, None)
                                                    value_41 = value_40.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l214_0cab2ba1c0_18
                                                    value_43 = value_42
                                                    if math.isnan(value_43):
                                                        value_43 = 0
                                                    elif math.isinf(value_43):
                                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                                    else:
                                                        value_43 = int(value_43)
                                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                                    if value_44 < 0 or value_44 >= len(value_41.cells):
                                                        raise PortableFault(1, None)
                                                    value_45 = value_41.cells[value_44].get()
                                                    value_46 = _Cell(value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_39, value_46)
                                                    if value_47:
                                                        with _roots.heap.statement_context:
                                                            value_48 = _Cell("t2p: native filesystem option/thenable prototype hooks are not admitted")
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_48)
                                                            _stmt_stack[-1].append(value_49)
                                                    else:
                                                        pass
                                            value_28()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_50():
                                                nonlocal local_t2p_l213_82c75efeee_7, local_t2p_l214_0cab2ba1c0_18
                                                try:
                                                    value_51 = local_t2p_l214_0cab2ba1c0_18
                                                    value_52 = value_51 + 1.0
                                                    local_t2p_l214_0cab2ba1c0_18 = value_52
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_50()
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
                                value_53 = local_t2p_l213_82c75efeee_7
                                value_54 = value_53 + 1.0
                                local_t2p_l213_82c75efeee_7 = value_54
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
                    local_t2p_l215_d22d0faa12_54 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_56 = local_t2p_l215_d22d0faa12_54
                            value_57 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.get()
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57.get()
                            value_59 = len(value_58.cells)
                            value_60 = int(value_59) & ((1 << 64) - 1)
                            value_61 = float(value_60)
                            value_62 = value_56 < value_61
                            value_63 = value_62
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_63:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_64 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.get()
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    value_66 = local_t2p_l215_d22d0faa12_54
                                    value_67 = value_66
                                    if math.isnan(value_67):
                                        value_67 = 0
                                    elif math.isinf(value_67):
                                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                    else:
                                        value_67 = int(value_67)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    if value_68 < 0 or value_68 >= len(value_65.cells):
                                        raise PortableFault(1, None)
                                    value_69 = value_65.cells[value_68].get()
                                    local_t2p_l216_8c17a7d239_69 = _roots.bind(_Cell(value_69))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l217_b4ca42f6f8_70 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l218_d0778f7314_71 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_73 = local_t2p_l218_d0778f7314_71
                                                value_74 = local_t2p_l216_8c17a7d239_69.get()
                                                if value_74 is None:
                                                    raise PortableFault(1, None)
                                                value_75 = value_74.get()
                                                value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                                if value_76 is None:
                                                    raise PortableFault(1, None)
                                                value_77 = value_76.get()
                                                value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                                                if value_78 is None:
                                                    raise PortableFault(1, None)
                                                value_79 = value_78.get()
                                                value_80 = len(value_79.cells)
                                                value_81 = int(value_80) & ((1 << 64) - 1)
                                                value_82 = float(value_81)
                                                value_83 = value_73 < value_82
                                                value_84 = value_83
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_84:
                                                break
                                            try:
                                                def value_85():
                                                    nonlocal local_t2p_l215_d22d0faa12_54, local_t2p_l217_b4ca42f6f8_70, local_t2p_l218_d0778f7314_71
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_86 = local_t2p_l216_8c17a7d239_69.get()
                                                            if value_86 is None:
                                                                raise PortableFault(1, None)
                                                            value_87 = value_86.get()
                                                            value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                                                            if value_88 is None:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88.get()
                                                            value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                                                            if value_90 is None:
                                                                raise PortableFault(1, None)
                                                            value_91 = value_90.get()
                                                            value_92 = local_t2p_l218_d0778f7314_71
                                                            value_93 = value_92
                                                            if math.isnan(value_93):
                                                                value_93 = 0
                                                            elif math.isinf(value_93):
                                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                            else:
                                                                value_93 = int(value_93)
                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                            if value_94 < 0 or value_94 >= len(value_91.cells):
                                                                raise PortableFault(1, None)
                                                            value_95 = value_91.cells[value_94].get()
                                                            local_t2p_l219_02df5149c4_95 = value_95
                                                            _roots.scopes[-1].append(local_t2p_l219_02df5149c4_95)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_97 = local_t2p_l219_02df5149c4_95
                                                            if value_97 is None:
                                                                raise PortableFault(1, None)
                                                            value_98 = value_97.get()
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = local_t2p_l216_8c17a7d239_69.get()
                                                            _stmt_stack[-1].append(value_101)
                                                            if value_101 is None:
                                                                raise PortableFault(1, None)
                                                            value_102 = value_101.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_100, value_104)
                                                            if value_105:
                                                                with _roots.heap.statement_context:
                                                                    value_106 = local_t2p_l219_02df5149c4_95
                                                                    if value_106 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_107 = value_106.get()
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = (value_107._fields[4].get() if value_107._addressed & (1 << 4) else value_107._fields[4])
                                                                    value_109 = local_t2p_l216_8c17a7d239_69.get()
                                                                    _stmt_stack[-1].append(value_109)
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = (value_110._fields[5].get() if value_110._addressed & (1 << 5) else value_110._fields[5])
                                                                    value_112 = value_108 != value_111
                                                                    value_113 = value_112
                                                                    if not value_112:
                                                                        value_114 = local_t2p_l219_02df5149c4_95
                                                                        if value_114 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_115 = value_114.get()
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                                                                        _stmt_stack[-1].append(value_116)
                                                                        value_117 = _Cell(value_116)
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = local_t2p_l216_8c17a7d239_69.get()
                                                                        _stmt_stack[-1].append(value_118)
                                                                        if value_118 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_119 = value_118.get()
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_117, value_121)
                                                                        value_123 = not (value_122)
                                                                        value_113 = value_123
                                                                    value_124 = value_113
                                                                    if not value_113:
                                                                        value_125 = local_t2p_l219_02df5149c4_95
                                                                        if value_125 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_126 = value_125.get()
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = (value_126._fields[2].get() if value_126._addressed & (1 << 2) else value_126._fields[2])
                                                                        _stmt_stack[-1].append(value_127)
                                                                        value_128 = _Cell(value_127)
                                                                        _stmt_stack[-1].append(value_128)
                                                                        value_129 = local_t2p_l216_8c17a7d239_69.get()
                                                                        _stmt_stack[-1].append(value_129)
                                                                        if value_129 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_130 = value_129.get()
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = (value_130._fields[3].get() if value_130._addressed & (1 << 3) else value_130._fields[3])
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = _Cell(value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_128, value_132)
                                                                        value_134 = not (value_133)
                                                                        value_124 = value_134
                                                                    value_135 = value_124
                                                                    if not value_124:
                                                                        value_136 = local_t2p_l219_02df5149c4_95
                                                                        if value_136 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_137 = value_136.get()
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = (value_137._fields[3].get() if value_137._addressed & (1 << 3) else value_137._fields[3])
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = local_t2p_l216_8c17a7d239_69.get()
                                                                        _stmt_stack[-1].append(value_140)
                                                                        if value_140 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_141 = value_140.get()
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = (value_141._fields[4].get() if value_141._addressed & (1 << 4) else value_141._fields[4])
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_139, value_143)
                                                                        value_145 = not (value_144)
                                                                        value_135 = value_145
                                                                    if value_135:
                                                                        with _roots.heap.statement_context:
                                                                            value_146 = _Cell("t2p: native filesystem Promise prototype hooks are not admitted")
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_146)
                                                                            _stmt_stack[-1].append(value_147)
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l217_b4ca42f6f8_70 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                value_85()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_148():
                                                    nonlocal local_t2p_l215_d22d0faa12_54, local_t2p_l217_b4ca42f6f8_70, local_t2p_l218_d0778f7314_71
                                                    try:
                                                        value_149 = local_t2p_l218_d0778f7314_71
                                                        value_150 = value_149 + 1.0
                                                        local_t2p_l218_d0778f7314_71 = value_150
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_148()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l217_b4ca42f6f8_70
                                    value_152 = not (value_151)
                                    if value_152:
                                        def value_153():
                                            nonlocal local_t2p_l215_d22d0faa12_54, local_t2p_l217_b4ca42f6f8_70
                                            _stmt_stack.append([])
                                            try:
                                                value_154 = _Cell("t2p: native filesystem Promise prototype hooks are not admitted")
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_154)
                                                _stmt_stack[-1].append(value_155)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_153()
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
                                value_156 = local_t2p_l215_d22d0faa12_54
                                value_157 = value_156 + 1.0
                                local_t2p_l215_d22d0faa12_54 = value_157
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
