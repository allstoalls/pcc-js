# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4 = False
def fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
        local_t2p_l63_db453540ac_2 = local_t2p_l63_db453540ac_2._value if not local_t2p_l63_db453540ac_2._state else local_t2p_l63_db453540ac_2.get()
        local_t2p_l64_adcd6ff785_3 = local_t2p_l64_adcd6ff785_3._value if not local_t2p_l64_adcd6ff785_3._state else local_t2p_l64_adcd6ff785_3.get()
    global _linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4 = True
    try:
        value_5 = local_t2p_l61_2f58a2b6a6_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        local_t2p_l65_f9c133897b_7 = _Cell(value_7)
        value_9 = local_t2p_l64_adcd6ff785_3
        local_t2p_l66_5e235f308e_9 = value_9
        value_11 = local_t2p_l62_b3013a9588_1
        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_11, True)
        if value_12:
            value_13 = None
            try:
                try:
                    value_15 = local_t2p_l62_b3013a9588_1
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_17 = local_t2p_l61_2f58a2b6a6_0
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17._value if not value_17._state else value_17.get()
                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                    value_20 = _Cell(value_19)
                    value_21 = _Vector([value_20], 1)
                    local_t2p_l67_c324e1f797_21 = _Cell(value_21)
                    value_23 = local_t2p_l67_c324e1f797_21
                    value_24 = value_23
                    value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_15, value_16, value_24, True)
                    local_t2p_l65_f9c133897b_7._value = value_25
                    local_t2p_l65_f9c133897b_7._state = 0
                    local_t2p_l66_5e235f308e_9 = False
                except _Thrown as value_14:
                    if value_14.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l68_7c1e8a52bd_25 = _Cell(value_14.value)
                        value_27 = local_t2p_l68_7c1e8a52bd_25._value if not local_t2p_l68_7c1e8a52bd_25._state else local_t2p_l68_7c1e8a52bd_25.get()
                        local_t2p_l65_f9c133897b_7._value = value_27
                        local_t2p_l65_f9c133897b_7._state = 0
                        local_t2p_l66_5e235f308e_9 = True
                    else:
                        raise
            except BaseException as value_14:
                value_13 = value_14
            if not isinstance(value_13, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_13):
                        pass
                except BaseException as value_14:
                    value_13 = value_14
            if value_13 is not None:
                raise value_13
        else:
            pass
        value_28 = local_t2p_l66_5e235f308e_9
        if value_28:
            value_30 = local_t2p_l63_db453540ac_2
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
            value_29 = value_32
        else:
            value_33 = local_t2p_l63_db453540ac_2
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
            value_29 = value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_37 = local_t2p_l65_f9c133897b_7._value if not local_t2p_l65_f9c133897b_7._state else local_t2p_l65_f9c133897b_7.get()
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l69_b7c6e616fa_39 = _Cell(value_39)
        value_41 = local_t2p_l69_b7c6e616fa_39
        value_42 = value_41
        value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_36, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968 = False
def fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
        local_t2p_l80_57d75c6e32_2 = local_t2p_l80_57d75c6e32_2._value if not local_t2p_l80_57d75c6e32_2._state else local_t2p_l80_57d75c6e32_2.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968, unit_314b80af8b0c
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        _linked_fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_0e8c492968 = True
    try:
        value_4 = local_t2p_l78_74f2c69a00_0
        value_5 = local_t2p_l79_e582939d8a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l80_57d75c6e32_2
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_6, value_8], 2)
        local_t2p_l81_ac80d6242e_9 = _Cell(value_9)
        value_11 = local_t2p_l81_ac80d6242e_9
        value_12 = value_11
        value_13 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, value_4, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48 = False
def fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48"
    if not _by_value:
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
    global _linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48, unit_276a81d31fb4, unit_73e301235121
    if not _linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_promise_ts_aggregateCall_16574____8e3303ee48 = True
    try:
        value_3 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state)
        value_4 = local_t2p_l139_5521bc3a57_1
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_3, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3 = False
def fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3"
    if not _by_value:
        local_t2p_l184_b59a86a168_0 = local_t2p_l184_b59a86a168_0._value if not local_t2p_l184_b59a86a168_0._state else local_t2p_l184_b59a86a168_0.get()
        local_t2p_l185_cf50a3ed13_1 = local_t2p_l185_cf50a3ed13_1._value if not local_t2p_l185_cf50a3ed13_1._state else local_t2p_l185_cf50a3ed13_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3 = True
    try:
        value_3 = local_t2p_l184_b59a86a168_0
        value_4 = local_t2p_l185_cf50a3ed13_1
        value_5 = unit_13172fe69da3.fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, value_3, value_4, 0.0, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd = False
def fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd"
    if not _by_value:
        local_t2p_l257_5f50f1db47_0 = local_t2p_l257_5f50f1db47_0._value if not local_t2p_l257_5f50f1db47_0._state else local_t2p_l257_5f50f1db47_0.get()
        local_t2p_l258_e93f55970c_1 = local_t2p_l258_e93f55970c_1._value if not local_t2p_l258_e93f55970c_1._state else local_t2p_l258_e93f55970c_1.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_12135____523f976dbd = True
    try:
        value_3 = local_t2p_l257_5f50f1db47_0
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = local_t2p_l258_e93f55970c_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l259_a965fa378c_9 = _Cell(value_9)
        value_11 = local_t2p_l259_a965fa378c_9
        value_12 = value_11
        value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_3, value_4, value_12, True)
        return None
    except _Return as returned:
        return returned.value
