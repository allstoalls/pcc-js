# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8 = False
def fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8"
    global _linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8, unit_232313f05355, unit_3709fadcad49, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l50_a93244f920_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l51_495981ac44_6 = value_6
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l51_495981ac44_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_9)
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l51_495981ac44_6
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_13)
                        value_15 = value_14 + " is not a function"
                        value_16 = "Promise resolver " + value_15
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        raise _Return(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = value_19.tag
                value_21 = value_20 != 7
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: Promise construction needs its allocated receiver")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        raise _Return(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l52_4223434bf1_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l52_4223434bf1_25)
                            value_28 = value_27
                        with _roots.heap.scope_context:
                            try:
                                value_29 = _Vector([], 0)
                                local_t2p_l53_5fc9cb59f5_29 = _roots.bind(_Cell(value_29))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = _roots.keep(local_t2p_l53_5fc9cb59f5_29)
                            value_32 = value_31
                        value_33 = -(1.0)
                        value_34 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10015____719ca58848(0.0, value_24, value_28, value_32, False, value_33))
                        local_t2p_l54_0591951947_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l54_0591951947_34)
                    value_37 = value_36
                local_t2p_l55_88de113ff7_37 = value_37
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = None
                try:
                    value_41 = local_t2p_l49_dfa465f779_0.get()
                    if value_41.tag != 7:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    value_40 = value_43
                except PortableFault as value_44:
                    value_39 = value_44
                    value_40 = None
                value_45 = local_t2p_l55_88de113ff7_37
                value_46 = _Cell(value_45)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(23, [value_46])
                if value_39 is not None:
                    raise value_39
                value_40._cell(5).value = _storage._store_1ace6f09ebc9cd(value_40._cell(5).value, value_47)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l56_3eec12e389_50 = value_50
                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l51_495981ac44_6
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = local_t2p_l56_3eec12e389_50
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                    value_61 = _Cell(value_60)
                                    value_62 = local_t2p_l56_3eec12e389_50
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                                    value_65 = _Cell(value_64)
                                    value_66 = _Vector([value_61, value_65], 2)
                                    local_t2p_l57_b6d032597d_66 = _roots.bind(_Cell(value_66))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_68 = _roots.keep(local_t2p_l57_b6d032597d_66)
                                value_69 = value_68
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_55, value_57, value_70)
                            _stmt_stack[-1].append(value_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_53:
                        if value_53.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l58_6c79e4146d_71 = _roots.bind(_Cell(value_53.value))
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l56_3eec12e389_50
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_79 = local_t2p_l58_6c79e4146d_71.get()
                                            value_80 = _Cell(value_79)
                                            value_81 = _Vector([value_80], 1)
                                            local_t2p_l59_1390630493_81 = _roots.bind(_Cell(value_81))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_83 = _roots.keep(local_t2p_l59_1390630493_81)
                                        value_84 = value_83
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_76, value_78, value_85)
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
                            raise
                except BaseException as value_53:
                    value_52 = value_53
                if not isinstance(value_52, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_52):
                            pass
                    except BaseException as value_53:
                        value_52 = value_53
                if value_52 is not None:
                    raise value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_87)
                raise _Return(value_87)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693(state, local_t2p_l100_b145b592de_0) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693, unit_276a81d31fb4, unit_4f0fc2f83cfb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693 = True
    with state._heap.frame(state, (local_t2p_l100_b145b592de_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l100_b145b592de_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l101_11840e347f_4 = value_4
                _roots.scopes[-1].append(local_t2p_l101_11840e347f_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = None
                try:
                    value_8 = local_t2p_l101_11840e347f_4
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l101_11840e347f_4
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = value_13 >= 0.0
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        value_20 = local_t2p_l101_11840e347f_4
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                        value_23 = value_22
                        if math.isnan(value_23):
                            value_23 = 0
                        elif math.isinf(value_23):
                            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                        else:
                            value_23 = int(value_23)
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        if value_15 is not None:
                            raise value_15
                        if value_24 < 0 or value_24 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_16.cells[value_24].value = value_25
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l101_11840e347f_4
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_27 = value_29
                        except PortableFault as value_30:
                            value_26 = value_30
                            value_27 = None
                        value_31 = -(1.0)
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(5).value = value_31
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
def fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070"
    global _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070, unit_10a897eda7c4, unit_232313f05355, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070 = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("PromiseResolve called on non-object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_6)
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
                value_8 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l115_7d3eede67d_11 = value_11
                _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l115_7d3eede67d_11
                value_14 = value_13.tag
                value_15 = value_14 == 7
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l115_7d3eede67d_11
                            if value_16.tag != 7:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                            value_20 = _storage._copy_1ace6f09ebc9cd(value_19, False)
                            local_t2p_l116_1b5eaeac14_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_20)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l116_1b5eaeac14_20
                            value_23 = _storage._read_tag_1ace6f09ebc9cd(value_22, _roots.operands[-1])
                            value_24 = value_23 == 23
                            value_25 = value_24
                            if value_24:
                                value_26 = local_t2p_l115_7d3eede67d_11
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("constructor")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l113_2af19f2002_0.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _storage._equal_e18b50ad06c684(value_29, value_30)
                                value_25 = value_31
                            if value_25:
                                try:
                                    value_32 = local_t2p_l115_7d3eede67d_11
                                    _roots.operands[0].append(value_32)
                                    return value_32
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
                value_33 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l117_eddef7ff3e_35 = value_35
                _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l117_eddef7ff3e_35
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = local_t2p_l115_7d3eede67d_11
                        value_44 = _Cell(value_43)
                        value_45 = _Vector([value_44], 1)
                        local_t2p_l118_0f6ac37989_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l118_0f6ac37989_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_40, value_42, value_49)
                _stmt_stack[-1].append(value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l117_eddef7ff3e_35
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                _roots.operands[0].append(value_53)
                return value_53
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
def fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e, unit_13172fe69da3, unit_85e7203d7b78, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e = True
    with state._heap.frame(state, (local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l283_a60f7df81f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l284_dfa7d30a39_8 = value_8
                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l281_864fd093f5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l285_2425caa580_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l285_2425caa580_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l286_8dc26dbca8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l280_ccb2842d97_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l286_8dc26dbca8_19
                        value_24 = _Cell(value_23)
                        value_25 = _Vector([value_24], 1)
                        local_t2p_l287_01dde00aec_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l287_01dde00aec_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_22, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l288_8122bdc4d3_30 = value_30
                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = _Cell("")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l284_dfa7d30a39_8
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0):
                    def invoke(argument1, argument2):
                        return unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                        value_39 = _Cell(value_38)
                        return value_36(value_39)
                    return _Function(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d, invoke, clone, state._function_code(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d), (state, capture0,))
                value_40 = _roots.keep(value_36(value_35))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_32, value_33, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l289_4cb4af9464_42 = value_42
                _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l288_8122bdc4d3_30
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("then")
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l289_4cb4af9464_42
                        value_48 = _Cell(value_47)
                        value_49 = _Vector([value_48], 1)
                        local_t2p_l290_3751000242_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l290_3751000242_49)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_45, value_46, value_53)
                _stmt_stack[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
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
