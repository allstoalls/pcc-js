# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd = False
def fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, local_t2p_l29_4c5d1997b2_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    global _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd, unit_232313f05355, unit_3709fadcad49, unit_65cf4c55b078, unit_73e301235121, unit_8a73b480b428, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd = True
    try:
        value_2 = local_t2p_l29_4c5d1997b2_0
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_2, True)
        value_4 = not (value_3)
        if value_4:
            value_5 = local_t2p_l29_4c5d1997b2_0
            value_6 = value_5.tag
            value_7 = value_6 == 7
            value_8 = value_7
            if value_7:
                value_9 = local_t2p_l29_4c5d1997b2_0
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
                value_14 = value_13 == 4
                value_8 = value_14
            if value_8:
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Promise capability needs the source function constructor protocol", True)
            else:
                pass
            value_16 = local_t2p_l29_4c5d1997b2_0
            value_17 = unit_3709fadcad49.fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, value_16, True)
            value_18 = value_17 + " is not a constructor"
            value_19 = "" + value_18
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_21, value_22, value_23)
            local_t2p_l30_f4b3324412_24 = _Cell(value_24)
            value_26 = local_t2p_l30_f4b3324412_24
            value_27 = value_26
            return value_27
        else:
            pass
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_28, value_29, value_30)
        local_t2p_l31_c45a39a612_31 = _Cell(value_31)
        value_33 = local_t2p_l31_c45a39a612_31
        value_34 = value_33
        local_t2p_l32_adacdc6612_34 = value_34
        value_36 = local_t2p_l32_adacdc6612_34
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1, argument2):
                return unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_t2p_static_fn_5661____9eb088094e), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 2.0, value_41, True)
        local_t2p_l33_2273933e52_42 = value_42
        value_44 = None
        try:
            value_46 = local_t2p_l32_adacdc6612_34
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_45 = value_47
        except PortableFault as value_48:
            value_44 = value_48
            value_45 = None
        value_49 = local_t2p_l29_4c5d1997b2_0
        value_50 = local_t2p_l33_2273933e52_42
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l34_ff37ecc8ca_52 = _Cell(value_52)
        value_54 = local_t2p_l34_ff37ecc8ca_52
        value_55 = value_54
        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_49, value_55, True)
        if value_44 is not None:
            raise value_44
        value_45._cell(0).value = value_56
        value_57 = local_t2p_l32_adacdc6612_34
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
        value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_59, True)
        value_61 = not (value_60)
        value_62 = value_61
        if not value_61:
            value_63 = local_t2p_l32_adacdc6612_34
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
            value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_65, True)
            value_67 = not (value_66)
            value_62 = value_67
        if value_62:
            value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise resolve or reject function is not callable", True)
        else:
            pass
        value_69 = local_t2p_l32_adacdc6612_34
        return value_69
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19 = False
def fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19"
    global _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19, unit_14232b3dff1b, unit_276a81d31fb4, unit_314b80af8b0c, unit_4f0fc2f83cfb, unit_51fda80c043a, unit_65cf4c55b078, unit_7b3fe7ddb961, unit_83e9fd0f714b, unit_894a00b7c76c, unit_8a73b480b428, unit_912eeadc70ed, unit_a3f5c78ce292, unit_b5e5486ca7f1, unit_b8709d0b44bc, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_9 as unit_8a73b480b428
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_7 as unit_b8709d0b44bc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19 = True
    try:
        value_1 = state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07), (state, ))
            value_5 = value_4()
            def value_6():
                def invoke(argument0, argument1):
                    return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_6()
                return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseConstruct_8534__091fff6cc8), (state, ))
            value_7 = value_6()
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "Promise", 1.0, value_5, value_7, True)
            local_t2p_l196_c7afb23433_8 = value_8
            value_10 = local_t2p_l196_c7afb23433_8
            state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c.value = value_10
            value_11 = local_t2p_l196_c7afb23433_8
            value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_11, True)
            value_13 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_14 = local_t2p_l196_c7afb23433_8
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_13, "constructor", value_14, False, True, True, True)
            value_16 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
            local_t2p_l197_205f8a75d2_18 = value_18
            value_20 = local_t2p_l197_205f8a75d2_18
            def value_21():
                def invoke(argument0, argument1):
                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_21()
                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseThen_9991____90d3bdabad), (state, ))
            value_22 = value_21()
            value_23 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_20, "then", 2.0, value_22, True)
            value_24 = local_t2p_l197_205f8a75d2_18
            def value_25():
                def invoke(argument0, argument1):
                    return unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_25()
                return _Function(unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2, invoke, clone, state._function_code(unit_894a00b7c76c.fn_t2p_rt_promise_ts_promiseCatch_13196____d1811f60a2), (state, ))
            value_26 = value_25()
            value_27 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_24, "catch", 1.0, value_26, True)
            value_28 = local_t2p_l197_205f8a75d2_18
            def value_29():
                def invoke(argument0, argument1):
                    return unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_29()
                return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995), (state, ))
            value_30 = value_29()
            value_31 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_28, "finally", 1.0, value_30, True)
            value_32 = local_t2p_l196_c7afb23433_8
            def value_33():
                def invoke(argument0, argument1):
                    return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_33()
                return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070), (state, ))
            value_34 = value_33()
            value_35 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_32, "resolve", 1.0, value_34, True)
            value_36 = local_t2p_l196_c7afb23433_8
            def value_37():
                def invoke(argument0, argument1):
                    return unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_37()
                return _Function(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1, invoke, clone, state._function_code(unit_b8709d0b44bc.fn_t2p_rt_promise_ts_promiseReject_15045____45d162f9a1), (state, ))
            value_38 = value_37()
            value_39 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_36, "reject", 1.0, value_38, True)
            value_40 = local_t2p_l196_c7afb23433_8
            def value_41():
                def invoke(argument0, argument1):
                    return unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_41()
                return _Function(unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3, invoke, clone, state._function_code(unit_912eeadc70ed.fn_t2p_rt_promise_ts_promiseAll_21625____d8c7d8d9e3), (state, ))
            value_42 = value_41()
            value_43 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_40, "all", 1.0, value_42, True)
            value_44 = local_t2p_l196_c7afb23433_8
            def value_45():
                def invoke(argument0, argument1):
                    return unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_45()
                return _Function(unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3, invoke, clone, state._function_code(unit_8a73b480b428.fn_t2p_rt_promise_ts_promiseRace_21717____fb8ef135a3), (state, ))
            value_46 = value_45()
            value_47 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_44, "race", 1.0, value_46, True)
            value_48 = local_t2p_l196_c7afb23433_8
            def value_49():
                def invoke(argument0, argument1):
                    return unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_49()
                return _Function(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245, invoke, clone, state._function_code(unit_314b80af8b0c.fn_t2p_rt_promise_ts_promiseAllSettled_2181_ee54c06245), (state, ))
            value_50 = value_49()
            value_51 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_48, "allSettled", 1.0, value_50, True)
            value_52 = local_t2p_l196_c7afb23433_8
            def value_53():
                def invoke(argument0, argument1):
                    return unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_53()
                return _Function(unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce, invoke, clone, state._function_code(unit_14232b3dff1b.fn_t2p_rt_promise_ts_promiseAny_21909____4c8aab13ce), (state, ))
            value_54 = value_53()
            value_55 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_52, "any", 1.0, value_54, True)
            value_56 = local_t2p_l196_c7afb23433_8
            def value_57():
                def invoke(argument0, argument1):
                    return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_57()
                return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_promiseWithResolvers_1_0f324dd786), (state, ))
            value_58 = value_57()
            value_59 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_56, "withResolvers", 0.0, value_58, True)
            value_60 = local_t2p_l196_c7afb23433_8
            def value_61():
                def invoke(argument0, argument1):
                    return unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_61()
                return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_promiseTry_15839____35a6ca381c), (state, ))
            value_62 = value_61()
            value_63 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, value_60, "try", 1.0, value_62, True)
            value_64 = local_t2p_l196_c7afb23433_8
            value_65 = value_64.tag
            value_66 = value_65 == 7
            if value_66:
                value_67 = local_t2p_l196_c7afb23433_8
                if value_67.tag != 7:
                    raise PortableFault(1, None)
                value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
                value_69 = local_t2p_l197_205f8a75d2_18
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_68, "prototype", value_69, False, False, False, True)
                value_71 = local_t2p_l196_c7afb23433_8
                if value_71.tag != 7:
                    raise PortableFault(1, None)
                value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
                value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_72, "Promise", True)
            else:
                pass
            value_74 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71
            value_74 = value_74._value if not value_74._state else value_74.get()
            value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_74, "Promise.prototype", True)
            value_76 = state.global_t2p_rt_promise_ts_promisePrototype_1557__efed475d71
            value_76 = value_76._value if not value_76._state else value_76.get()
            value_77 = _Cell(value_76)
            value_78 = _Vector([value_77], 1)
            local_t2p_l198_da5bf2b888_78 = _Cell(value_78)
            value_80 = local_t2p_l198_da5bf2b888_78
            value_81 = value_80
            local_t2p_l199_7c77063e68_81 = value_81
            value_83 = local_t2p_l196_c7afb23433_8
            value_84 = value_83.tag
            value_85 = value_84 == 7
            if value_85:
                value_86 = local_t2p_l199_7c77063e68_81
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = local_t2p_l196_c7afb23433_8
                if value_88.tag != 7:
                    raise PortableFault(1, None)
                value_89 = (value_88._payload[0] if type(value_88._payload) is tuple else value_88._payload[0].get())
                value_90 = value_87.capacity
                try:
                    value_87.cells.append(_Cell(value_89))
                    value_91 = len(value_87.cells)
                    value_87.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                    if value_87.capacity != value_90:
                        value_87.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
            local_t2p_l200_41909c15b8_91 = 0.0
            while True:
                value_93 = local_t2p_l200_41909c15b8_91
                value_94 = local_t2p_l199_7c77063e68_81
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = len(value_95.cells)
                value_97 = int(value_96) & ((1 << 64) - 1)
                value_98 = float(value_97)
                value_99 = value_93 < value_98
                value_100 = value_99
                if not value_100:
                    break
                try:
                    local_t2p_l201_6cec617665_100 = 0.0
                    while True:
                        value_102 = local_t2p_l201_6cec617665_100
                        value_103 = local_t2p_l199_7c77063e68_81
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_105 = local_t2p_l200_41909c15b8_91
                        value_106 = value_105
                        if math.isnan(value_106):
                            value_106 = 0
                        elif math.isinf(value_106):
                            value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                        else:
                            value_106 = int(value_106)
                        value_107 = int(value_106) & ((1 << 64) - 1)
                        if value_107 < 0 or value_107 >= len(value_104.cells):
                            raise PortableFault(1, None)
                        value_108 = value_104.cells[value_107]
                        value_108 = value_108._value if not value_108._state else value_108.get()
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108._value if not value_108._state else value_108.get()
                        value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110._value if not value_110._state else value_110.get()
                        value_112 = len(value_111.cells)
                        value_113 = int(value_112) & ((1 << 64) - 1)
                        value_114 = float(value_113)
                        value_115 = value_102 < value_114
                        value_116 = value_115
                        if not value_116:
                            break
                        try:
                            value_117 = local_t2p_l199_7c77063e68_81
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_119 = local_t2p_l200_41909c15b8_91
                            value_120 = value_119
                            if math.isnan(value_120):
                                value_120 = 0
                            elif math.isinf(value_120):
                                value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                            else:
                                value_120 = int(value_120)
                            value_121 = int(value_120) & ((1 << 64) - 1)
                            if value_121 < 0 or value_121 >= len(value_118.cells):
                                raise PortableFault(1, None)
                            value_122 = value_118.cells[value_121]
                            value_122 = value_122._value if not value_122._state else value_122.get()
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122._value if not value_122._state else value_122.get()
                            value_124 = (value_123._fields[3].get() if value_123._addressed & (1 << 3) else value_123._fields[3])
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124._value if not value_124._state else value_124.get()
                            value_126 = local_t2p_l201_6cec617665_100
                            value_127 = value_126
                            if math.isnan(value_127):
                                value_127 = 0
                            elif math.isinf(value_127):
                                value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                            else:
                                value_127 = int(value_127)
                            value_128 = int(value_127) & ((1 << 64) - 1)
                            if value_128 < 0 or value_128 >= len(value_125.cells):
                                raise PortableFault(1, None)
                            value_129 = value_125.cells[value_128]
                            value_129 = value_129._value if not value_129._state else value_129.get()
                            local_t2p_l202_29620d5fd4_129 = value_129
                            value_131 = state.global_t2p_rt_promise_ts_hostPromiseProperties__bf486b6804
                            value_131 = value_131._value if not value_131._state else value_131.get()
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131._value if not value_131._state else value_131.get()
                            def value_133():
                                nonlocal local_t2p_l200_41909c15b8_91, local_t2p_l201_6cec617665_100
                                value_134 = local_t2p_l199_7c77063e68_81
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134._value if not value_134._state else value_134.get()
                                value_136 = local_t2p_l200_41909c15b8_91
                                value_137 = value_136
                                if math.isnan(value_137):
                                    value_137 = 0
                                elif math.isinf(value_137):
                                    value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                else:
                                    value_137 = int(value_137)
                                value_138 = int(value_137) & ((1 << 64) - 1)
                                if value_138 < 0 or value_138 >= len(value_135.cells):
                                    raise PortableFault(1, None)
                                value_139 = value_135.cells[value_138]
                                value_139 = value_139._value if not value_139._state else value_139.get()
                                value_140 = local_t2p_l202_29620d5fd4_129
                                if value_140 is None:
                                    raise PortableFault(1, None)
                                value_141 = value_140._value if not value_140._state else value_140.get()
                                value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                value_143 = local_t2p_l202_29620d5fd4_129
                                if value_143 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_143._value if not value_143._state else value_143.get()
                                value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                                value_146 = local_t2p_l202_29620d5fd4_129
                                if value_146 is None:
                                    raise PortableFault(1, None)
                                value_147 = value_146._value if not value_146._state else value_146.get()
                                value_148 = (value_147._fields[2].get() if value_147._addressed & (1 << 2) else value_147._fields[2])
                                value_149 = local_t2p_l202_29620d5fd4_129
                                if value_149 is None:
                                    raise PortableFault(1, None)
                                value_150 = value_149._value if not value_149._state else value_149.get()
                                value_151 = (value_150._fields[3].get() if value_150._addressed & (1 << 3) else value_150._fields[3])
                                value_152 = local_t2p_l202_29620d5fd4_129
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152._value if not value_152._state else value_152.get()
                                value_154 = (value_153._fields[4].get() if value_153._addressed & (1 << 4) else value_153._fields[4])
                                value_155 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_HostPromiseProperty_12_fe2fba547a(value_139, value_142, value_145, value_148, value_151, value_154)
                                local_t2p_l203_4e0e49947a_155 = _Cell(value_155)
                                value_157 = local_t2p_l203_4e0e49947a_155
                                value_158 = value_157
                                return value_158
                            value_159 = value_133()
                            value_160 = value_132.capacity
                            try:
                                value_132.cells.append(_Cell(value_159))
                                value_161 = len(value_132.cells)
                                value_132.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                                if value_132.capacity != value_160:
                                    value_132.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_162 = local_t2p_l201_6cec617665_100
                            value_163 = value_162 + 1.0
                            local_t2p_l201_6cec617665_100 = value_163
                        except _Continue:
                            continue
                        except _Break:
                            break
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_164 = local_t2p_l200_41909c15b8_91
                    value_165 = value_164 + 1.0
                    local_t2p_l200_41909c15b8_91 = value_165
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_166 = state.global_t2p_rt_promise_ts_promiseConstructor_122_bcefee016c
        value_166 = value_166._value if not value_166._state else value_166.get()
        return value_166
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f = False
def fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f(state, local_t2p_l204_5d2babe075_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
    global _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f = True
    try:
        value_2 = local_t2p_l204_5d2babe075_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l204_5d2babe075_0
            value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "name", True)
            local_t2p_l205_1523613f66_6 = value_6
            value_8 = local_t2p_l204_5d2babe075_0
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "message", True)
            local_t2p_l206_5d7f623191_9 = value_9
            value_11 = local_t2p_l205_1523613f66_6
            value_12 = value_11.tag
            value_13 = value_12 == 4
            if value_13:
                value_15 = local_t2p_l205_1523613f66_6
                if value_15.tag != 4:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                value_14 = value_16
            else:
                value_14 = "object"
            value_17 = value_14 + ": "
            value_18 = local_t2p_l206_5d7f623191_9
            value_19 = value_18.tag
            value_20 = value_19 == 4
            if value_20:
                value_22 = local_t2p_l206_5d7f623191_9
                if value_22.tag != 4:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                value_21 = value_23
            else:
                value_21 = ""
            value_24 = value_17 + value_21
            return value_24
        else:
            pass
        value_25 = local_t2p_l204_5d2babe075_0
        value_26 = value_25.tag
        value_27 = value_26 == 4
        if value_27:
            value_28 = local_t2p_l204_5d2babe075_0
            if value_28.tag != 4:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            return value_29
        else:
            pass
        value_30 = local_t2p_l204_5d2babe075_0
        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_30, True)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
