# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8 = False
def fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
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
    try:
        value_3 = local_t2p_l50_a93244f920_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l51_495981ac44_4 = value_4
        value_6 = local_t2p_l51_495981ac44_4
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = local_t2p_l51_495981ac44_4
            value_10 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_9, True)
            value_11 = value_10 + " is not a function"
            value_12 = "Promise resolver " + value_11
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12, True)
            raise _Return(value_13)
        else:
            pass
        value_14 = local_t2p_l49_dfa465f779_0
        value_15 = value_14.tag
        value_16 = value_15 != 7
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Promise construction needs its allocated receiver", True)
            raise _Return(value_17)
        else:
            pass
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = _Vector([], 0)
        local_t2p_l52_4223434bf1_19 = _Cell(value_19)
        value_21 = local_t2p_l52_4223434bf1_19
        value_22 = value_21
        value_23 = _Vector([], 0)
        local_t2p_l53_5fc9cb59f5_23 = _Cell(value_23)
        value_25 = local_t2p_l53_5fc9cb59f5_23
        value_26 = value_25
        value_27 = -(1.0)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsPromise_10040____d9c2108a6b(0.0, value_18, value_22, value_26, False, value_27)
        local_t2p_l54_0591951947_28 = _Cell(value_28)
        value_30 = local_t2p_l54_0591951947_28
        value_31 = value_30
        local_t2p_l55_88de113ff7_31 = value_31
        value_33 = None
        try:
            value_35 = local_t2p_l49_dfa465f779_0
            if value_35.tag != 7:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_34 = value_37
        except PortableFault as value_38:
            value_33 = value_38
            value_34 = None
        value_39 = local_t2p_l55_88de113ff7_31
        value_40 = value_39
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(23, (value_40,))
        if value_33 is not None:
            raise value_33
        value_34._cell(6).value = _storage._store_f170232bf178d6(value_34._cell(6).value, value_41)
        value_42 = local_t2p_l49_dfa465f779_0
        value_43 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, value_42, True)
        local_t2p_l56_3eec12e389_43 = value_43
        value_45 = None
        try:
            try:
                value_47 = local_t2p_l51_495981ac44_4
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_49 = local_t2p_l56_3eec12e389_43
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                value_52 = _Cell(value_51)
                value_53 = local_t2p_l56_3eec12e389_43
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                value_56 = _Cell(value_55)
                value_57 = _Vector([value_52, value_56], 2)
                local_t2p_l57_b6d032597d_57 = _Cell(value_57)
                value_59 = local_t2p_l57_b6d032597d_57
                value_60 = value_59
                value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_47, value_48, value_60, True)
            except _Thrown as value_46:
                if value_46.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l58_6c79e4146d_61 = _Cell(value_46.value)
                    value_63 = local_t2p_l56_3eec12e389_43
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_67 = local_t2p_l58_6c79e4146d_61._value if not local_t2p_l58_6c79e4146d_61._state else local_t2p_l58_6c79e4146d_61.get()
                    value_68 = _Cell(value_67)
                    value_69 = _Vector([value_68], 1)
                    local_t2p_l59_1390630493_69 = _Cell(value_69)
                    value_71 = local_t2p_l59_1390630493_69
                    value_72 = value_71
                    value_73 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_65, value_66, value_72, True)
                else:
                    raise
        except BaseException as value_46:
            value_45 = value_46
        if not isinstance(value_45, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_45):
                    pass
            except BaseException as value_46:
                value_45 = value_46
        if value_45 is not None:
            raise value_45
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_74)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693 = False
def fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693(state, local_t2p_l100_b145b592de_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693, unit_276a81d31fb4, unit_4f0fc2f83cfb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693 = True
    try:
        value_2 = local_t2p_l100_b145b592de_0
        value_3 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_stateOf_2451____397f13c357(state, value_2, True)
        local_t2p_l101_11840e347f_3 = value_3
        value_5 = None
        try:
            value_7 = local_t2p_l101_11840e347f_3
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        if value_5 is not None:
            raise value_5
        value_6._cell(4).value = True
        value_10 = local_t2p_l101_11840e347f_3
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
        value_13 = value_12 >= 0.0
        if value_13:
            value_14 = None
            try:
                value_16 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
                value_16 = value_16._value if not value_16._state else value_16.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_15 = value_17
            except PortableFault as value_18:
                value_14 = value_18
                value_15 = None
            value_19 = local_t2p_l101_11840e347f_3
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
            value_22 = value_21
            if math.isnan(value_22):
                value_22 = 0
            elif math.isinf(value_22):
                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
            else:
                value_22 = int(value_22)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            if value_14 is not None:
                raise value_14
            if value_23 < 0 or value_23 >= len(value_15.cells):
                raise PortableFault(1, None)
            value_15.cells[value_23].value = value_24
            value_25 = None
            try:
                value_27 = local_t2p_l101_11840e347f_3
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_26 = value_28
            except PortableFault as value_29:
                value_25 = value_29
                value_26 = None
            value_30 = -(1.0)
            if value_25 is not None:
                raise value_25
            value_26._cell(5).value = value_30
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070 = False
def fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070"
    if not _by_value:
        local_t2p_l113_2af19f2002_0 = local_t2p_l113_2af19f2002_0._value if not local_t2p_l113_2af19f2002_0._state else local_t2p_l113_2af19f2002_0.get()
        local_t2p_l114_c1b047f1d0_1 = local_t2p_l114_c1b047f1d0_1._value if not local_t2p_l114_c1b047f1d0_1._state else local_t2p_l114_c1b047f1d0_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070, unit_10a897eda7c4, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070 = True
    try:
        value_3 = local_t2p_l113_2af19f2002_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "PromiseResolve called on non-object", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l114_c1b047f1d0_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        local_t2p_l115_7d3eede67d_8 = value_8
        value_10 = local_t2p_l115_7d3eede67d_8
        value_11 = value_10.tag
        value_12 = value_11 == 7
        if value_12:
            value_13 = local_t2p_l115_7d3eede67d_8
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
            value_17 = _storage._copy_f170232bf178d6(value_16, False)
            local_t2p_l116_1b5eaeac14_17 = value_17
            value_19 = local_t2p_l116_1b5eaeac14_17
            value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
            value_21 = value_20 == 23
            value_22 = value_21
            if value_21:
                value_23 = local_t2p_l115_7d3eede67d_8
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "constructor", True)
                value_25 = local_t2p_l113_2af19f2002_0
                value_26 = _storage._equal_e18b50ad06c684(value_24, value_25)
                value_22 = value_26
            if value_22:
                value_27 = local_t2p_l115_7d3eede67d_8
                return value_27
            else:
                pass
        else:
            pass
        value_28 = local_t2p_l113_2af19f2002_0
        value_29 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_28, True)
        local_t2p_l117_eddef7ff3e_29 = value_29
        value_31 = local_t2p_l117_eddef7ff3e_29
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l115_7d3eede67d_8
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l118_0f6ac37989_37 = _Cell(value_37)
        value_39 = local_t2p_l118_0f6ac37989_37
        value_40 = value_39
        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_34, value_40, True)
        value_42 = local_t2p_l117_eddef7ff3e_29
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e"
    if not _by_value:
        local_t2p_l280_ccb2842d97_0 = local_t2p_l280_ccb2842d97_0._value if not local_t2p_l280_ccb2842d97_0._state else local_t2p_l280_ccb2842d97_0.get()
        local_t2p_l281_864fd093f5_1 = local_t2p_l281_864fd093f5_1._value if not local_t2p_l281_864fd093f5_1._state else local_t2p_l281_864fd093f5_1.get()
        local_t2p_l283_a60f7df81f_3 = local_t2p_l283_a60f7df81f_3._value if not local_t2p_l283_a60f7df81f_3._state else local_t2p_l283_a60f7df81f_3.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e, unit_13172fe69da3, unit_232313f05355, unit_51fda80c043a, unit_85e7203d7b78, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e = True
    try:
        value_5 = local_t2p_l283_a60f7df81f_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l284_dfa7d30a39_6 = value_6
        value_8 = local_t2p_l281_864fd093f5_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l285_2425caa580_10 = _Cell(value_10)
        value_12 = local_t2p_l285_2425caa580_10
        value_13 = value_12
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_8, value_9, value_13, True)
        local_t2p_l286_8dc26dbca8_14 = value_14
        value_16 = local_t2p_l280_ccb2842d97_0
        value_17 = local_t2p_l286_8dc26dbca8_14
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l287_01dde00aec_19 = _Cell(value_19)
        value_21 = local_t2p_l287_01dde00aec_19
        value_22 = value_21
        value_23 = fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_16, value_22, True)
        local_t2p_l288_8122bdc4d3_23 = value_23
        value_25 = local_t2p_l284_dfa7d30a39_6
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1, argument2):
                return unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                return value_27(value_30)
            return _Function(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d, invoke, clone, state._function_code(unit_85e7203d7b78.fn_t2p_rt_promise_ts_t2p_static_fn_14372____534b36855d), (state, capture0,))
        value_31 = value_27(value_26)
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 0.0, value_31, True)
        local_t2p_l289_4cb4af9464_32 = value_32
        value_34 = local_t2p_l288_8122bdc4d3_23
        value_35 = local_t2p_l289_4cb4af9464_32
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l290_3751000242_37 = _Cell(value_37)
        value_39 = local_t2p_l290_3751000242_37
        value_40 = value_39
        value_41 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_34, "then", value_40, True)
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
