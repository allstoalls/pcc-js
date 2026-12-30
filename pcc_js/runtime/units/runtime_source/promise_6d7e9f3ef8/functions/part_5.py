# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad = False
def fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, local_t2p_l4446_81ce12e2c7_0, local_t2p_l4447_a09d090b09_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad"
    global _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad, unit_10a897eda7c4, unit_276a81d31fb4, unit_3709fadcad49, unit_4f0fc2f83cfb, unit_51fda80c043a, unit_894a00b7c76c, unit_ac73ed8aef22, unit_b8709d0b44bc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad = True
    with state._heap.frame(state, (local_t2p_l4446_81ce12e2c7_0, local_t2p_l4447_a09d090b09_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4446_81ce12e2c7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4448_d10b84f774_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4448_d10b84f774_6)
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
                value_8 = local_t2p_l4446_81ce12e2c7_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l4449_4669a2e9bc_13 = value_13
                _roots.scopes[-1].append(local_t2p_l4449_4669a2e9bc_13)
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
                value_15 = local_t2p_l4447_a09d090b09_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l4450_900257ba4f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l4450_900257ba4f_18)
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
                value_20 = local_t2p_l4447_a09d090b09_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l4451_6b7ecae175_23 = value_23
                _roots.scopes[-1].append(local_t2p_l4451_6b7ecae175_23)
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
                value_25 = local_t2p_l4448_d10b84f774_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4449_4669a2e9bc_13
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4450_900257ba4f_18
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke():
                        return unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1(state, capture0, capture1, capture2)
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture2.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        return value_32(value_34, value_36, value_39)
                    return _Function(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1, invoke, clone, state._function_code(unit_3709fadcad49.fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1), (state, capture0, capture1, capture2,))
                value_40 = _roots.keep(value_32(value_26, value_28, value_31))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l4452_36d5d62f39_42 = value_42
                _roots.scopes[-1].append(local_t2p_l4452_36d5d62f39_42)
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
                value_44 = local_t2p_l4448_d10b84f774_6
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4449_4669a2e9bc_13
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l4451_6b7ecae175_23
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2):
                    def invoke():
                        return unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e(state, capture0, capture1, capture2)
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _storage._copy_722c8d56560652(value_56, True)
                        value_58 = _Cell(value_57)
                        return value_51(value_53, value_55, value_58)
                    return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e), (state, capture0, capture1, capture2,))
                value_59 = _roots.keep(value_51(value_45, value_47, value_50))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l4453_832a8dbaf8_61 = value_61
                _roots.scopes[-1].append(local_t2p_l4453_832a8dbaf8_61)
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
                    value_65 = local_t2p_l4448_d10b84f774_6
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
                value_68 = local_t2p_l4448_d10b84f774_6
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
                            value_74 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_73 = value_75
                        except PortableFault as value_76:
                            value_72 = value_76
                            value_73 = None
                        value_77 = local_t2p_l4448_d10b84f774_6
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
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        if value_72 is not None:
                            raise value_72
                        if value_81 < 0 or value_81 >= len(value_73.cells):
                            raise PortableFault(1, None)
                        value_73.cells[value_81].value = _storage._store_722c8d56560652(value_73.cells[value_81].value, value_82)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_83 = None
                        try:
                            value_85 = local_t2p_l4448_d10b84f774_6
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
                value_89 = local_t2p_l4448_d10b84f774_6
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                value_92 = value_91 == 0.0
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l4448_d10b84f774_6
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
                        value_97 = local_t2p_l4452_36d5d62f39_42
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
                        value_100 = local_t2p_l4448_d10b84f774_6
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
                        value_104 = local_t2p_l4453_832a8dbaf8_61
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
                        value_107 = local_t2p_l4448_d10b84f774_6
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                        value_110 = value_109 == 1.0
                        if value_110:
                            value_112 = local_t2p_l4452_36d5d62f39_42
                            value_111 = value_112
                        else:
                            value_113 = local_t2p_l4453_832a8dbaf8_61
                            value_111 = value_113
                        value_114 = _Cell(value_111)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_114)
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
                value_116 = local_t2p_l4449_4669a2e9bc_13
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                value_119 = _storage._copy_722c8d56560652(value_118, False)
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

_linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245 = False
def fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245(state, local_t2p_l4564_fbad4fa3b9_0, local_t2p_l4565_ca4eaa76d3_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245"
    global _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245 = True
    with state._heap.frame(state, (local_t2p_l4564_fbad4fa3b9_0, local_t2p_l4565_ca4eaa76d3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4564_fbad4fa3b9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4565_ca4eaa76d3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_13172fe69da3.fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074 = False
def fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074, unit_10a897eda7c4, unit_3d0c4d3b503e, unit_4f0fc2f83cfb, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_0639160074:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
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
                        local_t2p_l4587_7994107a22_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l4587_7994107a22_3)
                    value_6 = value_5
                local_t2p_l4588_4aedef70e9_6 = _roots.bind(_Cell(value_6))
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
                    local_t2p_l4589_b85da5720a_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l4589_b85da5720a_7
                            value_10 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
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
                                    local_t2p_l4590_ba3cdf08b9_18 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_20 = local_t2p_l4590_ba3cdf08b9_18
                                            value_21 = local_t2p_l4588_4aedef70e9_6.get()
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
                                                nonlocal local_t2p_l4589_b85da5720a_7, local_t2p_l4590_ba3cdf08b9_18
                                                with _roots.heap.statement_context:
                                                    value_29 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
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
                                                    value_33 = local_t2p_l4589_b85da5720a_7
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
                                                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l4588_4aedef70e9_6.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    if value_41 is None:
                                                        raise PortableFault(1, None)
                                                    value_42 = value_41.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = local_t2p_l4590_ba3cdf08b9_18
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
                                                    value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_40, value_47)
                                                    if value_48:
                                                        with _roots.heap.statement_context:
                                                            value_49 = _Cell("t2p: native filesystem option/thenable prototype hooks are not admitted")
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_49)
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
                                                nonlocal local_t2p_l4589_b85da5720a_7, local_t2p_l4590_ba3cdf08b9_18
                                                try:
                                                    value_52 = local_t2p_l4590_ba3cdf08b9_18
                                                    value_53 = value_52 + 1.0
                                                    local_t2p_l4590_ba3cdf08b9_18 = value_53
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
                                value_54 = local_t2p_l4589_b85da5720a_7
                                value_55 = value_54 + 1.0
                                local_t2p_l4589_b85da5720a_7 = value_55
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
                    local_t2p_l4591_325e390f1e_55 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_57 = local_t2p_l4591_325e390f1e_55
                            value_58 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.get()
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
                                    value_65 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804.get()
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    value_67 = local_t2p_l4591_325e390f1e_55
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
                                    local_t2p_l4592_f32268a874_70 = _roots.bind(_Cell(value_70))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l4593_aa3f82c580_71 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l4594_470c0bff0c_72 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_74 = local_t2p_l4594_470c0bff0c_72
                                                value_75 = local_t2p_l4592_f32268a874_70.get()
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
                                                    nonlocal local_t2p_l4591_325e390f1e_55, local_t2p_l4593_aa3f82c580_71, local_t2p_l4594_470c0bff0c_72
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_87 = local_t2p_l4592_f32268a874_70.get()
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
                                                            value_93 = local_t2p_l4594_470c0bff0c_72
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
                                                            local_t2p_l4595_e7a146fe43_96 = value_96
                                                            _roots.scopes[-1].append(local_t2p_l4595_e7a146fe43_96)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_98 = local_t2p_l4595_e7a146fe43_96
                                                            if value_98 is None:
                                                                raise PortableFault(1, None)
                                                            value_99 = value_98.get()
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = _storage._copy_722c8d56560652(value_100, False)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = local_t2p_l4592_f32268a874_70.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            if value_103 is None:
                                                                raise PortableFault(1, None)
                                                            value_104 = value_103.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _storage._copy_722c8d56560652(value_105, False)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = _Cell(value_106)
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_102, value_107)
                                                            if value_108:
                                                                with _roots.heap.statement_context:
                                                                    value_109 = local_t2p_l4595_e7a146fe43_96
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = (value_110._fields[4].get() if value_110._addressed & (1 << 4) else value_110._fields[4])
                                                                    value_112 = local_t2p_l4592_f32268a874_70.get()
                                                                    _stmt_stack[-1].append(value_112)
                                                                    if value_112 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_113 = value_112.get()
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = (value_113._fields[5].get() if value_113._addressed & (1 << 5) else value_113._fields[5])
                                                                    value_115 = value_111 != value_114
                                                                    value_116 = value_115
                                                                    if not value_115:
                                                                        value_117 = local_t2p_l4595_e7a146fe43_96
                                                                        if value_117 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_118 = value_117.get()
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = local_t2p_l4592_f32268a874_70.get()
                                                                        _stmt_stack[-1].append(value_122)
                                                                        if value_122 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_123 = value_122.get()
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = (value_123._fields[2].get() if value_123._addressed & (1 << 2) else value_123._fields[2])
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = _storage._copy_722c8d56560652(value_124, False)
                                                                        _stmt_stack[-1].append(value_125)
                                                                        value_126 = _Cell(value_125)
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_121, value_126)
                                                                        value_128 = not (value_127)
                                                                        value_116 = value_128
                                                                    value_129 = value_116
                                                                    if not value_116:
                                                                        value_130 = local_t2p_l4595_e7a146fe43_96
                                                                        if value_130 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_131 = value_130.get()
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = local_t2p_l4592_f32268a874_70.get()
                                                                        _stmt_stack[-1].append(value_135)
                                                                        if value_135 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_136 = value_135.get()
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = (value_136._fields[3].get() if value_136._addressed & (1 << 3) else value_136._fields[3])
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = _storage._copy_722c8d56560652(value_137, False)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_134, value_139)
                                                                        value_141 = not (value_140)
                                                                        value_129 = value_141
                                                                    value_142 = value_129
                                                                    if not value_129:
                                                                        value_143 = local_t2p_l4595_e7a146fe43_96
                                                                        if value_143 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_144 = value_143.get()
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = _storage._copy_722c8d56560652(value_145, False)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = _Cell(value_146)
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = local_t2p_l4592_f32268a874_70.get()
                                                                        _stmt_stack[-1].append(value_148)
                                                                        if value_148 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_149 = value_148.get()
                                                                        _stmt_stack[-1].append(value_149)
                                                                        value_150 = (value_149._fields[4].get() if value_149._addressed & (1 << 4) else value_149._fields[4])
                                                                        _stmt_stack[-1].append(value_150)
                                                                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                                                                        _stmt_stack[-1].append(value_151)
                                                                        value_152 = _Cell(value_151)
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_147, value_152)
                                                                        value_154 = not (value_153)
                                                                        value_142 = value_154
                                                                    if value_142:
                                                                        with _roots.heap.statement_context:
                                                                            value_155 = _Cell("t2p: native filesystem Promise prototype hooks are not admitted")
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_155)
                                                                            _stmt_stack[-1].append(value_156)
                                                                    else:
                                                                        pass
                                                                try:
                                                                    local_t2p_l4593_aa3f82c580_71 = True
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
                                                    nonlocal local_t2p_l4591_325e390f1e_55, local_t2p_l4593_aa3f82c580_71, local_t2p_l4594_470c0bff0c_72
                                                    try:
                                                        value_158 = local_t2p_l4594_470c0bff0c_72
                                                        value_159 = value_158 + 1.0
                                                        local_t2p_l4594_470c0bff0c_72 = value_159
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
                                    value_160 = local_t2p_l4593_aa3f82c580_71
                                    value_161 = not (value_160)
                                    if value_161:
                                        def value_162():
                                            nonlocal local_t2p_l4591_325e390f1e_55, local_t2p_l4593_aa3f82c580_71
                                            _stmt_stack.append([])
                                            try:
                                                value_163 = _Cell("t2p: native filesystem Promise prototype hooks are not admitted")
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_163)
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
                                value_165 = local_t2p_l4591_325e390f1e_55
                                value_166 = value_165 + 1.0
                                local_t2p_l4591_325e390f1e_55 = value_166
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_01f37e870d = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_01f37e870d(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_01f37e870d"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_01f37e870d, unit_b5e5486ca7f1
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_01f37e870d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_01f37e870d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_hostPromiseProperties__c6b8fe36ab(state)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_5c3229d565 = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_5c3229d565(state):
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_5c3229d565"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_5c3229d565, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_5c3229d565:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_5c3229d565 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_promisePrototype_1557__fc2f6d6cb0(state)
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

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_32c25ba65c = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_32c25ba65c(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_32c25ba65c"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_32c25ba65c, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_32c25ba65c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_32c25ba65c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_t2p_top_1652_done___in_d7177353cb(state)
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
