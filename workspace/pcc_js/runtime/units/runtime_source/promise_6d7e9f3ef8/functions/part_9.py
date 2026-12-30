# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3 = False
def fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3(state, local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_0 = local_t2p_l186_9ff616a9ae_0._value if not local_t2p_l186_9ff616a9ae_0._state else local_t2p_l186_9ff616a9ae_0.get()
        local_t2p_l187_a8ac76b31e_1 = local_t2p_l187_a8ac76b31e_1._value if not local_t2p_l187_a8ac76b31e_1._state else local_t2p_l187_a8ac76b31e_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3 = True
    try:
        value_3 = local_t2p_l186_9ff616a9ae_0
        value_4 = local_t2p_l187_a8ac76b31e_1
        value_5 = unit_13172fe69da3.fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, value_3, value_4, 1.0, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59"
    if not _by_value:
        local_t2p_l241_ea025e53d8_0 = local_t2p_l241_ea025e53d8_0._value if not local_t2p_l241_ea025e53d8_0._state else local_t2p_l241_ea025e53d8_0.get()
        local_t2p_l242_b6edf2537f_1 = local_t2p_l242_b6edf2537f_1._value if not local_t2p_l242_b6edf2537f_1._state else local_t2p_l242_b6edf2537f_1.get()
        local_t2p_l243_ca8ea9adc4_2 = local_t2p_l243_ca8ea9adc4_2._value if not local_t2p_l243_ca8ea9adc4_2._state else local_t2p_l243_ca8ea9adc4_2.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59 = True
    try:
        value_4 = local_t2p_l241_ea025e53d8_0
        value_5 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, value_4, True)
        local_t2p_l244_a1c0e986e2_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l243_ca8ea9adc4_2
                value_10 = local_t2p_l242_b6edf2537f_1
                value_11 = local_t2p_l244_a1c0e986e2_5
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = _Cell(value_13)
                value_15 = local_t2p_l244_a1c0e986e2_5
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                value_18 = _Cell(value_17)
                value_19 = _Vector([value_14, value_18], 2)
                local_t2p_l245_2dbae27358_19 = _Cell(value_19)
                value_21 = local_t2p_l245_2dbae27358_19
                value_22 = value_21
                value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_10, value_22, True)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l246_0cb76d6b74_23 = _Cell(value_8.value)
                    value_25 = local_t2p_l244_a1c0e986e2_5
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_29 = local_t2p_l246_0cb76d6b74_23._value if not local_t2p_l246_0cb76d6b74_23._state else local_t2p_l246_0cb76d6b74_23.get()
                    value_30 = _Cell(value_29)
                    value_31 = _Vector([value_30], 1)
                    local_t2p_l247_8ba40fafca_31 = _Cell(value_31)
                    value_33 = local_t2p_l247_8ba40fafca_31
                    value_34 = value_33
                    value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_27, value_28, value_34, True)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e"
    if not _by_value:
        local_t2p_l248_babe08786a_0 = local_t2p_l248_babe08786a_0._value if not local_t2p_l248_babe08786a_0._state else local_t2p_l248_babe08786a_0.get()
        local_t2p_l250_56655f14ae_2 = local_t2p_l250_56655f14ae_2._value if not local_t2p_l250_56655f14ae_2._state else local_t2p_l250_56655f14ae_2.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e = True
    try:
        value_4 = local_t2p_l248_babe08786a_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = value_6.tag
        value_8 = value_7 != 0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l248_babe08786a_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
            value_13 = value_12.tag
            value_14 = value_13 != 0
            value_9 = value_14
        if value_9:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise executor has already been invoked with non-undefined arguments", True)
            return value_15
        else:
            pass
        value_16 = None
        try:
            value_18 = local_t2p_l248_babe08786a_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = local_t2p_l250_56655f14ae_2
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        if value_16 is not None:
            raise value_16
        value_17._cell(1).value = value_22
        value_23 = None
        try:
            value_25 = local_t2p_l248_babe08786a_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        value_28 = local_t2p_l250_56655f14ae_2
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, 1.0, True)
        if value_23 is not None:
            raise value_23
        value_24._cell(2).value = value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_promise_ts_rejectedPromises_1518__a10259fbe0(state):
    "Generated function: fn_t2p_rt_promise_ts_rejectedPromises_1518__a10259fbe0"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l1_135d58562b_1 = _Cell(value_1)
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
