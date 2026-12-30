# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a = False
def fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a(state, local_t2p_l18_8601e4b9fd_0, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    global _linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a, unit_13172fe69da3, unit_232313f05355, unit_65cf4c55b078
    if not _linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        _linked_fn_t2p_rt_promise_ts_resolvingFunctions_353_fb9a10758a = True
    try:
        value_2 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(False)
        local_t2p_l19_4c1a73dcb3_2 = _Cell(value_2)
        value_4 = local_t2p_l19_4c1a73dcb3_2
        value_5 = value_4
        local_t2p_l20_414de710bd_5 = value_5
        value_7 = local_t2p_l18_8601e4b9fd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l20_414de710bd_5
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_11(value_14, value_16)
            return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_17, True)
        local_t2p_l21_5df930dc86_18 = value_18
        value_20 = local_t2p_l18_8601e4b9fd_0
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l20_414de710bd_5
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                value_28 = capture1._value if not capture1._state else capture1.get()
                value_29 = _Cell(value_28)
                return value_24(value_27, value_29)
            return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c), (state, capture0, capture1,))
        value_30 = value_24(value_21, value_23)
        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_30, True)
        local_t2p_l22_ac72df1520_31 = value_31
        value_33 = local_t2p_l18_8601e4b9fd_0
        value_34 = local_t2p_l21_5df930dc86_18
        value_35 = local_t2p_l22_ac72df1520_31
        value_36 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_PromiseCapability_1066_a643c7a453(value_33, value_34, value_35)
        local_t2p_l23_70c7383ef8_36 = _Cell(value_36)
        value_38 = local_t2p_l23_70c7383ef8_36
        value_39 = value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07 = False
def fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1):
    "Generated function: fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07"
    global _linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_promise_ts_promiseCall_6222____c6e679fb07 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise constructor cannot be invoked without 'new'", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc = False
def fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l84_b80febd6a6_2 = local_t2p_l84_b80febd6a6_2._value if not local_t2p_l84_b80febd6a6_2._state else local_t2p_l84_b80febd6a6_2.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc, unit_10a897eda7c4, unit_1939b7e81368, unit_83e9fd0f714b
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        _linked_fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc = True
    try:
        value_4 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_jsPromiseGlobal_22266__3f7047cb19(state)
        value_5 = local_t2p_l82_620cd159b2_0
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_6], 1)
        local_t2p_l85_d19e62c43f_7 = _Cell(value_7)
        value_9 = local_t2p_l85_d19e62c43f_7
        value_10 = value_9
        value_11 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_4, value_10, True)
        local_t2p_l86_e42fdd540d_11 = value_11
        value_13 = local_t2p_l86_e42fdd540d_11
        value_14 = local_t2p_l83_8862fa430a_1
        value_15 = local_t2p_l84_b80febd6a6_2
        value_16 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_13, value_14, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995 = False
def fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
    global _linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995, unit_13172fe69da3, unit_232313f05355, unit_51fda80c043a, unit_83e9fd0f714b, unit_894a00b7c76c, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995 = True
    try:
        value_3 = local_t2p_l105_94afa48e74_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise.prototype.finally called on non-object", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l105_94afa48e74_0
        value_8 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_speciesConstructor_942_0ce0b3d72a(state, value_7, True)
        local_t2p_l107_4e12ac27c8_8 = value_8
        value_10 = local_t2p_l106_ce297db04e_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l108_d9cd7b3475_11 = value_11
        value_13 = local_t2p_l108_d9cd7b3475_11
        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_13, True)
        value_15 = not (value_14)
        if value_15:
            value_16 = local_t2p_l105_94afa48e74_0
            value_17 = local_t2p_l108_d9cd7b3475_11
            value_18 = _Cell(value_17)
            value_19 = local_t2p_l108_d9cd7b3475_11
            value_20 = _Cell(value_19)
            value_21 = _Vector([value_18, value_20], 2)
            local_t2p_l109_9cb708f1bd_21 = _Cell(value_21)
            value_23 = local_t2p_l109_9cb708f1bd_21
            value_24 = value_23
            value_25 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_16, "then", value_24, True)
            return value_25
        else:
            pass
        value_26 = local_t2p_l107_4e12ac27c8_8
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l108_d9cd7b3475_11
        value_29 = _Cell(value_28)
        def value_30(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                return value_30(value_33, value_36)
            return _Function(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3, invoke, clone, state._function_code(unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3), (state, capture0, capture1,))
        value_37 = value_30(value_27, value_29)
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_37, True)
        local_t2p_l110_ea352cdc7a_38 = value_38
        value_40 = local_t2p_l107_4e12ac27c8_8
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l108_d9cd7b3475_11
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                value_50 = _Cell(value_49)
                return value_44(value_47, value_50)
            return _Function(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e, invoke, clone, state._function_code(unit_83e9fd0f714b.fn_t2p_rt_promise_ts_t2p_static_fn_14116____f39354cc2e), (state, capture0, capture1,))
        value_51 = value_44(value_41, value_43)
        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_51, True)
        local_t2p_l111_90fcc95819_52 = value_52
        value_54 = local_t2p_l105_94afa48e74_0
        value_55 = local_t2p_l110_ea352cdc7a_38
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l111_90fcc95819_52
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_56, value_58], 2)
        local_t2p_l112_d2555c70f0_59 = _Cell(value_59)
        value_61 = local_t2p_l112_d2555c70f0_59
        value_62 = value_61
        value_63 = unit_13172fe69da3.fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_54, "then", value_62, True)
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0 = False
def fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0"
    if not _by_value:
        local_t2p_l192_b4c235048b_0 = local_t2p_l192_b4c235048b_0._value if not local_t2p_l192_b4c235048b_0._state else local_t2p_l192_b4c235048b_0.get()
        local_t2p_l193_447a231ebb_1 = local_t2p_l193_447a231ebb_1._value if not local_t2p_l193_447a231ebb_1._state else local_t2p_l193_447a231ebb_1.get()
        local_t2p_l194_cfeac37c04_2 = local_t2p_l194_cfeac37c04_2._value if not local_t2p_l194_cfeac37c04_2._state else local_t2p_l194_cfeac37c04_2.get()
        local_t2p_l195_c327a541d6_3 = local_t2p_l195_c327a541d6_3._value if not local_t2p_l195_c327a541d6_3._state else local_t2p_l195_c327a541d6_3.get()
    global _linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_promise_ts_installMethod_22002____70054dadb0 = True
    try:
        value_5 = local_t2p_l192_b4c235048b_0
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_8 = local_t2p_l192_b4c235048b_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            value_10 = local_t2p_l193_447a231ebb_1
            value_11 = local_t2p_l193_447a231ebb_1
            value_12 = local_t2p_l194_cfeac37c04_2
            value_13 = local_t2p_l195_c327a541d6_3
            value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_11, value_12, value_13, True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_9, value_10, value_14, False, True, True, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
    _leaf_result = None
    value_4 = local_t2p_l263_8a9df07565_0
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150 = False
def fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150, unit_13172fe69da3
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_2 as unit_13172fe69da3
        _linked_fn_t2p_rt_promise_ts_t2p_top_24917_done___i_78f4588150 = True
    try:
        value_1 = unit_13172fe69da3.fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
