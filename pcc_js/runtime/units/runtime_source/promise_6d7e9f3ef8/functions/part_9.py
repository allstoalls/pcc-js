# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3 = False
def fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3(state, local_t2p_l4562_ca8a54f03f_0, local_t2p_l4563_65bb8caf38_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3"
    global _linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3 = True
    with state._heap.frame(state, (local_t2p_l4562_ca8a54f03f_0, local_t2p_l4563_65bb8caf38_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4562_ca8a54f03f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4563_65bb8caf38_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(1.0)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59(state, local_t2p_l4617_cb2ec1ab44_0, local_t2p_l4618_0a6ab0e3f9_1, local_t2p_l4619_8bab494d31_2) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59 = True
    with state._heap.frame(state, (local_t2p_l4617_cb2ec1ab44_0, local_t2p_l4618_0a6ab0e3f9_1, local_t2p_l4619_8bab494d31_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4617_cb2ec1ab44_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4620_aa81388377_7 = value_7
                _roots.scopes[-1].append(local_t2p_l4620_aa81388377_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l4619_8bab494d31_2.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _storage._copy_722c8d56560652(value_11, False)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l4618_0a6ab0e3f9_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l4620_aa81388377_7
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                                    value_21 = _Cell(value_20)
                                    value_22 = local_t2p_l4620_aa81388377_7
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                                    value_26 = _Cell(value_25)
                                    value_27 = _Vector([value_21, value_26], 2)
                                    local_t2p_l4621_635244bf76_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l4621_635244bf76_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_13, value_16, value_31)
                            _stmt_stack[-1].append(value_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4622_9ebf54d5a0_32 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l4620_aa81388377_7
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_41 = local_t2p_l4622_9ebf54d5a0_32.get()
                                            value_42 = _storage._copy_722c8d56560652(value_41, False)
                                            value_43 = _Cell(value_42)
                                            value_44 = _Vector([value_43], 1)
                                            local_t2p_l4623_f46311b6fe_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l4623_f46311b6fe_44)
                                        value_47 = value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_38, value_40, value_48)
                                    _stmt_stack[-1].append(value_49)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e(state, local_t2p_l4624_812a6ef755_0, local_t2p_l4625_59e45e657b_1, local_t2p_l4626_2e9b824621_2):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e = True
    with state._heap.frame(state, (local_t2p_l4624_812a6ef755_0, local_t2p_l4625_59e45e657b_1, local_t2p_l4626_2e9b824621_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4624_812a6ef755_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l4624_812a6ef755_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 0
                    value_9 = value_14
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Promise executor has already been invoked with non-undefined arguments")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = None
                try:
                    value_19 = local_t2p_l4624_812a6ef755_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = local_t2p_l4626_2e9b824621_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                if value_17 is not None:
                    raise value_17
                value_18._cell(1).value = _storage._store_722c8d56560652(value_18._cell(1).value, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = None
                try:
                    value_28 = local_t2p_l4624_812a6ef755_0.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = local_t2p_l4626_2e9b824621_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(1.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                if value_26 is not None:
                    raise value_26
                value_27._cell(2).value = _storage._store_722c8d56560652(value_27._cell(2).value, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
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

def fn_t2p_rt_promise_ts_rejectedPromises_1518__a10259fbe0(state):
    "Generated function: fn_t2p_rt_promise_ts_rejectedPromises_1518__a10259fbe0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71380_e1feddbedf_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71380_e1feddbedf_1)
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
