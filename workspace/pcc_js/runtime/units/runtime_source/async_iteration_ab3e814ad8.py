# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = _Vector([], 0)
        local_t2p_l2_2f5406a576_5 = _Cell(value_5)
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7
        value_9 = fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_3, value_4, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f = False
def fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
        local_t2p_l5_b0cb50bf84_2 = local_t2p_l5_b0cb50bf84_2._value if not local_t2p_l5_b0cb50bf84_2._state else local_t2p_l5_b0cb50bf84_2.get()
    global _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f = True
    try:
        value_4 = local_t2p_l3_4724bf89c3_0
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l3_4724bf89c3_0
            value_7 = local_t2p_l4_683efe3e44_1
            value_8 = local_t2p_l5_b0cb50bf84_2
            value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_7, value_8, True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l3_4724bf89c3_0
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
        local_t2p_l6_67104717c4_11 = value_11
        value_13 = local_t2p_l3_4724bf89c3_0
        value_14 = value_13.tag
        value_15 = value_14 == 3
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l3_4724bf89c3_0
            value_18 = value_17.tag
            value_19 = value_18 == 2
            value_16 = value_19
        value_20 = value_16
        if not value_16:
            value_21 = local_t2p_l3_4724bf89c3_0
            value_22 = value_21.tag
            value_23 = value_22 == 1
            value_20 = value_23
        if value_20:
            value_24 = local_t2p_l6_67104717c4_11
            value_25 = local_t2p_l3_4724bf89c3_0
            value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_25, True)
            value_27 = " " + value_26
            value_28 = value_24 + value_27
            local_t2p_l6_67104717c4_11 = value_28
        else:
            pass
        value_29 = local_t2p_l3_4724bf89c3_0
        value_30 = value_29.tag
        value_31 = value_30 == 4
        if value_31:
            value_32 = local_t2p_l6_67104717c4_11
            value_33 = local_t2p_l3_4724bf89c3_0
            if value_33.tag != 4:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            value_35 = " \"" + value_34
            value_36 = value_35 + "\""
            value_37 = value_32 + value_36
            local_t2p_l6_67104717c4_11 = value_37
        else:
            pass
        value_38 = local_t2p_l6_67104717c4_11
        value_39 = value_38 + " is not a function"
        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39, True)
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797 = False
def fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, local_t2p_l7_cf2c831fd4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797 = True
    try:
        value_2 = None
        try:
            try:
                value_4 = local_t2p_l7_cf2c831fd4_0
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "return", True)
                local_t2p_l8_73d7c64049_5 = value_5
                value_7 = local_t2p_l8_73d7c64049_5
                value_8 = value_7.tag
                value_9 = value_8 != 1
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l8_73d7c64049_5
                    value_12 = value_11.tag
                    value_13 = value_12 != 0
                    value_10 = value_13
                if value_10:
                    value_14 = local_t2p_l8_73d7c64049_5
                    value_15 = local_t2p_l7_cf2c831fd4_0
                    value_16 = fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_14, value_15, True)
                else:
                    pass
            except _Thrown as value_3:
                if value_3.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l9_48b1474cb7_16 = _Cell(value_3.value)
                else:
                    raise
        except BaseException as value_3:
            value_2 = value_3
        if not isinstance(value_2, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_2):
                    pass
            except BaseException as value_3:
                value_2 = value_3
        if value_2 is not None:
            raise value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
        local_t2p_l12_ce5cecb714_2 = local_t2p_l12_ce5cecb714_2._value if not local_t2p_l12_ce5cecb714_2._state else local_t2p_l12_ce5cecb714_2.get()
    try:
        value_4 = local_t2p_l10_bfb1783f2d_0
        value_5 = local_t2p_l11_3de17e38ad_1
        value_6 = local_t2p_l12_ce5cecb714_2
        if value_6:
            value_7 = "return"
        else:
            value_7 = "next"
        value_8 = _Vector([], 0)
        local_t2p_l13_7c5e0b83ce_8 = _Cell(value_8)
        value_10 = local_t2p_l13_7c5e0b83ce_8
        value_11 = value_10
        value_12 = fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, value_4, value_5, value_7, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0 = False
def fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
        local_t2p_l16_0ee134e0ea_2 = local_t2p_l16_0ee134e0ea_2._value if not local_t2p_l16_0ee134e0ea_2._state else local_t2p_l16_0ee134e0ea_2.get()
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
    global _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0, unit_232313f05355, unit_276a81d31fb4, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_iteration_ts_syncIteratorRe_b96b5f0cc0 = True
    try:
        value_5 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l18_8601e4b9fd_5 = value_5
        local_t2p_l19_4c1a73dcb3_6 = _Cell(False)
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l15_c11a0aeb31_1
                local_t2p_l20_414de710bd_10 = _Cell(value_10)
                value_12 = local_t2p_l16_0ee134e0ea_2
                value_13 = value_12 != "next"
                if value_13:
                    value_14 = local_t2p_l14_1e0578a88a_0
                    value_15 = local_t2p_l16_0ee134e0ea_2
                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15, True)
                    local_t2p_l20_414de710bd_10._value = value_16
                    local_t2p_l20_414de710bd_10._state = 0
                    value_17 = local_t2p_l20_414de710bd_10._value if not local_t2p_l20_414de710bd_10._state else local_t2p_l20_414de710bd_10.get()
                    value_18 = value_17.tag
                    value_19 = value_18 == 0
                    value_20 = value_19
                    if not value_19:
                        value_21 = local_t2p_l20_414de710bd_10._value if not local_t2p_l20_414de710bd_10._state else local_t2p_l20_414de710bd_10.get()
                        value_22 = value_21.tag
                        value_23 = value_22 == 1
                        value_20 = value_23
                    if value_20:
                        def value_24():
                            nonlocal local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3
                            value_25 = local_t2p_l16_0ee134e0ea_2
                            value_26 = value_25 == "throw"
                            if value_26:
                                value_27 = local_t2p_l14_1e0578a88a_0
                                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "return", True)
                                local_t2p_l21_5df930dc86_28 = value_28
                                value_30 = local_t2p_l21_5df930dc86_28
                                value_31 = value_30.tag
                                value_32 = value_31 != 0
                                value_33 = value_32
                                if value_32:
                                    value_34 = local_t2p_l21_5df930dc86_28
                                    value_35 = value_34.tag
                                    value_36 = value_35 != 1
                                    value_33 = value_36
                                if value_33:
                                    value_37 = local_t2p_l21_5df930dc86_28
                                    value_38 = local_t2p_l14_1e0578a88a_0
                                    value_39 = fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_37, value_38, True)
                                    local_t2p_l22_ac72df1520_39 = value_39
                                    value_41 = local_t2p_l22_ac72df1520_39
                                    value_42 = value_41.tag
                                    value_43 = value_42 != 7
                                    if value_43:
                                        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "return called on non-object", True)
                                    else:
                                        pass
                                else:
                                    pass
                                value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "The iterator does not provide a 'throw' method.", True)
                            else:
                                value_46 = local_t2p_l18_8601e4b9fd_5
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46._value if not value_46._state else value_46.get()
                                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_50 = local_t2p_l17_abcbcd630c_3
                                value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_50, 0.0, True)
                                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_51, True, True)
                                value_53 = _Cell(value_52)
                                value_54 = _Vector([value_53], 1)
                                local_t2p_l23_70c7383ef8_54 = _Cell(value_54)
                                value_56 = local_t2p_l23_70c7383ef8_54
                                value_57 = value_56
                                value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_48, value_49, value_57, True)
                            value_59 = local_t2p_l18_8601e4b9fd_5
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59._value if not value_59._state else value_59.get()
                            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                            raise _Return(value_61)
                        value_24()
                    else:
                        pass
                else:
                    pass
                value_62 = local_t2p_l16_0ee134e0ea_2
                value_63 = value_62 != "return"
                local_t2p_l19_4c1a73dcb3_6._value = value_63
                local_t2p_l19_4c1a73dcb3_6._state = 0
                value_64 = local_t2p_l20_414de710bd_10._value if not local_t2p_l20_414de710bd_10._state else local_t2p_l20_414de710bd_10.get()
                value_65 = local_t2p_l14_1e0578a88a_0
                value_66 = local_t2p_l17_abcbcd630c_3
                value_67 = fn_t2p_rt_async_iteration_ts_callIteratorWi_9d52918d8f(state, value_64, value_65, value_66, True)
                local_t2p_l24_80c640f929_67 = value_67
                value_69 = local_t2p_l24_80c640f929_67
                value_70 = value_69.tag
                value_71 = value_70 != 7
                if value_71:
                    value_72 = local_t2p_l24_80c640f929_67
                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_72, True)
                    value_74 = "Iterator result " + value_73
                    value_75 = value_74 + " is not an object"
                    value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_75, True)
                else:
                    pass
                value_77 = local_t2p_l24_80c640f929_67
                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "done", True)
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_78, True)
                local_t2p_l25_e68f9c066f_79 = value_79
                value_81 = local_t2p_l25_e68f9c066f_79
                if value_81:
                    local_t2p_l19_4c1a73dcb3_6._value = False
                    local_t2p_l19_4c1a73dcb3_6._state = 0
                else:
                    pass
                value_82 = local_t2p_l24_80c640f929_67
                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "value", True)
                local_t2p_l26_3953cfda15_83 = value_83
                value_85 = local_t2p_l18_8601e4b9fd_5
                value_86 = _Cell(value_85)
                value_87 = local_t2p_l25_e68f9c066f_79
                value_88 = _Cell(value_87)
                def value_89(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_90 = capture0._value if not capture0._state else capture0.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture1._value if not capture1._state else capture1.get()
                        value_93 = _Cell(value_92)
                        return value_89(value_91, value_93)
                    return _Function(fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c, invoke, clone, state._function_code(fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c), (state, capture0, capture1,))
                value_94 = value_89(value_86, value_88)
                value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_94, True)
                local_t2p_l27_bbe1d21ecf_95 = value_95
                value_97 = local_t2p_l14_1e0578a88a_0
                value_98 = _Cell(value_97)
                value_99 = local_t2p_l18_8601e4b9fd_5
                value_100 = _Cell(value_99)
                value_101 = local_t2p_l19_4c1a73dcb3_6
                value_102 = _Cell(value_101)
                def value_103(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_104 = capture0._value if not capture0._state else capture0.get()
                        value_105 = _storage._copy_e18b50ad06c684(value_104, True)
                        value_106 = _Cell(value_105)
                        value_107 = capture1._value if not capture1._state else capture1.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture2._value if not capture2._state else capture2.get()
                        value_110 = _Cell(value_109)
                        return value_103(value_106, value_108, value_110)
                    return _Function(fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45, invoke, clone, state._function_code(fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45), (state, capture0, capture1, capture2,))
                value_111 = value_103(value_98, value_100, value_102)
                value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_111, True)
                local_t2p_l28_fa5f01525c_112 = value_112
                value_114 = local_t2p_l26_3953cfda15_83
                value_115 = local_t2p_l27_bbe1d21ecf_95
                value_116 = local_t2p_l28_fa5f01525c_112
                value_117 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_114, value_115, value_116, True)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l29_4c5d1997b2_117 = _Cell(value_9.value)
                    value_119 = local_t2p_l19_4c1a73dcb3_6._value if not local_t2p_l19_4c1a73dcb3_6._state else local_t2p_l19_4c1a73dcb3_6.get()
                    if value_119:
                        def value_120():
                            nonlocal local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3
                            value_121 = local_t2p_l14_1e0578a88a_0
                            value_122 = fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, value_121, True)
                        value_120()
                    else:
                        pass
                    value_123 = local_t2p_l18_8601e4b9fd_5
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123._value if not value_123._state else value_123.get()
                    value_125 = (value_124._fields[2].get() if value_124._addressed & (1 << 2) else value_124._fields[2])
                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_127 = local_t2p_l29_4c5d1997b2_117._value if not local_t2p_l29_4c5d1997b2_117._state else local_t2p_l29_4c5d1997b2_117.get()
                    value_128 = _Cell(value_127)
                    value_129 = _Vector([value_128], 1)
                    local_t2p_l30_f4b3324412_129 = _Cell(value_129)
                    value_131 = local_t2p_l30_f4b3324412_129
                    value_132 = value_131
                    value_133 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_125, value_126, value_132, True)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        value_134 = local_t2p_l18_8601e4b9fd_5
        if value_134 is None:
            raise PortableFault(1, None)
        value_135 = value_134._value if not value_134._state else value_134.get()
        value_136 = (value_135._fields[0].get() if value_135._addressed & (1 << 0) else value_135._fields[0])
        raise _Return(value_136)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c = False
def fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l34_ff37ecc8ca_3 = local_t2p_l34_ff37ecc8ca_3._value if not local_t2p_l34_ff37ecc8ca_3._state else local_t2p_l34_ff37ecc8ca_3.get()
    global _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c, unit_51fda80c043a, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__c65e46d76c = True
    try:
        value_5 = local_t2p_l31_c45a39a612_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l34_ff37ecc8ca_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        value_11 = local_t2p_l32_adacdc6612_1
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_10, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l35_b2aa569bbd_14 = _Cell(value_14)
        value_16 = local_t2p_l35_b2aa569bbd_14
        value_17 = value_16
        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_8, value_17, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45 = False
def fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, _by_value=False):
    "Generated function: fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l40_8779ef86a9_4 = local_t2p_l40_8779ef86a9_4._value if not local_t2p_l40_8779ef86a9_4._state else local_t2p_l40_8779ef86a9_4.get()
    global _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_iteration_ts_t2p_static_fn__2eebc85a45 = True
    try:
        value_6 = local_t2p_l38_1ba6fabe56_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        if value_7:
            value_8 = local_t2p_l36_817f2a98e4_0
            value_9 = fn_t2p_rt_async_iteration_ts_closeAfterFail_7d68cec797(state, value_8, True)
        else:
            pass
        value_10 = local_t2p_l37_91a9f6584d_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l40_8779ef86a9_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l41_2e65edf862_17 = _Cell(value_17)
        value_19 = local_t2p_l41_2e65edf862_17
        value_20 = value_19
        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_13, value_20, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
