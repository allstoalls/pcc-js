# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5 = False
def fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
    global _linked_fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5, unit_276a81d31fb4, unit_8a73b480b428, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5 = True
    try:
        value_3 = local_t2p_l24_80c640f929_0
        value_4 = local_t2p_l25_e68f9c066f_1
        value_5 = _storage._equal_e18b50ad06c684(value_3, value_4)
        if value_5:
            value_6 = local_t2p_l24_80c640f929_0
            value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
            value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_7, "Chaining cycle detected for promise #<Promise>", True)
            value_9 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_6, value_8, True, True)
            raise _Return(None)
        else:
            pass
        value_10 = local_t2p_l25_e68f9c066f_1
        value_11 = value_10.tag
        value_12 = value_11 != 7
        if value_12:
            value_13 = local_t2p_l24_80c640f929_0
            value_14 = local_t2p_l25_e68f9c066f_1
            value_15 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_13, value_14, False, True)
            raise _Return(None)
        else:
            pass
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l26_3953cfda15_16 = _Cell(value_16)
        value_18 = None
        try:
            try:
                value_20 = local_t2p_l25_e68f9c066f_1
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "then", True)
                local_t2p_l26_3953cfda15_16._value = value_21
                local_t2p_l26_3953cfda15_16._state = 0
            except _Thrown as value_19:
                if value_19.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l27_bbe1d21ecf_21 = _Cell(value_19.value)
                    value_23 = local_t2p_l24_80c640f929_0
                    value_24 = local_t2p_l27_bbe1d21ecf_21._value if not local_t2p_l27_bbe1d21ecf_21._state else local_t2p_l27_bbe1d21ecf_21.get()
                    value_25 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_23, value_24, True, True)
                    raise _Return(None)
                else:
                    raise
        except BaseException as value_19:
            value_18 = value_19
        if not isinstance(value_18, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_18):
                    pass
            except BaseException as value_19:
                value_18 = value_19
        if value_18 is not None:
            raise value_18
        value_26 = local_t2p_l26_3953cfda15_16._value if not local_t2p_l26_3953cfda15_16._state else local_t2p_l26_3953cfda15_16.get()
        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_26, True)
        value_28 = not (value_27)
        if value_28:
            value_29 = local_t2p_l24_80c640f929_0
            value_30 = local_t2p_l25_e68f9c066f_1
            value_31 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_29, value_30, False, True)
            raise _Return(None)
        else:
            pass
        value_32 = local_t2p_l26_3953cfda15_16._value if not local_t2p_l26_3953cfda15_16._state else local_t2p_l26_3953cfda15_16.get()
        local_t2p_l28_fa5f01525c_32 = value_32
        value_34 = local_t2p_l24_80c640f929_0
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l25_e68f9c066f_1
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l28_fa5f01525c_32
        value_39 = _Cell(value_38)
        def value_40(capture0, capture1, capture2):
            def invoke():
                return unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59(state, capture0, capture1, capture2)
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture2._value if not capture2._state else capture2.get()
                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                value_49 = _Cell(value_48)
                return value_40(value_43, value_46, value_49)
            return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_4790____2b6c638c59), (state, capture0, capture1, capture2,))
        value_50 = value_40(value_35, value_37, value_39)
        value_51 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_scopedJob_1929____2652d9ad73(state, value_50, True)
        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_51, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786 = False
def fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
    global _linked_fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786, unit_10a897eda7c4, unit_232313f05355, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786 = True
    try:
        value_3 = local_t2p_l123_b768544202_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise.withResolvers called on non-object", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l123_b768544202_0
        value_8 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_7, True)
        local_t2p_l125_dfc203f750_8 = value_8
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l126_a538c967b7_10 = value_10
        value_12 = local_t2p_l126_a538c967b7_10
        value_13 = local_t2p_l125_dfc203f750_8
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "promise", value_15, True)
        value_17 = local_t2p_l126_a538c967b7_10
        value_18 = local_t2p_l125_dfc203f750_8
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "resolve", value_20, True)
        value_22 = local_t2p_l126_a538c967b7_10
        value_23 = local_t2p_l125_dfc203f750_8
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "reject", value_25, True)
        value_27 = local_t2p_l126_a538c967b7_10
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_anyError_18160____5046d2920a = False
def fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, local_t2p_l150_e87f8ce08f_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_anyError_18160____5046d2920a"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
    global _linked_fn_t2p_rt_promise_ts_anyError_18160____5046d2920a, unit_276a81d31fb4, unit_51fda80c043a, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_anyError_18160____5046d2920a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_anyError_18160____5046d2920a = True
    try:
        value_2 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_33f0d91551(state)
        value_3 = local_t2p_l150_e87f8ce08f_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_3, True)
        value_5 = _Cell(value_4)
        value_6 = "All promises were rejected"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_5, value_8], 2)
        local_t2p_l151_9fc4f6207a_9 = _Cell(value_9)
        value_11 = local_t2p_l151_9fc4f6207a_9
        value_12 = value_11
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_2, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1 = False
def fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1(state, local_t2p_l223_5ab93ccfa9_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_0 = local_t2p_l223_5ab93ccfa9_0._value if not local_t2p_l223_5ab93ccfa9_0._state else local_t2p_l223_5ab93ccfa9_0.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1, unit_10a897eda7c4, unit_b8709d0b44bc
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        _linked_fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1 = True
    try:
        value_2 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_3 = local_t2p_l223_5ab93ccfa9_0
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l224_cf6aece5de_5 = _Cell(value_5)
        value_7 = local_t2p_l224_cf6aece5de_5
        value_8 = value_7
        value_9 = unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1(state, value_2, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e = False
def fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e(state, local_t2p_l299_75376850f1_0, local_t2p_l300_5837fcac6d_1, local_t2p_l301_ffbfeb1fe0_2, local_t2p_l302_10e8864d93_3, local_t2p_l303_3e82642130_4, local_t2p_l304_f7bf752b09_5, local_t2p_l305_b60955803d_6, local_t2p_l306_e215249c92_7, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e"
    if not _by_value:
        local_t2p_l299_75376850f1_0 = local_t2p_l299_75376850f1_0._value if not local_t2p_l299_75376850f1_0._state else local_t2p_l299_75376850f1_0.get()
        local_t2p_l300_5837fcac6d_1 = local_t2p_l300_5837fcac6d_1._value if not local_t2p_l300_5837fcac6d_1._state else local_t2p_l300_5837fcac6d_1.get()
        local_t2p_l301_ffbfeb1fe0_2 = local_t2p_l301_ffbfeb1fe0_2._value if not local_t2p_l301_ffbfeb1fe0_2._state else local_t2p_l301_ffbfeb1fe0_2.get()
        local_t2p_l302_10e8864d93_3 = local_t2p_l302_10e8864d93_3._value if not local_t2p_l302_10e8864d93_3._state else local_t2p_l302_10e8864d93_3.get()
        local_t2p_l303_3e82642130_4 = local_t2p_l303_3e82642130_4._value if not local_t2p_l303_3e82642130_4._state else local_t2p_l303_3e82642130_4.get()
        local_t2p_l304_f7bf752b09_5 = local_t2p_l304_f7bf752b09_5._value if not local_t2p_l304_f7bf752b09_5._state else local_t2p_l304_f7bf752b09_5.get()
        local_t2p_l306_e215249c92_7 = local_t2p_l306_e215249c92_7._value if not local_t2p_l306_e215249c92_7._state else local_t2p_l306_e215249c92_7.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e, unit_3709fadcad49, unit_51fda80c043a, unit_85e7203d7b78, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_f as unit_85e7203d7b78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e = True
    try:
        value_9 = local_t2p_l304_f7bf752b09_5
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        if value_11:
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_12
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l304_f7bf752b09_5
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(0).value = True
        value_18 = None
        try:
            value_20 = local_t2p_l301_ffbfeb1fe0_2
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l303_3e82642130_4
        value_24 = value_23
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = local_t2p_l299_75376850f1_0
        value_27 = value_26 == 2.0
        if value_27:
            value_29 = local_t2p_l306_e215249c92_7
            value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 0.0, True)
            value_31 = unit_85e7203d7b78.fn_t2p_rt_promise_ts_settledResult_18965____e07803d65c(state, value_30, True, True)
            value_28 = value_31
        else:
            value_32 = local_t2p_l306_e215249c92_7
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_32, 0.0, True)
            value_28 = value_33
        if value_18 is not None:
            raise value_18
        if value_25 < 0 or value_25 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_19.cells[value_25].value = value_28
        value_34 = local_t2p_l300_5837fcac6d_1
        value_35 = local_t2p_l301_ffbfeb1fe0_2
        value_36 = local_t2p_l302_10e8864d93_3
        value_37 = local_t2p_l299_75376850f1_0
        value_38 = unit_3709fadcad49.fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, value_34, value_35, value_36, value_37, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_promise_ts_hostPromiseProperties__c6b8fe36ab(state):
    "Generated function: fn_t2p_rt_promise_ts_hostPromiseProperties__c6b8fe36ab"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
