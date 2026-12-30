# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8 = False
def fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8(state, local_t2p_l4425_a3386ca1ce_0, local_t2p_l4426_1bf0a68516_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8"
    global _linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8, unit_3709fadcad49, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8 = True
    with state._heap.frame(state, (local_t2p_l4425_a3386ca1ce_0, local_t2p_l4426_1bf0a68516_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4426_1bf0a68516_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4427_ce68c5d3fd_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4427_ce68c5d3fd_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l4427_ce68c5d3fd_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4427_ce68c5d3fd_6
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_15)
                        value_17 = value_16 + " is not a function"
                        value_18 = "Promise resolver " + value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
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
                value_21 = local_t2p_l4425_a3386ca1ce_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                value_23 = value_22 != 7
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("t2p: Promise construction needs its allocated receiver")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_24)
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
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l4428_5307388fe3_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l4428_5307388fe3_27)
                            value_30 = value_29
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Vector([], 0)
                                local_t2p_l4429_765d04e3d5_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l4429_765d04e3d5_31)
                            value_34 = value_33
                        value_35 = -(1.0)
                        value_36 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(0.0, value_26, value_30, value_34, False, value_35))
                        local_t2p_l4430_05f5f9e154_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l4430_05f5f9e154_36)
                    value_39 = value_38
                local_t2p_l4431_4cf2255007_39 = value_39
                _roots.scopes[-1].append(local_t2p_l4431_4cf2255007_39)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_43 = local_t2p_l4425_a3386ca1ce_0.get()
                    if value_43.tag != 7:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_42 = value_45
                except PortableFault as value_46:
                    value_41 = value_46
                    value_42 = None
                value_47 = local_t2p_l4431_4cf2255007_39
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, (value_48,))
                if value_41 is not None:
                    raise value_41
                value_42._cell(6).value = _storage._store_bd2038ed2e069f(value_42._cell(6).value, value_49)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l4425_a3386ca1ce_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l4432_10368c9de9_53 = value_53
                _roots.scopes[-1].append(local_t2p_l4432_10368c9de9_53)
            except (_Return, _Thrown) as _stmt_error:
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
                            value_57 = local_t2p_l4427_ce68c5d3fd_6
                            value_58 = _storage._copy_722c8d56560652(value_57, False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            with _roots.heap.scope_context:
                                try:
                                    value_62 = local_t2p_l4432_10368c9de9_53
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                                    value_65 = _storage._copy_722c8d56560652(value_64, False)
                                    value_66 = _Cell(value_65)
                                    value_67 = local_t2p_l4432_10368c9de9_53
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                    value_71 = _Cell(value_70)
                                    value_72 = _Vector([value_66, value_71], 2)
                                    local_t2p_l4433_ab836dc5f3_72 = _roots.bind(_Cell(value_72))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_74 = _roots.keep(local_t2p_l4433_ab836dc5f3_72)
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_59, value_61, value_76)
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
                        if value_56.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4434_e45882e09f_77 = _roots.bind(_Cell(value_56.value))
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l4432_10368c9de9_53
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _storage._copy_722c8d56560652(value_81, False)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_86 = local_t2p_l4434_e45882e09f_77.get()
                                            value_87 = _storage._copy_722c8d56560652(value_86, False)
                                            value_88 = _Cell(value_87)
                                            value_89 = _Vector([value_88], 1)
                                            local_t2p_l4435_23616e3d0c_89 = _roots.bind(_Cell(value_89))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_91 = _roots.keep(local_t2p_l4435_23616e3d0c_89)
                                        value_92 = value_91
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_83, value_85, value_93)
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
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693 = False
def fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693(state, local_t2p_l4476_23648194d7_0) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693, unit_276a81d31fb4, unit_4f0fc2f83cfb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693 = True
    with state._heap.frame(state, (local_t2p_l4476_23648194d7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4476_23648194d7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l4477_1aa4640785_5 = value_5
                _roots.scopes[-1].append(local_t2p_l4477_1aa4640785_5)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_9 = local_t2p_l4477_1aa4640785_5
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
                value_12 = local_t2p_l4477_1aa4640785_5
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
                            value_18 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_17 = value_19
                        except PortableFault as value_20:
                            value_16 = value_20
                            value_17 = None
                        value_21 = local_t2p_l4477_1aa4640785_5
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
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        if value_16 is not None:
                            raise value_16
                        if value_25 < 0 or value_25 >= len(value_17.cells):
                            raise PortableFault(1, None)
                        value_17.cells[value_25].value = _storage._store_722c8d56560652(value_17.cells[value_25].value, value_26)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_27 = None
                        try:
                            value_29 = local_t2p_l4477_1aa4640785_5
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

_linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070 = False
def fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, local_t2p_l4489_2b48f818cb_0, local_t2p_l4490_1fa1a0cd3b_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070"
    global _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070, unit_10a897eda7c4, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070 = True
    with state._heap.frame(state, (local_t2p_l4489_2b48f818cb_0, local_t2p_l4490_1fa1a0cd3b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4489_2b48f818cb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("PromiseResolve called on non-object")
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
                value_8 = local_t2p_l4490_1fa1a0cd3b_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l4491_ef1fe0243a_11 = value_11
                _roots.scopes[-1].append(local_t2p_l4491_ef1fe0243a_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l4491_ef1fe0243a_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 7
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l4491_ef1fe0243a_11
                            if value_16.tag != 7:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                            value_20 = _storage._copy_bd2038ed2e069f(value_19, False)
                            local_t2p_l4492_53f1baf2f9_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l4492_53f1baf2f9_20)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l4492_53f1baf2f9_20
                            value_23 = _storage._read_tag_bd2038ed2e069f(value_22, _roots.operands[-1])
                            value_24 = value_23 == 23
                            value_25 = value_24
                            if value_24:
                                value_26 = local_t2p_l4491_ef1fe0243a_11
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("constructor")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l4489_2b48f818cb_0.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _storage._equal_722c8d56560652(value_30, value_32)
                                value_25 = value_33
                            if value_25:
                                try:
                                    value_34 = local_t2p_l4491_ef1fe0243a_11
                                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                                    _roots.operands[0].append(value_35)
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
                value_36 = local_t2p_l4489_2b48f818cb_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l4493_0cc4c2dea8_39 = value_39
                _roots.scopes[-1].append(local_t2p_l4493_0cc4c2dea8_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l4493_0cc4c2dea8_39
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        value_48 = local_t2p_l4491_ef1fe0243a_11
                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                        value_50 = _Cell(value_49)
                        value_51 = _Vector([value_50], 1)
                        local_t2p_l4494_71240e6960_51 = _roots.bind(_Cell(value_51))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l4494_71240e6960_51)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_45, value_47, value_55)
                _stmt_stack[-1].append(value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l4493_0cc4c2dea8_39
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _roots.operands[0].append(value_60)
                return value_60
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e(state, local_t2p_l4656_37fc45376d_0, local_t2p_l4657_6b0fa1b75c_1, local_t2p_l4658_5428a38eae_2, local_t2p_l4659_42ab237b1c_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e, unit_13172fe69da3, unit_232313f05355, unit_51fda80c043a, unit_85e7203d7b78, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e = True
    with state._heap.frame(state, (local_t2p_l4656_37fc45376d_0, local_t2p_l4657_6b0fa1b75c_1, local_t2p_l4658_5428a38eae_2, local_t2p_l4659_42ab237b1c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4659_42ab237b1c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4660_44a857554a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4660_44a857554a_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l4657_6b0fa1b75c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l4661_04bb224007_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l4661_04bb224007_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_14, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l4662_019026c36a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l4662_019026c36a_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l4656_37fc45376d_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l4662_019026c36a_20
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        value_27 = _Cell(value_26)
                        value_28 = _Vector([value_27], 1)
                        local_t2p_l4663_bdde3ce46f_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l4663_bdde3ce46f_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_24, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l4664_c8d5facbe6_33 = value_33
                _roots.scopes[-1].append(local_t2p_l4664_c8d5facbe6_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l4660_44a857554a_8
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0):
                    def invoke(argument1, argument2):
                        return unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, True)
                        value_43 = _Cell(value_42)
                        return value_40(value_43)
                    return _Function(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d, invoke, clone, state._function_code(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d), (state, capture0,))
                value_44 = _roots.keep(value_40(value_39))
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_35, value_36, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l4665_317fbb2f6e_46 = value_46
                _roots.scopes[-1].append(local_t2p_l4665_317fbb2f6e_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l4664_c8d5facbe6_33
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("then")
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    try:
                        value_52 = local_t2p_l4665_317fbb2f6e_46
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        value_54 = _Cell(value_53)
                        value_55 = _Vector([value_54], 1)
                        local_t2p_l4666_6836ffe01e_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l4666_6836ffe01e_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_50, value_51, value_59)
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
