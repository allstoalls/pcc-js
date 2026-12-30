# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4 = False
def fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3) -> None:
    "Generated function: fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4"
    global _linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4 = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l61_2f58a2b6a6_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                local_t2p_l65_f9c133897b_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l64_adcd6ff785_3.get()
                local_t2p_l66_5e235f308e_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l62_b3013a9588_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l62_b3013a9588_1.get()
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(value_16)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_20 = local_t2p_l61_2f58a2b6a6_0.get()
                                            if value_20 is None:
                                                raise PortableFault(1, None)
                                            value_21 = value_20.get()
                                            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                            value_23 = _Cell(value_22)
                                            value_24 = _Vector([value_23], 1)
                                            local_t2p_l67_c324e1f797_24 = _roots.bind(_Cell(value_24))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_26 = _roots.keep(local_t2p_l67_c324e1f797_24)
                                        value_27 = value_26
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_17, value_19, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l65_f9c133897b_7.value = value_29
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l66_5e235f308e_9 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l68_7c1e8a52bd_29 = _roots.bind(_Cell(value_15.value))
                                        try:
                                            value_31 = local_t2p_l68_7c1e8a52bd_29.get()
                                            local_t2p_l65_f9c133897b_7.value = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            local_t2p_l66_5e235f308e_9 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_15:
                            value_14 = value_15
                        if not isinstance(value_14, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_14):
                                    pass
                            except BaseException as value_15:
                                value_14 = value_15
                        if value_14 is not None:
                            raise value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l66_5e235f308e_9
                if value_32:
                    value_34 = local_t2p_l63_db453540ac_2.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                    _stmt_stack[-1].append(value_36)
                    value_33 = value_36
                else:
                    value_37 = local_t2p_l63_db453540ac_2.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                    _stmt_stack[-1].append(value_39)
                    value_33 = value_39
                value_40 = _Cell(value_33)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = local_t2p_l65_f9c133897b_7.get()
                        value_44 = _Cell(value_43)
                        value_45 = _Vector([value_44], 1)
                        local_t2p_l69_b7c6e616fa_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l69_b7c6e616fa_45)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968 = False
def fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968, unit_314b80af8b0c
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        _linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l79_e582939d8a_1.get()
                        value_7 = _Cell(value_6)
                        value_8 = local_t2p_l80_57d75c6e32_2.get()
                        value_9 = _Cell(value_8)
                        value_10 = _Vector([value_7, value_9], 2)
                        local_t2p_l81_ac80d6242e_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l81_ac80d6242e_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, value_5, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48 = False
def fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1):
    "Generated function: fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48"
    global _linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48, unit_276a81d31fb4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48 = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l139_5521bc3a57_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_4, value_6)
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

_linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3 = False
def fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3"
    global _linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3 = True
    with state._heap.frame(state, (local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l184_b59a86a168_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l185_cf50a3ed13_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd = False
def fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd = True
    with state._heap.frame(state, (local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l257_5f50f1db47_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l258_e93f55970c_1.get()
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_10], 1)
                        local_t2p_l259_a965fa378c_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l259_a965fa378c_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_4, value_6, value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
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
