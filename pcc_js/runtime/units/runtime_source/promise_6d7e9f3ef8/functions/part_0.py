# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357 = False
def fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, local_t2p_l4381_48e05e8534_0):
    "Generated function: fn_t2p_rt_promise_ts_stateOf_2451____397f13c357"
    global _linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357, unit_3709fadcad49, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_stateOf_2451____397f13c357 = True
    with state._heap.frame(state, (local_t2p_l4381_48e05e8534_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4381_48e05e8534_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l4381_48e05e8534_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l4382_33f216c8cd_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l4382_33f216c8cd_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l4382_33f216c8cd_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 23
                            if value_13:
                                try:
                                    value_14 = local_t2p_l4382_33f216c8cd_9
                                    if value_14.tag != 23:
                                        raise PortableFault(1, None)
                                    value_15 = value_14._read(0)
                                    _roots.operands[0].append(value_15)
                                    return value_15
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
                value_16 = local_t2p_l4381_48e05e8534_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_18)
                value_20 = value_19 + ""
                value_21 = "Method Promise.prototype.then called on incompatible receiver " + value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_22)
                _stmt_stack[-1].append(value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l4383_b7e2eeb6f2_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l4383_b7e2eeb6f2_25)
                            value_28 = value_27
                        with _roots.heap.scope_context:
                            try:
                                value_29 = _Vector([], 0)
                                local_t2p_l4384_c9f9591cb1_29 = _roots.bind(_Cell(value_29))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = _roots.keep(local_t2p_l4384_c9f9591cb1_29)
                            value_32 = value_31
                        value_33 = -(1.0)
                        value_34 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(0.0, value_24, value_28, value_32, False, value_33))
                        local_t2p_l4385_fce79bd100_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l4385_fce79bd100_34)
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2 = False
def fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, local_t2p_l4386_42d358b2da_0, local_t2p_l4387_a1246c13e4_1, local_t2p_l4388_72065f51d2_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2"
    global _linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2, unit_4f0fc2f83cfb, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2:
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2 = True
    with state._heap.frame(state, (local_t2p_l4386_42d358b2da_0, local_t2p_l4387_a1246c13e4_1, local_t2p_l4388_72065f51d2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4386_42d358b2da_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4389_9358db11ee_7 = value_7
                _roots.scopes[-1].append(local_t2p_l4389_9358db11ee_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l4389_9358db11ee_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = value_11 != 0.0
                if value_12:
                    try:
                        return None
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
                value_13 = None
                try:
                    value_15 = local_t2p_l4389_9358db11ee_7
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l4388_72065f51d2_2.get()
                if value_18:
                    value_19 = 2.0
                else:
                    value_19 = 1.0
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = None
                try:
                    value_22 = local_t2p_l4389_9358db11ee_7
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l4387_a1246c13e4_1.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                if value_20 is not None:
                    raise value_20
                value_21._cell(1).value = _storage._store_722c8d56560652(value_21._cell(1).value, value_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l4388_72065f51d2_2.get()
                if value_27:
                    value_29 = local_t2p_l4389_9358db11ee_7
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                    _stmt_stack[-1].append(value_31)
                    value_28 = value_31
                else:
                    value_32 = local_t2p_l4389_9358db11ee_7
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                    _stmt_stack[-1].append(value_34)
                    value_28 = value_34
                local_t2p_l4390_a44832fefc_34 = value_28
                _roots.scopes[-1].append(local_t2p_l4390_a44832fefc_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = None
                try:
                    value_38 = local_t2p_l4389_9358db11ee_7
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                with _roots.heap.scope_context:
                    try:
                        value_41 = _Vector([], 0)
                        local_t2p_l4391_4cd8ebd8c6_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l4391_4cd8ebd8c6_41)
                    value_44 = value_43
                if value_36 is not None:
                    raise value_36
                value_37._cell(2).value = value_44
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = None
                try:
                    value_47 = local_t2p_l4389_9358db11ee_7
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                with _roots.heap.scope_context:
                    try:
                        value_50 = _Vector([], 0)
                        local_t2p_l4392_eac7993259_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l4392_eac7993259_50)
                    value_53 = value_52
                if value_45 is not None:
                    raise value_45
                value_46._cell(3).value = value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l4388_72065f51d2_2.get()
                value_55 = value_54
                if value_54:
                    value_56 = local_t2p_l4389_9358db11ee_7
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[4].get() if value_57._addressed & (1 << 4) else value_57._fields[4])
                    value_59 = not (value_58)
                    value_55 = value_59
                if value_55:
                    try:
                        value_60 = None
                        try:
                            value_62 = local_t2p_l4389_9358db11ee_7
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_61 = value_63
                        except PortableFault as value_64:
                            value_60 = value_64
                            value_61 = None
                        value_65 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        value_67 = len(value_66.cells)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        value_69 = float(value_68)
                        if value_60 is not None:
                            raise value_60
                        value_61._cell(5).value = value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                        _stmt_stack[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l4386_42d358b2da_0.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _storage._copy_722c8d56560652(value_72, False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = value_71.capacity
                        try:
                            value_71.cells.append(_Cell(value_73))
                            value_75 = len(value_71.cells)
                            value_71.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                            if value_71.capacity != value_74:
                                value_71.owner = object()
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
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4393_24c99acb13_75 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_77 = local_t2p_l4393_24c99acb13_75
                            value_78 = local_t2p_l4390_a44832fefc_34
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            value_80 = len(value_79.cells)
                            value_81 = int(value_80) & ((1 << 64) - 1)
                            value_82 = float(value_81)
                            value_83 = value_77 < value_82
                            value_84 = value_83
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_84:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l4390_a44832fefc_34
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l4393_24c99acb13_75
                                value_88 = value_87
                                if math.isnan(value_88):
                                    value_88 = 0
                                elif math.isinf(value_88):
                                    value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                else:
                                    value_88 = int(value_88)
                                value_89 = int(value_88) & ((1 << 64) - 1)
                                if value_89 < 0 or value_89 >= len(value_86.cells):
                                    raise PortableFault(1, None)
                                value_90 = value_86.cells[value_89].get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_91)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_93 = local_t2p_l4393_24c99acb13_75
                                value_94 = value_93 + 1.0
                                local_t2p_l4393_24c99acb13_75 = value_94
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b = False
def fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b, unit_10a897eda7c4
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        _linked_fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c = False
def fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c(state, local_t2p_l4503_a6c8ffb469_0, local_t2p_l4504_584e26bf86_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c"
    global _linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c, unit_10a897eda7c4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c = True
    with state._heap.frame(state, (local_t2p_l4503_a6c8ffb469_0, local_t2p_l4504_584e26bf86_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4503_a6c8ffb469_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Promise.try called on non-object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        raise _Return(value_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l4503_a6c8ffb469_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l4505_86fbf447ed_11 = value_11
                _roots.scopes[-1].append(local_t2p_l4505_86fbf447ed_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l4504_584e26bf86_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l4506_386a0cff25_16 = value_16
                _roots.scopes[-1].append(local_t2p_l4506_386a0cff25_16)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = _Vector([], 0)
                        local_t2p_l4507_959e0b3c97_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l4507_959e0b3c97_18)
                    value_21 = value_20
                local_t2p_l4508_ac82b47fdf_21 = value_21
                _roots.scopes[-1].append(local_t2p_l4508_ac82b47fdf_21)
            except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l4509_d05ed57c92_22 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l4509_d05ed57c92_22
                            value_25 = local_t2p_l4504_584e26bf86_1.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l4508_ac82b47fdf_21
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l4504_584e26bf86_1.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l4509_d05ed57c92_22
                                value_37 = value_36
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _storage._copy_722c8d56560652(value_39, False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = value_33.capacity
                                try:
                                    value_33.cells.append(_Cell(value_40))
                                    value_42 = len(value_33.cells)
                                    value_33.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                    if value_33.capacity != value_41:
                                        value_33.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l4509_d05ed57c92_22
                                value_44 = value_43 + 1.0
                                local_t2p_l4509_d05ed57c92_22 = value_44
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l4510_da4322e1da_45 = _roots.bind(_Cell(value_45))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l4506_386a0cff25_16
                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_51)
                            value_53 = not (value_52)
                            if value_53:
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l4506_386a0cff25_16
                                    value_55 = _storage._copy_722c8d56560652(value_54, False)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, value_56)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_58)
                                    _stmt_stack[-1].append(value_59)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_60 = local_t2p_l4506_386a0cff25_16
                            value_61 = _storage._copy_722c8d56560652(value_60, False)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l4508_ac82b47fdf_21
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_62, value_64, value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l4510_da4322e1da_45.value = _storage._store_722c8d56560652(local_t2p_l4510_da4322e1da_45.value, value_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_48:
                        if value_48.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4511_fb9867f566_67 = _roots.bind(_Cell(value_48.value))
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l4505_86fbf447ed_11
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _storage._copy_722c8d56560652(value_71, False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_76 = local_t2p_l4511_fb9867f566_67.get()
                                            value_77 = _storage._copy_722c8d56560652(value_76, False)
                                            value_78 = _Cell(value_77)
                                            value_79 = _Vector([value_78], 1)
                                            local_t2p_l4512_8901e9e97c_79 = _roots.bind(_Cell(value_79))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_81 = _roots.keep(local_t2p_l4512_8901e9e97c_79)
                                        value_82 = value_81
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_73, value_75, value_83)
                                    _stmt_stack[-1].append(value_84)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_85 = local_t2p_l4505_86fbf447ed_11
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                                    _stmt_stack[-1].append(value_88)
                                    raise _Return(value_88)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_48:
                    value_47 = value_48
                if not isinstance(value_47, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_47):
                            pass
                    except BaseException as value_48:
                        value_47 = value_48
                if value_47 is not None:
                    raise value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l4505_86fbf447ed_11
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                _stmt_stack[-1].append(value_91)
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                with _roots.heap.scope_context:
                    try:
                        value_96 = local_t2p_l4510_da4322e1da_45.get()
                        value_97 = _storage._copy_722c8d56560652(value_96, False)
                        value_98 = _Cell(value_97)
                        value_99 = _Vector([value_98], 1)
                        local_t2p_l4513_a5a22d5d4c_99 = _roots.bind(_Cell(value_99))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_101 = _roots.keep(local_t2p_l4513_a5a22d5d4c_99)
                    value_102 = value_101
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_93, value_95, value_103)
                _stmt_stack[-1].append(value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l4505_86fbf447ed_11
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                _stmt_stack[-1].append(value_107)
                value_108 = _storage._copy_722c8d56560652(value_107, False)
                _stmt_stack[-1].append(value_108)
                raise _Return(value_108)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551 = False
def fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state):
    "Generated function: fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551"
    global _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551, unit_1939b7e81368, unit_4d89f1d7a209, unit_4f0fc2f83cfb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_912eeadc70ed, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("AggregateError")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_912eeadc70ed.fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945, invoke, clone, state._function_code(unit_1939b7e81368.fn_t2p_rt_promise_ts_aggregateConstruct_166_6d7921a945), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l4523_58a5d498cf_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l4523_58a5d498cf_12)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("prototype")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            local_t2p_l4524_47be673dc3_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l4524_47be673dc3_17)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_19 = local_t2p_l4524_47be673dc3_17
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l4525_1d068e4d55_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l4525_1d068e4d55_24)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_26 = local_t2p_l4525_1d068e4d55_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("constructor")
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l4523_58a5d498cf_12
                            value_30 = _storage._copy_722c8d56560652(value_29, False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, value_28, value_31, value_32, value_33, value_34)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_36 = local_t2p_l4525_1d068e4d55_24
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("name")
                            _stmt_stack[-1].append(value_38)
                            value_39 = "AggregateError"
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(False)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(True)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(True)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_37, value_38, value_41, value_42, value_43, value_44)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_46 = local_t2p_l4525_1d068e4d55_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("message")
                            _stmt_stack[-1].append(value_48)
                            value_49 = ""
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_47, value_48, value_51, value_52, value_53, value_54)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_56 = local_t2p_l4523_58a5d498cf_12
                            value_57 = _storage._read_tag_722c8d56560652(value_56, _roots.operands[-1])
                            value_58 = value_57 == 7
                            if value_58:
                                _stmt_stack.append([])
                                try:
                                    value_59 = None
                                    try:
                                        value_61 = local_t2p_l4523_58a5d498cf_12
                                        if value_61.tag != 7:
                                            raise PortableFault(1, None)
                                        value_62 = value_61._read(0)
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_60 = value_63
                                    except PortableFault as value_64:
                                        value_59 = value_64
                                        value_60 = None
                                    value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                    _stmt_stack[-1].append(value_65)
                                    if value_59 is not None:
                                        raise value_59
                                    value_60._cell(0).value = _storage._store_722c8d56560652(value_60._cell(0).value, value_65)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_66 = local_t2p_l4523_58a5d498cf_12
                                    if value_66.tag != 7:
                                        raise PortableFault(1, None)
                                    value_67 = value_66._read(0)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l4525_1d068e4d55_24
                                    value_71 = value_70
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_71,))
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(False)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(False)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_68, value_69, value_73, value_74, value_75, value_76)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_78 = local_t2p_l4523_58a5d498cf_12
                            value_79 = _storage._read_tag_722c8d56560652(value_78, _roots.operands[-1])
                            value_80 = value_79 == 7
                            if value_80:
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l4523_58a5d498cf_12
                                    if value_81.tag != 7:
                                        raise PortableFault(1, None)
                                    value_82 = value_81._read(0)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("AggregateError")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_83, value_84)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_86 = local_t2p_l4523_58a5d498cf_12
                            value_87 = _storage._copy_722c8d56560652(value_86, False)
                            state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.value = _storage._store_722c8d56560652(state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.value, value_87)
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
            try:
                value_88 = state.global_t2p_rt_promise_ts_aggregateErrorConstruc_f93819fb71.get()
                value_89 = _storage._copy_722c8d56560652(value_88, False)
                _roots.operands[0].append(value_89)
                return value_89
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c = False
def fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c(state, local_t2p_l4603_0d4f88d3e9_0, local_t2p_l4604_eeb05fc779_1):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c = True
    with state._heap.frame(state, (local_t2p_l4603_0d4f88d3e9_0, local_t2p_l4604_eeb05fc779_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4604_eeb05fc779_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4605_4c25f472ba_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4605_4c25f472ba_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l4603_0d4f88d3e9_0.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.invoke()
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_9:
                        raise
                except BaseException as value_9:
                    value_8 = value_9
                if not isinstance(value_8, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_8):
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l4605_4c25f472ba_6
                                value_13 = _storage._copy_722c8d56560652(value_12, False)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442(state, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_9:
                        value_8 = value_9
                if value_8 is not None:
                    raise value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                raise _Return(value_16)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_promise_ts_t2p_static_fn_2265____713d9eb5e3(state, local_t2p_l4606_f98f60951d_0, local_t2p_l4607_92fd681b0f_1, local_t2p_l4608_a934ad9554_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_2265____713d9eb5e3"
    with state._heap.frame(state, (local_t2p_l4606_f98f60951d_0, local_t2p_l4607_92fd681b0f_1, local_t2p_l4608_a934ad9554_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4607_92fd681b0f_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4606_f98f60951d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4608_a934ad9554_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = value_13.clone() if value_13 is not None else None
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _storage._copy_722c8d56560652(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_12(value_15, value_18)
                    return _Function(fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_t2p_static_fn_2288____8af21d388c), (state, capture0, capture1,))
                value_19 = _roots.keep(value_12(value_8, value_11))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_20 = value_6.invoke(value_19)
                _stmt_stack[-1].append(value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e(state, local_t2p_l4630_c02e3b214b_0, local_t2p_l4631_34048a956d_1, local_t2p_l4632_9cc0ac89df_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e, unit_912eeadc70ed
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10324____33450b824e = True
    with state._heap.frame(state, (local_t2p_l4630_c02e3b214b_0, local_t2p_l4631_34048a956d_1, local_t2p_l4632_9cc0ac89df_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4630_c02e3b214b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4632_9cc0ac89df_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4631_34048a956d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, value_5, value_8, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765(state, local_t2p_l4667_5998f2e3bb_0, local_t2p_l4668_5202ee960e_1, local_t2p_l4669_b64005cd76_2, local_t2p_l4670_2cc61d2c6c_3, local_t2p_l4671_263e64a001_4, local_t2p_l4672_9ac4ba9167_5, local_t2p_l4673_a9ada30453_6, local_t2p_l4674_9ad80b9af6_7):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765, unit_3709fadcad49, unit_51fda80c043a, unit_85e7203d7b78, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765 = True
    with state._heap.frame(state, (local_t2p_l4667_5998f2e3bb_0, local_t2p_l4668_5202ee960e_1, local_t2p_l4669_b64005cd76_2, local_t2p_l4670_2cc61d2c6c_3, local_t2p_l4671_263e64a001_4, local_t2p_l4672_9ac4ba9167_5, local_t2p_l4673_a9ada30453_6, local_t2p_l4674_9ad80b9af6_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4672_9ac4ba9167_5.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                if value_11:
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_12)
                        return value_12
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
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l4672_9ac4ba9167_5.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l4669_b64005cd76_2.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = local_t2p_l4671_263e64a001_4.get()
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = local_t2p_l4667_5998f2e3bb_0.get()
                value_27 = value_26 == 2.0
                if value_27:
                    value_29 = local_t2p_l4674_9ad80b9af6_7.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(0.0)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_85e7203d7b78.fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c(state, value_33, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_28 = value_35
                else:
                    value_36 = local_t2p_l4674_9ad80b9af6_7.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(0.0)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_28 = value_39
                if value_18 is not None:
                    raise value_18
                if value_25 < 0 or value_25 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_19.cells[value_25].value = _storage._store_722c8d56560652(value_19.cells[value_25].value, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l4668_5202ee960e_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4669_b64005cd76_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4670_2cc61d2c6c_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4667_5998f2e3bb_0.get()
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_3709fadcad49.fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, value_41, value_43, value_45, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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
