# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af = False
def fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af(state):
    "Generated function: fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af"
    global _linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af = True
    _leaf_result = None
    value_1 = state.global_t2p_rt_core_ts_executionScope_2295____c13518979b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34 = False
def fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, local_t2p_l27_bbe1d21ecf_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
    global _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34 = True
    try:
        value_2 = state.global_t2p_rt_core_ts_executionScope_2295____c13518979b
        value_2 = value_2._value if not value_2._state else value_2.get()
        local_t2p_l28_fa5f01525c_2 = value_2
        value_4 = local_t2p_l27_bbe1d21ecf_0
        state.global_t2p_rt_core_ts_executionScope_2295____c13518979b.value = value_4
        value_5 = local_t2p_l28_fa5f01525c_2
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2 = False
def fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
    global _linked_fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2 = True
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l36_817f2a98e4_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l37_91a9f6584d_1
        if value_3 is not None:
            raise value_3
        value_4._cell(3).value = value_8
        value_9 = None
        try:
            value_11 = local_t2p_l36_817f2a98e4_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0
        if value_9 is not None:
            raise value_9
        value_10._cell(4).value = value_14
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3"
    if not _by_value:
        local_t2p_l150_e87f8ce08f_0 = local_t2p_l150_e87f8ce08f_0._value if not local_t2p_l150_e87f8ce08f_0._state else local_t2p_l150_e87f8ce08f_0.get()
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
    try:
        value_3 = local_t2p_l150_e87f8ce08f_0
        value_4 = value_3.tag
        value_5 = value_4 == 6
        if value_5:
            value_6 = local_t2p_l150_e87f8ce08f_0
            if value_6.tag != 6:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            return value_9
        else:
            pass
        value_10 = local_t2p_l150_e87f8ce08f_0
        value_11 = value_10.tag
        value_12 = value_11 != 4
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l150_e87f8ce08f_0
            if value_14.tag != 4:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = value_15 == ""
            value_13 = value_16
        if value_13:
            return 0.0
        else:
            pass
        value_17 = local_t2p_l151_9fc4f6207a_1
        value_18 = value_17 <= 64.0
        if value_18:
            value_19 = local_t2p_l150_e87f8ce08f_0
            if value_19.tag != 4:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_21 = len(value_20)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            return value_23
        else:
            pass
        value_24 = local_t2p_l150_e87f8ce08f_0
        if value_24.tag != 4:
            raise PortableFault(1, None)
        value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
        value_26 = value_25.encode('utf-16-le')
        def value_27(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_28 = value_27(value_26)
        local_t2p_l152_3241db987f_28 = _Cell(value_28)
        value_30 = local_t2p_l152_3241db987f_28
        value_31 = value_30
        local_t2p_l153_32630c5be0_31 = value_31
        value_33 = local_t2p_l153_32630c5be0_31
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = len(value_34.cells)
        value_36 = int(value_35) & ((1 << 64) - 1)
        value_37 = float(value_36)
        local_t2p_l154_d6377fcd0c_37 = value_37
        value_39 = local_t2p_l154_d6377fcd0c_37
        value_40 = value_39 * 31.0
        value_41 = local_t2p_l153_32630c5be0_31
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = 0.0
        if math.isnan(value_43):
            value_43 = 0
        elif math.isinf(value_43):
            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
        else:
            value_43 = int(value_43)
        value_44 = int(value_43) & ((1 << 64) - 1)
        if value_44 < 0 or value_44 >= len(value_42.cells):
            raise PortableFault(1, None)
        value_45 = value_42.cells[value_44]
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = value_40 + value_45
        value_47 = value_46 * 31.0
        value_48 = local_t2p_l153_32630c5be0_31
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = local_t2p_l154_d6377fcd0c_37
        value_51 = local_t2p_l154_d6377fcd0c_37
        if 2.0 == 0.0:
            value_52 = float('nan')
        else:
            try:
                value_52 = math.fmod(value_51, 2.0)
            except ValueError:
                value_52 = float('nan')
        value_53 = value_50 - value_52
        if 2.0 == 0.0:
            value_54 = float('nan') if value_53 == 0.0 or math.isnan(value_53) else math.copysign(float('inf'), value_53 * math.copysign(1.0, 2.0))
        else:
            value_54 = value_53 / 2.0
        value_55 = value_54
        if math.isnan(value_55):
            value_55 = 0
        elif math.isinf(value_55):
            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
        else:
            value_55 = int(value_55)
        value_56 = int(value_55) & ((1 << 64) - 1)
        if value_56 < 0 or value_56 >= len(value_49.cells):
            raise PortableFault(1, None)
        value_57 = value_49.cells[value_56]
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = value_47 + value_57
        value_59 = value_58 * 31.0
        value_60 = local_t2p_l153_32630c5be0_31
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = local_t2p_l154_d6377fcd0c_37
        value_63 = value_62 - 1.0
        value_64 = value_63
        if math.isnan(value_64):
            value_64 = 0
        elif math.isinf(value_64):
            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
        else:
            value_64 = int(value_64)
        value_65 = int(value_64) & ((1 << 64) - 1)
        if value_65 < 0 or value_65 >= len(value_61.cells):
            raise PortableFault(1, None)
        value_66 = value_61.cells[value_65]
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = value_59 + value_66
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78 = False
def fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, local_t2p_l439_3c123da189_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78"
    if not _by_value:
        local_t2p_l437_889804e607_0 = local_t2p_l437_889804e607_0._value if not local_t2p_l437_889804e607_0._state else local_t2p_l437_889804e607_0.get()
        local_t2p_l438_aa2616c465_1 = local_t2p_l438_aa2616c465_1._value if not local_t2p_l438_aa2616c465_1._state else local_t2p_l438_aa2616c465_1.get()
        local_t2p_l439_3c123da189_2 = local_t2p_l439_3c123da189_2._value if not local_t2p_l439_3c123da189_2._state else local_t2p_l439_3c123da189_2.get()
    global _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78 = True
    try:
        value_4 = local_t2p_l437_889804e607_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l437_889804e607_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 != 3
            value_7 = value_13
        if value_7:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing array length storage", True)
            return None
        else:
            pass
        value_15 = local_t2p_l437_889804e607_0
        if value_15.tag != 7:
            raise PortableFault(1, None)
        value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
        if value_18.tag != 3:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[2] if type(value_18._payload) is tuple else value_18._payload[2].get())
        local_t2p_l440_8d797c0d3a_19 = value_19
        value_21 = local_t2p_l440_8d797c0d3a_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
        value_24 = not (value_23)
        if value_24:
            value_25 = local_t2p_l439_3c123da189_2
            if value_25:
                value_26 = local_t2p_l437_889804e607_0
                value_27 = "length"
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_26, value_28, True)
            else:
                pass
            return None
        else:
            pass
        value_30 = local_t2p_l438_aa2616c465_1
        value_31 = fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_30, True)
        local_t2p_l441_8510a59661_31 = value_31
        value_33 = local_t2p_l438_aa2616c465_1
        value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_33, True)
        local_t2p_l442_981916214f_34 = value_34
        value_36 = local_t2p_l441_8510a59661_31
        value_37 = local_t2p_l442_981916214f_34
        value_38 = value_36 != value_37
        if value_38:
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_39, "Invalid array length", True)
            value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_40, True)
            return None
        else:
            pass
        value_42 = local_t2p_l440_8d797c0d3a_19
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[4].get() if value_43._addressed & (1 << 4) else value_43._fields[4])
        value_45 = not (value_44)
        value_46 = value_45
        if value_45:
            value_47 = local_t2p_l441_8510a59661_31
            value_48 = local_t2p_l440_8d797c0d3a_19
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
            value_51 = value_47 != value_50
            value_46 = value_51
        if value_46:
            value_52 = local_t2p_l439_3c123da189_2
            if value_52:
                value_53 = local_t2p_l437_889804e607_0
                value_54 = "length"
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_53, value_55, True)
            else:
                pass
            return None
        else:
            pass
        value_57 = local_t2p_l437_889804e607_0
        if value_57.tag != 7:
            raise PortableFault(1, None)
        value_58 = (value_57._payload[0] if type(value_57._payload) is tuple else value_57._payload[0].get())
        value_59 = local_t2p_l441_8510a59661_31
        value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e(state, value_58, value_59, True)
        local_t2p_l443_7cdff1acde_60 = value_60
        value_62 = local_t2p_l443_7cdff1acde_60
        value_63 = value_62 >= 0.0
        value_64 = value_63
        if value_63:
            value_65 = local_t2p_l439_3c123da189_2
            value_64 = value_65
        if value_64:
            value_66 = local_t2p_l443_7cdff1acde_60
            local_t2p_l444_0c7325cf67_66 = value_66
            value_68 = local_t2p_l444_0c7325cf67_66
            value_69 = value_68 == 0.0
            if value_69:
                value_70 = "0"
            else:
                value_71 = local_t2p_l444_0c7325cf67_66
                value_72 = _t2p_float_text(value_71, 64, "Decimal")
                value_70 = value_72
            value_73 = value_70
            value_74 = value_73 + "' of [object Array]"
            value_75 = "Cannot delete property '" + value_74
            value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_75, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallDynamicFunctionC_5f3994ea06 = False
def fn_t2p_rt_core_ts_jsInstallDynamicFunctionC_5f3994ea06(state, local_t2p_l570_031a6232cd_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallDynamicFunctionC_5f3994ea06"
    if not _by_value:
        local_t2p_l570_031a6232cd_0 = local_t2p_l570_031a6232cd_0._value if not local_t2p_l570_031a6232cd_0._state else local_t2p_l570_031a6232cd_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallDynamicFunctionC_5f3994ea06, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsInstallDynamicFunctionC_5f3994ea06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsInstallDynamicFunctionC_5f3994ea06 = True
    try:
        value_2 = local_t2p_l570_031a6232cd_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "table", True)
        local_t2p_l571_1d9b267f7c_3 = value_3
        value_5 = local_t2p_l571_1d9b267f7c_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5, True)
        local_t2p_l572_9c6a68fa26_6 = value_6
        local_t2p_l573_faea95a5e7_7 = 0.0
        while True:
            value_9 = local_t2p_l573_faea95a5e7_7
            value_10 = local_t2p_l572_9c6a68fa26_6
            value_11 = value_9 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l571_1d9b267f7c_3
                value_14 = local_t2p_l573_faea95a5e7_7
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_13, value_14, True)
                local_t2p_l574_0796ad2be3_15 = value_15
                value_17 = local_t2p_l574_0796ad2be3_15
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_17, 0.0, True)
                local_t2p_l575_47f4bb310b_18 = value_18
                value_20 = local_t2p_l574_0796ad2be3_15
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_20, 1.0, True)
                local_t2p_l576_40d0b7954d_21 = value_21
                value_23 = local_t2p_l574_0796ad2be3_15
                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_23, 2.0, True)
                local_t2p_l577_ad277bd12b_24 = value_24
                value_26 = local_t2p_l574_0796ad2be3_15
                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_26, 3.0, True)
                local_t2p_l578_3cf192e1e4_27 = value_27
                value_29 = local_t2p_l575_47f4bb310b_18
                value_30 = value_29.tag
                value_31 = value_30 != 4
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l576_40d0b7954d_21
                    value_34 = value_33.tag
                    value_35 = value_34 != 4
                    value_32 = value_35
                value_36 = value_32
                if not value_32:
                    value_37 = local_t2p_l578_3cf192e1e4_27
                    value_38 = value_37.tag
                    value_39 = value_38 != 2
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l577_ad277bd12b_24
                    value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_41, True)
                    value_43 = not (value_42)
                    value_40 = value_43
                if value_40:
                    value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: malformed compiled Function source row", True)
                    return None
                else:
                    pass
                local_t2p_l579_5663c96628_44 = False
                local_t2p_l580_2e3b90f1e5_45 = 0.0
                while True:
                    value_47 = local_t2p_l580_2e3b90f1e5_45
                    value_48 = state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67
                    value_48 = value_48._value if not value_48._state else value_48.get()
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_47 < value_52
                    value_54 = value_53
                    if not value_54:
                        break
                    try:
                        value_55 = state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67
                        value_55 = value_55._value if not value_55._state else value_55.get()
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_57 = local_t2p_l580_2e3b90f1e5_45
                        value_58 = value_57
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        if value_59 < 0 or value_59 >= len(value_56.cells):
                            raise PortableFault(1, None)
                        value_60 = value_56.cells[value_59]
                        value_60 = value_60._value if not value_60._state else value_60.get()
                        local_t2p_l581_a21ccbd132_60 = value_60
                        value_62 = local_t2p_l581_a21ccbd132_60
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                        value_65 = local_t2p_l575_47f4bb310b_18
                        if value_65.tag != 4:
                            raise PortableFault(1, None)
                        value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                        value_67 = value_64 == value_66
                        value_68 = value_67
                        if value_67:
                            value_69 = local_t2p_l581_a21ccbd132_60
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69._value if not value_69._state else value_69.get()
                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                            value_72 = local_t2p_l576_40d0b7954d_21
                            if value_72.tag != 4:
                                raise PortableFault(1, None)
                            value_73 = (value_72._payload[0] if type(value_72._payload) is tuple else value_72._payload[0].get())
                            value_74 = value_71 == value_73
                            value_68 = value_74
                        if value_68:
                            value_75 = local_t2p_l581_a21ccbd132_60
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75._value if not value_75._state else value_75.get()
                            value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                            value_78 = local_t2p_l577_ad277bd12b_24
                            value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_77, value_78, True)
                            value_80 = not (value_79)
                            if value_80:
                                def value_81():
                                    nonlocal local_t2p_l570_031a6232cd_0, local_t2p_l572_9c6a68fa26_6, local_t2p_l573_faea95a5e7_7, local_t2p_l579_5663c96628_44, local_t2p_l580_2e3b90f1e5_45
                                    value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: conflicting compiled Function source", True)
                                value_81()
                            else:
                                pass
                            local_t2p_l579_5663c96628_44 = True
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_83 = local_t2p_l580_2e3b90f1e5_45
                        value_84 = value_83 + 1.0
                        local_t2p_l580_2e3b90f1e5_45 = value_84
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_85 = local_t2p_l579_5663c96628_44
                value_86 = not (value_85)
                if value_86:
                    value_87 = local_t2p_l575_47f4bb310b_18
                    if value_87.tag != 4:
                        raise PortableFault(1, None)
                    value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                    value_89 = local_t2p_l576_40d0b7954d_21
                    if value_89.tag != 4:
                        raise PortableFault(1, None)
                    value_90 = (value_89._payload[0] if type(value_89._payload) is tuple else value_89._payload[0].get())
                    value_91 = local_t2p_l577_ad277bd12b_24
                    value_92 = local_t2p_l578_3cf192e1e4_27
                    if value_92.tag != 2:
                        raise PortableFault(1, None)
                    value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
                    value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CompiledFunctionBody_7496_32cb36be3d(value_88, value_90, value_91, value_93)
                    local_t2p_l582_9d7e92cd4c_94 = _Cell(value_94)
                    value_96 = local_t2p_l582_9d7e92cd4c_94
                    value_97 = value_96
                    local_t2p_l583_86a49d153c_97 = value_97
                    value_99 = state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67
                    value_99 = value_99._value if not value_99._state else value_99.get()
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = local_t2p_l583_86a49d153c_97
                    value_102 = value_100.capacity
                    try:
                        value_100.cells.append(_Cell(value_101))
                        value_103 = len(value_100.cells)
                        value_100.capacity = value_102 if value_103 <= value_102 else max(value_103, max(1, value_102 * 2))
                        if value_100.capacity != value_102:
                            value_100.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_104 = local_t2p_l573_faea95a5e7_7
                value_105 = value_104 + 1.0
                local_t2p_l573_faea95a5e7_7 = value_105
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19 = False
def fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19(state, local_t2p_l587_ef53ba7415_0, local_t2p_l588_bc059e6636_1, local_t2p_l589_4a5b73129b_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19"
    if not _by_value:
        local_t2p_l587_ef53ba7415_0 = local_t2p_l587_ef53ba7415_0._value if not local_t2p_l587_ef53ba7415_0._state else local_t2p_l587_ef53ba7415_0.get()
        local_t2p_l588_bc059e6636_1 = local_t2p_l588_bc059e6636_1._value if not local_t2p_l588_bc059e6636_1._state else local_t2p_l588_bc059e6636_1.get()
        local_t2p_l589_4a5b73129b_2 = local_t2p_l589_4a5b73129b_2._value if not local_t2p_l589_4a5b73129b_2._state else local_t2p_l589_4a5b73129b_2.get()
    global _linked_fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19 = True
    try:
        value_4 = local_t2p_l587_ef53ba7415_0
        value_5 = value_4 != "Function"
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: dynamic function construction needs runtime source compilation", True)
            return value_6
        else:
            pass
        local_t2p_l590_c8a82b8591_6 = ""
        local_t2p_l591_f4ccb114d8_7 = 0.0
        while True:
            value_9 = local_t2p_l591_f4ccb114d8_7
            value_10 = value_9 + 1.0
            value_11 = local_t2p_l589_4a5b73129b_2
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l591_f4ccb114d8_7
                value_19 = value_18 > 0.0
                if value_19:
                    value_20 = local_t2p_l590_c8a82b8591_6
                    value_21 = value_20 + ","
                    local_t2p_l590_c8a82b8591_6 = value_21
                else:
                    pass
                value_22 = local_t2p_l590_c8a82b8591_6
                value_23 = local_t2p_l589_4a5b73129b_2
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l591_f4ccb114d8_7
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_28, True)
                value_30 = value_22 + value_29
                local_t2p_l590_c8a82b8591_6 = value_30
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_31 = local_t2p_l591_f4ccb114d8_7
                value_32 = value_31 + 1.0
                local_t2p_l591_f4ccb114d8_7 = value_32
            except _Continue:
                continue
            except _Break:
                break
        value_33 = local_t2p_l589_4a5b73129b_2
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = len(value_34.cells)
        value_36 = int(value_35) & ((1 << 64) - 1)
        value_37 = float(value_36)
        value_38 = value_37 == 0.0
        if value_38:
            value_39 = ""
        else:
            value_40 = local_t2p_l589_4a5b73129b_2
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = local_t2p_l589_4a5b73129b_2
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = len(value_43.cells)
            value_45 = int(value_44) & ((1 << 64) - 1)
            value_46 = float(value_45)
            value_47 = value_46 - 1.0
            value_48 = value_47
            if math.isnan(value_48):
                value_48 = 0
            elif math.isinf(value_48):
                value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
            else:
                value_48 = int(value_48)
            value_49 = int(value_48) & ((1 << 64) - 1)
            if value_49 < 0 or value_49 >= len(value_41.cells):
                raise PortableFault(1, None)
            value_50 = value_41.cells[value_49]
            value_50 = value_50._value if not value_50._state else value_50.get()
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_50, True)
            value_39 = value_51
        local_t2p_l592_8741627745_51 = value_39
        value_53 = local_t2p_l590_c8a82b8591_6
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097(state, value_53, True)
        local_t2p_l593_49880a0aff_54 = value_54
        value_56 = local_t2p_l592_8741627745_51
        value_57 = value_56.encode('utf-16-le')
        def value_58(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_59 = value_58(value_57)
        local_t2p_l594_2eb9e74e20_59 = _Cell(value_59)
        value_61 = local_t2p_l594_2eb9e74e20_59
        value_62 = value_61
        local_t2p_l595_702cd2a90c_62 = value_62
        value_64 = local_t2p_l593_49880a0aff_54
        value_65 = value_64 < 0.0
        if value_65:
            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: dynamic Function parameters need runtime source compilation", True)
            return value_66
        else:
            pass
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l596_a29b823e1a_67 = _Cell(value_67)
        local_t2p_l597_1c17ea01e4_68 = False
        local_t2p_l598_9c43c683aa_69 = 0.0
        while True:
            value_71 = local_t2p_l598_9c43c683aa_69
            value_72 = state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67
            value_72 = value_72._value if not value_72._state else value_72.get()
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = len(value_73.cells)
            value_75 = int(value_74) & ((1 << 64) - 1)
            value_76 = float(value_75)
            value_77 = value_71 < value_76
            value_78 = value_77
            if not value_78:
                break
            try:
                value_79 = state.global_t2p_rt_core_ts_compiledFunctionBodies_75_b8a1ab4f67
                value_79 = value_79._value if not value_79._state else value_79.get()
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l598_9c43c683aa_69
                value_82 = value_81
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_80.cells):
                    raise PortableFault(1, None)
                value_84 = value_80.cells[value_83]
                value_84 = value_84._value if not value_84._state else value_84.get()
                local_t2p_l599_5709d435a3_84 = value_84
                value_86 = local_t2p_l599_5709d435a3_84
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                value_89 = local_t2p_l590_c8a82b8591_6
                value_90 = value_88 == value_89
                value_91 = value_90
                if value_90:
                    value_92 = local_t2p_l599_5709d435a3_84
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                    value_95 = local_t2p_l592_8741627745_51
                    value_96 = value_94 == value_95
                    value_91 = value_96
                if value_91:
                    value_97 = local_t2p_l599_5709d435a3_84
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
                    local_t2p_l596_a29b823e1a_67._value = value_99
                    local_t2p_l596_a29b823e1a_67._state = 0
                    value_100 = local_t2p_l599_5709d435a3_84
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100._value if not value_100._state else value_100.get()
                    value_102 = (value_101._fields[3].get() if value_101._addressed & (1 << 3) else value_101._fields[3])
                    local_t2p_l597_1c17ea01e4_68 = value_102
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_103 = local_t2p_l598_9c43c683aa_69
                value_104 = value_103 + 1.0
                local_t2p_l598_9c43c683aa_69 = value_104
            except _Continue:
                continue
            except _Break:
                break
        value_105 = local_t2p_l596_a29b823e1a_67._value if not local_t2p_l596_a29b823e1a_67._state else local_t2p_l596_a29b823e1a_67.get()
        value_106 = value_105.tag
        value_107 = value_106 == 0
        value_108 = value_107
        if value_107:
            value_109 = local_t2p_l595_702cd2a90c_62
            if value_109 is None:
                raise PortableFault(1, None)
            value_110 = value_109._value if not value_109._state else value_109.get()
            value_111 = len(value_110.cells)
            value_112 = int(value_111) & ((1 << 64) - 1)
            value_113 = float(value_112)
            value_114 = value_113 != 0.0
            value_108 = value_114
        if value_108:
            value_115 = state.global_t2p_rt_core_ts_scopeCompiler_76515____ff5d822d32
            value_115 = value_115._value if not value_115._state else value_115.get()
            value_116 = local_t2p_l590_c8a82b8591_6
            value_117 = local_t2p_l592_8741627745_51
            if value_115 is None:
                raise PortableFault(1, None)
            value_118 = value_115.invoke(value_116, value_117)
            local_t2p_l596_a29b823e1a_67._value = value_118
            local_t2p_l596_a29b823e1a_67._state = 0
        else:
            pass
        value_119 = local_t2p_l596_a29b823e1a_67._value if not local_t2p_l596_a29b823e1a_67._state else local_t2p_l596_a29b823e1a_67.get()
        value_120 = value_119.tag
        value_121 = value_120 == 0
        if value_121:
            local_t2p_l600_fe6a3b0fe8_121 = 0.0
            while True:
                value_123 = local_t2p_l600_fe6a3b0fe8_121
                value_124 = local_t2p_l595_702cd2a90c_62
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_123 < value_128
                value_130 = value_129
                if not value_130:
                    break
                try:
                    value_131 = local_t2p_l595_702cd2a90c_62
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131._value if not value_131._state else value_131.get()
                    value_133 = local_t2p_l600_fe6a3b0fe8_121
                    value_134 = value_133
                    if math.isnan(value_134):
                        value_134 = 0
                    elif math.isinf(value_134):
                        value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                    else:
                        value_134 = int(value_134)
                    value_135 = int(value_134) & ((1 << 64) - 1)
                    if value_135 < 0 or value_135 >= len(value_132.cells):
                        raise PortableFault(1, None)
                    value_136 = value_132.cells[value_135]
                    value_136 = value_136._value if not value_136._state else value_136.get()
                    value_137 = value_136 != 59.0
                    value_138 = value_137
                    if value_137:
                        value_139 = local_t2p_l595_702cd2a90c_62
                        if value_139 is None:
                            raise PortableFault(1, None)
                        value_140 = value_139._value if not value_139._state else value_139.get()
                        value_141 = local_t2p_l600_fe6a3b0fe8_121
                        value_142 = value_141
                        if math.isnan(value_142):
                            value_142 = 0
                        elif math.isinf(value_142):
                            value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                        else:
                            value_142 = int(value_142)
                        value_143 = int(value_142) & ((1 << 64) - 1)
                        if value_143 < 0 or value_143 >= len(value_140.cells):
                            raise PortableFault(1, None)
                        value_144 = value_140.cells[value_143]
                        value_144 = value_144._value if not value_144._state else value_144.get()
                        value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_144, True)
                        value_146 = not (value_145)
                        value_138 = value_146
                    if value_138:
                        value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: dynamic function construction needs runtime source compilation", True)
                        return value_147
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_148 = local_t2p_l600_fe6a3b0fe8_121
                    value_149 = value_148 + 1.0
                    local_t2p_l600_fe6a3b0fe8_121 = value_149
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_150 = local_t2p_l588_bc059e6636_1
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "prototype", True)
        local_t2p_l601_17bd24895f_151 = value_151
        value_153 = local_t2p_l590_c8a82b8591_6
        value_154 = "function anonymous(" + value_153
        value_155 = value_154 + "\n) {\n"
        value_156 = local_t2p_l592_8741627745_51
        value_157 = value_155 + value_156
        value_158 = value_157 + "\n}"
        local_t2p_l602_35ad8f350d_158 = value_158
        value_160 = local_t2p_l593_49880a0aff_54
        value_161 = local_t2p_l602_35ad8f350d_158
        value_162 = local_t2p_l597_1c17ea01e4_68
        value_163 = local_t2p_l596_a29b823e1a_67
        value_164 = _Cell(value_163)
        def value_165(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_166 = capture0._value if not capture0._state else capture0.get()
                value_167 = _Cell(value_166)
                return value_165(value_167)
            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_78190____a0955eb08f), (state, capture0,))
        value_168 = value_165(value_164)
        value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "anonymous", value_160, value_161, True, value_162, value_168, True)
        local_t2p_l603_659002e41b_169 = value_169
        value_171 = local_t2p_l603_659002e41b_169
        value_172 = value_171.tag
        value_173 = value_172 == 7
        if value_173:
            value_174 = None
            try:
                value_176 = local_t2p_l603_659002e41b_169
                if value_176.tag != 7:
                    raise PortableFault(1, None)
                value_177 = (value_176._payload[0] if type(value_176._payload) is tuple else value_176._payload[0].get())
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177._value if not value_177._state else value_177.get()
                value_175 = value_178
            except PortableFault as value_179:
                value_174 = value_179
                value_175 = None
            value_180 = local_t2p_l601_17bd24895f_151
            value_181 = value_180.tag
            value_182 = value_181 == 7
            if value_182:
                value_184 = local_t2p_l601_17bd24895f_151
                value_183 = value_184
            else:
                value_185 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
                value_185 = value_185._value if not value_185._state else value_185.get()
                value_186 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_185, True)
                value_183 = value_186
            if value_174 is not None:
                raise value_174
            value_175._cell(0).value = value_183
        else:
            pass
        value_187 = local_t2p_l603_659002e41b_169
        return value_187
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf = False
def fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, local_t2p_l659_baca5b472a_0, local_t2p_l660_4f8a1c8e3f_1, local_t2p_l661_e945fede9b_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf"
    if not _by_value:
        local_t2p_l659_baca5b472a_0 = local_t2p_l659_baca5b472a_0._value if not local_t2p_l659_baca5b472a_0._state else local_t2p_l659_baca5b472a_0.get()
        local_t2p_l660_4f8a1c8e3f_1 = local_t2p_l660_4f8a1c8e3f_1._value if not local_t2p_l660_4f8a1c8e3f_1._state else local_t2p_l660_4f8a1c8e3f_1.get()
        local_t2p_l661_e945fede9b_2 = local_t2p_l661_e945fede9b_2._value if not local_t2p_l661_e945fede9b_2._state else local_t2p_l661_e945fede9b_2.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf = True
    try:
        value_4 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
        local_t2p_l662_a458eb8ed8_6 = _Cell(value_6)
        value_8 = local_t2p_l661_e945fede9b_2
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_11 = local_t2p_l661_e945fede9b_2
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "prototype", True)
            local_t2p_l662_a458eb8ed8_6._value = value_12
            local_t2p_l662_a458eb8ed8_6._state = 0
        else:
            value_13 = local_t2p_l661_e945fede9b_2
            value_14 = value_13.tag
            value_15 = value_14 == 1
            if value_15:
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                local_t2p_l662_a458eb8ed8_6._value = value_16
                local_t2p_l662_a458eb8ed8_6._state = 0
            else:
                pass
        value_17 = local_t2p_l659_baca5b472a_0
        value_18 = local_t2p_l660_4f8a1c8e3f_1
        value_19 = local_t2p_l661_e945fede9b_2
        value_20 = local_t2p_l662_a458eb8ed8_6._value if not local_t2p_l662_a458eb8ed8_6._state else local_t2p_l662_a458eb8ed8_6.get()
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_20, value_21, True)
        value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a(state, value_17, value_18, value_19, value_22, True)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b = False
def fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, local_t2p_l736_ceda6febf0_0, local_t2p_l737_ae3796d40f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b"
    if not _by_value:
        local_t2p_l736_ceda6febf0_0 = local_t2p_l736_ceda6febf0_0._value if not local_t2p_l736_ceda6febf0_0._state else local_t2p_l736_ceda6febf0_0.get()
        local_t2p_l737_ae3796d40f_1 = local_t2p_l737_ae3796d40f_1._value if not local_t2p_l737_ae3796d40f_1._state else local_t2p_l737_ae3796d40f_1.get()
    global _linked_fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b = True
    try:
        value_3 = local_t2p_l736_ceda6febf0_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "prototype", True)
        local_t2p_l738_fd51c84d26_4 = value_4
        value_6 = local_t2p_l738_fd51c84d26_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        if value_8:
            value_10 = local_t2p_l738_fd51c84d26_4
            value_9 = value_10
        else:
            value_11 = local_t2p_l737_ae3796d40f_1
            value_9 = value_11
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_12, True)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_14,))
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e = False
def fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e(state, local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e"
    if not _by_value:
        local_t2p_l841_64d3f155f0_1 = local_t2p_l841_64d3f155f0_1._value if not local_t2p_l841_64d3f155f0_1._state else local_t2p_l841_64d3f155f0_1.get()
    global _linked_fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e = True
    try:
        value_3 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = local_t2p_l841_64d3f155f0_1
        value_5 = fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52(state, value_3, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52 = False
def fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52(state, local_t2p_l842_6642327029_0, local_t2p_l843_fa5e63dcb0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52"
    if not _by_value:
        local_t2p_l842_6642327029_0 = local_t2p_l842_6642327029_0._value if not local_t2p_l842_6642327029_0._state else local_t2p_l842_6642327029_0.get()
        local_t2p_l843_fa5e63dcb0_1 = local_t2p_l843_fa5e63dcb0_1._value if not local_t2p_l843_fa5e63dcb0_1._state else local_t2p_l843_fa5e63dcb0_1.get()
    global _linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52 = True
    try:
        value_3 = local_t2p_l843_fa5e63dcb0_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l844_629c53ca5e_4 = value_4
        value_6 = local_t2p_l844_629c53ca5e_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l844_629c53ca5e_4
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
            value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
            value_15 = value_14 == 1
            value_9 = value_15
        if value_9:
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "invalid_argument", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l844_629c53ca5e_4
        if value_17.tag != 7:
            raise PortableFault(1, None)
        value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
        local_t2p_l845_203952d32f_18 = value_18
        value_20 = local_t2p_l845_203952d32f_18
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
        value_23 = _storage._read_tag_f170232bf178d6(value_22, None)
        value_24 = value_23 != 0
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l845_203952d32f_18
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
            value_29 = _storage._read_tag_f170232bf178d6(value_28, None)
            value_30 = value_29 != 12
            value_25 = value_30
        if value_25:
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: capturing a stack on this exotic target needs its native object protocol", True)
            return value_31
        else:
            pass
        value_32 = local_t2p_l845_203952d32f_18
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[9].get() if value_33._addressed & (1 << 9) else value_33._fields[9])
        value_35 = not (value_34)
        if value_35:
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot define property stack, object is not extensible", True)
            return value_36
        else:
            pass
        value_37 = local_t2p_l845_203952d32f_18
        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_37, "stack", True)
        local_t2p_l846_4f06959680_38 = value_38
        value_40 = local_t2p_l846_4f06959680_38
        value_41 = value_40 >= 0.0
        value_42 = value_41
        if value_41:
            value_43 = local_t2p_l845_203952d32f_18
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = local_t2p_l846_4f06959680_38
            value_48 = value_47
            if math.isnan(value_48):
                value_48 = 0
            elif math.isinf(value_48):
                value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
            else:
                value_48 = int(value_48)
            value_49 = int(value_48) & ((1 << 64) - 1)
            if value_49 < 0 or value_49 >= len(value_46.cells):
                raise PortableFault(1, None)
            value_50 = value_46.cells[value_49]
            value_50 = value_50._value if not value_50._state else value_50.get()
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[7].get() if value_51._addressed & (1 << 7) else value_51._fields[7])
            value_53 = not (value_52)
            value_42 = value_53
        if value_42:
            value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot redefine property: stack", True)
            return value_54
        else:
            pass
        local_t2p_l847_6e7a22aa7c_54 = False
        local_t2p_l848_a567c30fd7_55 = 0.0
        value_57 = local_t2p_l842_6642327029_0
        value_58 = value_57.tag
        value_59 = value_58 == 7
        if value_59:
            value_60 = local_t2p_l842_6642327029_0
            if value_60.tag != 7:
                raise PortableFault(1, None)
            value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
            value_62 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_61, "stackTraceLimit", True)
            local_t2p_l849_f06c4e3c00_62 = value_62
            value_64 = local_t2p_l849_f06c4e3c00_62
            value_65 = value_64 >= 0.0
            if value_65:
                value_66 = local_t2p_l842_6642327029_0
                if value_66.tag != 7:
                    raise PortableFault(1, None)
                value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = local_t2p_l849_f06c4e3c00_62
                value_72 = value_71
                if math.isnan(value_72):
                    value_72 = 0
                elif math.isinf(value_72):
                    value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                else:
                    value_72 = int(value_72)
                value_73 = int(value_72) & ((1 << 64) - 1)
                if value_73 < 0 or value_73 >= len(value_70.cells):
                    raise PortableFault(1, None)
                value_74 = value_70.cells[value_73]
                value_74 = value_74._value if not value_74._state else value_74.get()
                local_t2p_l850_0b696ecda2_74 = value_74
                value_76 = local_t2p_l850_0b696ecda2_74
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                value_79 = not (value_78)
                value_80 = value_79
                if value_79:
                    value_81 = local_t2p_l850_0b696ecda2_74
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81._value if not value_81._state else value_81.get()
                    value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                    value_84 = value_83.tag
                    value_85 = value_84 == 3
                    value_80 = value_85
                if value_80:
                    local_t2p_l847_6e7a22aa7c_54 = True
                    value_86 = local_t2p_l850_0b696ecda2_74
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86._value if not value_86._state else value_86.get()
                    value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                    if value_88.tag != 3:
                        raise PortableFault(1, None)
                    value_89 = (value_88._payload[0] if type(value_88._payload) is tuple else value_88._payload[0].get())
                    local_t2p_l848_a567c30fd7_55 = value_89
                else:
                    pass
            else:
                pass
        else:
            pass
        value_90 = local_t2p_l845_203952d32f_18
        value_91 = local_t2p_l847_6e7a22aa7c_54
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_93 = local_t2p_l842_6642327029_0
        value_94 = local_t2p_l843_fa5e63dcb0_1
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_94, 1.0, True)
        value_96 = local_t2p_l848_a567c30fd7_55
        value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1(state, value_95, value_96, True)
        value_98 = unit_232313f05355.fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33(state, value_90, value_91, value_92, value_93, value_97, True)
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_99
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8 = False
def fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state):
    "Generated function: fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8"
    global _linked_fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 1
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
            value_4 = value_4._value if not value_4._state else value_4.get()
            if value_4.tag != 1:
                raise PortableFault(1, None)
            value_5 = (value_4._payload[0] if type(value_4._payload) is tuple else value_4._payload[0].get())
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5.invoke("Error")
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            def value_10():
                def invoke(argument0, argument1):
                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_10()
                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1), (state, ))
            value_11 = value_10()
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, value_11, True)
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b
            value_14 = value_14._value if not value_14._state else value_14.get()
            value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_classWithPrototype_88449__1ced92f28a(state, "Error", value_12, value_13, value_14, True)
            state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb.value = value_15
            value_16 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = value_16.tag
            value_18 = value_17 == 7
            if value_18:
                value_19 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
                value_19 = value_19._value if not value_19._state else value_19.get()
                if value_19.tag != 7:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                def value_21():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_21()
                    return _Function(fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e, invoke, clone, state._function_code(fn_t2p_rt_core_ts_captureStackTrace_109063__0b8a31847e), (state, ))
                value_22 = value_21()
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "captureStackTrace", value_22, True)
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_20, "captureStackTrace", value_23, False, True, True, True)
                value_25 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
                value_25 = value_25._value if not value_25._state else value_25.get()
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                value_27 = 10.0
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_26, "stackTraceLimit", value_28, True, True, True, True)
                value_30 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
                value_30 = value_30._value if not value_30._state else value_30.get()
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_31, "Error", True)
            else:
                pass
        else:
            pass
        value_33 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
        value_33 = value_33._value if not value_33._state else value_33.get()
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517 = False
def fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, local_t2p_l861_4b34706d3a_0, local_t2p_l862_a313879781_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517"
    if not _by_value:
        local_t2p_l861_4b34706d3a_0 = local_t2p_l861_4b34706d3a_0._value if not local_t2p_l861_4b34706d3a_0._state else local_t2p_l861_4b34706d3a_0.get()
    global _linked_fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517 = True
    try:
        value_3 = local_t2p_l861_4b34706d3a_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "name", True)
        local_t2p_l863_185c50f04b_4 = value_4
        value_6 = local_t2p_l861_4b34706d3a_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "message", True)
        local_t2p_l864_9b48ecaf9c_7 = value_7
        value_9 = local_t2p_l863_185c50f04b_4
        value_10 = value_9.tag
        value_11 = value_10 == 0
        if value_11:
            value_12 = "Error"
        else:
            value_13 = local_t2p_l863_185c50f04b_4
            value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
            value_12 = value_14
        local_t2p_l865_9958778c42_14 = value_12
        value_16 = local_t2p_l864_9b48ecaf9c_7
        value_17 = value_16.tag
        value_18 = value_17 == 0
        if value_18:
            value_19 = ""
        else:
            value_20 = local_t2p_l864_9b48ecaf9c_7
            value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_20, True)
            value_19 = value_21
        local_t2p_l866_cb98f1d38d_21 = value_19
        value_23 = local_t2p_l865_9958778c42_14
        value_24 = value_23 == ""
        if value_24:
            value_25 = local_t2p_l866_cb98f1d38d_21
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            return value_27
        else:
            pass
        value_28 = local_t2p_l866_cb98f1d38d_21
        value_29 = value_28 == ""
        if value_29:
            value_30 = local_t2p_l865_9958778c42_14
            value_31 = value_30
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            return value_32
        else:
            pass
        value_33 = local_t2p_l865_9958778c42_14
        value_34 = "" + value_33
        value_35 = local_t2p_l866_cb98f1d38d_21
        value_36 = value_35 + ""
        value_37 = ": " + value_36
        value_38 = value_34 + value_37
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSymbolDescribed_120680__5427e8c6fd = False
def fn_t2p_rt_core_ts_jsSymbolDescribed_120680__5427e8c6fd(state, local_t2p_l902_a41dcfb6d4_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSymbolDescribed_120680__5427e8c6fd"
    if not _by_value:
        local_t2p_l902_a41dcfb6d4_0 = local_t2p_l902_a41dcfb6d4_0._value if not local_t2p_l902_a41dcfb6d4_0._state else local_t2p_l902_a41dcfb6d4_0.get()
    global _linked_fn_t2p_rt_core_ts_jsSymbolDescribed_120680__5427e8c6fd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSymbolDescribed_120680__5427e8c6fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSymbolDescribed_120680__5427e8c6fd = True
    try:
        value_2 = local_t2p_l902_a41dcfb6d4_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, True, value_2, False, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56 = False
def fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56(state, local_t2p_l919_656cf0cafa_0, local_t2p_l920_69fd72e8f7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56"
    if not _by_value:
        local_t2p_l919_656cf0cafa_0 = local_t2p_l919_656cf0cafa_0._value if not local_t2p_l919_656cf0cafa_0._state else local_t2p_l919_656cf0cafa_0.get()
    global _linked_fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56 = True
    try:
        value_3 = local_t2p_l919_656cf0cafa_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008(state, value_3, "[Symbol.toPrimitive]", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7 = False
def fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7(state, local_t2p_l924_90476d8159_0, local_t2p_l925_62f5dd8f2e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7"
    if not _by_value:
        local_t2p_l924_90476d8159_0 = local_t2p_l924_90476d8159_0._value if not local_t2p_l924_90476d8159_0._state else local_t2p_l924_90476d8159_0.get()
    global _linked_fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7 = True
    try:
        value_3 = local_t2p_l924_90476d8159_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolValue_121784____b6f6c3c008(state, value_3, "description", True)
        local_t2p_l926_b296909323_4 = value_4
        value_6 = local_t2p_l926_b296909323_4
        value_7 = value_6.tag
        value_8 = value_7 == 6
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l926_b296909323_4
            if value_10.tag != 6:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
            value_9 = value_13
        if value_9:
            value_15 = local_t2p_l926_b296909323_4
            if value_15.tag != 6:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = value_18
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_14 = value_20
        else:
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = value_21
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab = False
def fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab(state, local_t2p_l933_33669da8e1_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab"
    if not _by_value:
        local_t2p_l933_33669da8e1_0 = local_t2p_l933_33669da8e1_0._value if not local_t2p_l933_33669da8e1_0._state else local_t2p_l933_33669da8e1_0.get()
    global _linked_fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab, unit_3d0c4d3b503e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_methodNotCallable_125069__8dfe6584ab = True
    try:
        value_2 = local_t2p_l933_33669da8e1_0
        value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, value_2, True)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e = False
def fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, local_t2p_l937_05a72c8605_0, local_t2p_l938_4acf75f896_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e"
    if not _by_value:
        local_t2p_l937_05a72c8605_0 = local_t2p_l937_05a72c8605_0._value if not local_t2p_l937_05a72c8605_0._state else local_t2p_l937_05a72c8605_0.get()
        local_t2p_l938_4acf75f896_1 = local_t2p_l938_4acf75f896_1._value if not local_t2p_l938_4acf75f896_1._state else local_t2p_l938_4acf75f896_1.get()
    global _linked_fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e = True
    try:
        value_3 = local_t2p_l937_05a72c8605_0
        value_4 = local_t2p_l938_4acf75f896_1
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, value_3, value_4, "", True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_digitsMultiplyAdd_140353__87f54dd02f(state, local_t2p_l1060_b52a25be5c_0, local_t2p_l1061_5e89641294_1, local_t2p_l1062_6b4fc901c6_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_digitsMultiplyAdd_140353__87f54dd02f"
    if not _by_value:
        local_t2p_l1060_b52a25be5c_0 = local_t2p_l1060_b52a25be5c_0._value if not local_t2p_l1060_b52a25be5c_0._state else local_t2p_l1060_b52a25be5c_0.get()
        local_t2p_l1061_5e89641294_1 = local_t2p_l1061_5e89641294_1._value if not local_t2p_l1061_5e89641294_1._state else local_t2p_l1061_5e89641294_1.get()
        local_t2p_l1062_6b4fc901c6_2 = local_t2p_l1062_6b4fc901c6_2._value if not local_t2p_l1062_6b4fc901c6_2._state else local_t2p_l1062_6b4fc901c6_2.get()
    try:
        value_4 = _Vector([], 0)
        local_t2p_l1063_0832bcb60b_4 = _Cell(value_4)
        value_6 = local_t2p_l1063_0832bcb60b_4
        value_7 = value_6
        local_t2p_l1064_86bb99a3f7_7 = value_7
        value_9 = local_t2p_l1062_6b4fc901c6_2
        local_t2p_l1065_b6437e2bdf_9 = value_9
        value_11 = local_t2p_l1060_b52a25be5c_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 - 1.0
        local_t2p_l1066_a9cef2f0ee_16 = value_16
        while True:
            value_18 = local_t2p_l1066_a9cef2f0ee_16
            value_19 = value_18 >= 0.0
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l1060_b52a25be5c_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l1066_a9cef2f0ee_16
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = local_t2p_l1061_5e89641294_1
                value_28 = value_26 * value_27
                value_29 = local_t2p_l1065_b6437e2bdf_9
                value_30 = value_28 + value_29
                local_t2p_l1067_c3e4b71e2a_30 = value_30
                value_32 = local_t2p_l1067_c3e4b71e2a_30
                if 10.0 == 0.0:
                    value_33 = float('nan')
                else:
                    try:
                        value_33 = math.fmod(value_32, 10.0)
                    except ValueError:
                        value_33 = float('nan')
                local_t2p_l1068_9c6f4a6a20_33 = value_33
                value_35 = local_t2p_l1064_86bb99a3f7_7
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l1068_9c6f4a6a20_33
                value_38 = value_36.capacity
                try:
                    value_36.cells.append(_Cell(value_37))
                    value_39 = len(value_36.cells)
                    value_36.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                    if value_36.capacity != value_38:
                        value_36.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_40 = local_t2p_l1067_c3e4b71e2a_30
                value_41 = local_t2p_l1068_9c6f4a6a20_33
                value_42 = value_40 - value_41
                if 10.0 == 0.0:
                    value_43 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, 10.0))
                else:
                    value_43 = value_42 / 10.0
                local_t2p_l1065_b6437e2bdf_9 = value_43
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l1066_a9cef2f0ee_16
                value_45 = value_44 - 1.0
                local_t2p_l1066_a9cef2f0ee_16 = value_45
            except _Continue:
                continue
            except _Break:
                break
        while True:
            value_46 = local_t2p_l1065_b6437e2bdf_9
            value_47 = value_46 > 0.0
            value_48 = value_47
            if not value_48:
                break
            try:
                value_49 = local_t2p_l1065_b6437e2bdf_9
                if 10.0 == 0.0:
                    value_50 = float('nan')
                else:
                    try:
                        value_50 = math.fmod(value_49, 10.0)
                    except ValueError:
                        value_50 = float('nan')
                local_t2p_l1069_35e641afb9_50 = value_50
                value_52 = local_t2p_l1064_86bb99a3f7_7
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l1069_35e641afb9_50
                value_55 = value_53.capacity
                try:
                    value_53.cells.append(_Cell(value_54))
                    value_56 = len(value_53.cells)
                    value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                    if value_53.capacity != value_55:
                        value_53.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_57 = local_t2p_l1065_b6437e2bdf_9
                value_58 = local_t2p_l1069_35e641afb9_50
                value_59 = value_57 - value_58
                if 10.0 == 0.0:
                    value_60 = float('nan') if value_59 == 0.0 or math.isnan(value_59) else math.copysign(float('inf'), value_59 * math.copysign(1.0, 10.0))
                else:
                    value_60 = value_59 / 10.0
                local_t2p_l1065_b6437e2bdf_9 = value_60
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_61 = _Vector([], 0)
        local_t2p_l1070_222e61ecf2_61 = _Cell(value_61)
        value_63 = local_t2p_l1070_222e61ecf2_61
        value_64 = value_63
        local_t2p_l1071_f0f9021633_64 = value_64
        value_66 = local_t2p_l1064_86bb99a3f7_7
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = len(value_67.cells)
        value_69 = int(value_68) & ((1 << 64) - 1)
        value_70 = float(value_69)
        value_71 = value_70 - 1.0
        local_t2p_l1072_381d99d455_71 = value_71
        while True:
            value_73 = local_t2p_l1072_381d99d455_71
            value_74 = value_73 >= 0.0
            value_75 = value_74
            if not value_75:
                break
            try:
                value_76 = local_t2p_l1071_f0f9021633_64
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = local_t2p_l1064_86bb99a3f7_7
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = local_t2p_l1072_381d99d455_71
                value_81 = value_80
                if math.isnan(value_81):
                    value_81 = 0
                elif math.isinf(value_81):
                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                else:
                    value_81 = int(value_81)
                value_82 = int(value_81) & ((1 << 64) - 1)
                if value_82 < 0 or value_82 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_83 = value_79.cells[value_82]
                value_83 = value_83._value if not value_83._state else value_83.get()
                value_84 = value_77.capacity
                try:
                    value_77.cells.append(_Cell(value_83))
                    value_85 = len(value_77.cells)
                    value_77.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                    if value_77.capacity != value_84:
                        value_77.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_86 = local_t2p_l1072_381d99d455_71
                value_87 = value_86 - 1.0
                local_t2p_l1072_381d99d455_71 = value_87
            except _Continue:
                continue
            except _Break:
                break
        value_88 = local_t2p_l1071_f0f9021633_64
        return value_88
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_digitTextCompare_142199___edad7b806e(state, local_t2p_l1085_1218bcd9c5_0, local_t2p_l1086_57a3be4a1d_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_digitTextCompare_142199___edad7b806e"
    if not _by_value:
        local_t2p_l1085_1218bcd9c5_0 = local_t2p_l1085_1218bcd9c5_0._value if not local_t2p_l1085_1218bcd9c5_0._state else local_t2p_l1085_1218bcd9c5_0.get()
        local_t2p_l1086_57a3be4a1d_1 = local_t2p_l1086_57a3be4a1d_1._value if not local_t2p_l1086_57a3be4a1d_1._state else local_t2p_l1086_57a3be4a1d_1.get()
    try:
        value_3 = local_t2p_l1085_1218bcd9c5_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = local_t2p_l1086_57a3be4a1d_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_7 != value_12
        if value_13:
            value_14 = local_t2p_l1085_1218bcd9c5_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = local_t2p_l1086_57a3be4a1d_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            if value_24:
                value_26 = -(1.0)
                value_25 = value_26
            else:
                value_25 = 1.0
            return value_25
        else:
            pass
        local_t2p_l1087_3316335c97_26 = 0.0
        while True:
            value_28 = local_t2p_l1087_3316335c97_26
            value_29 = local_t2p_l1085_1218bcd9c5_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l1085_1218bcd9c5_0
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = local_t2p_l1087_3316335c97_26
                value_39 = value_38
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_41 = value_37.cells[value_40]
                value_41 = value_41._value if not value_41._state else value_41.get()
                value_42 = local_t2p_l1086_57a3be4a1d_1
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l1087_3316335c97_26
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_47 = value_43.cells[value_46]
                value_47 = value_47._value if not value_47._state else value_47.get()
                value_48 = value_41 != value_47
                if value_48:
                    value_49 = local_t2p_l1085_1218bcd9c5_0
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l1087_3316335c97_26
                    value_52 = value_51
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_53 < 0 or value_53 >= len(value_50.cells):
                        raise PortableFault(1, None)
                    value_54 = value_50.cells[value_53]
                    value_54 = value_54._value if not value_54._state else value_54.get()
                    value_55 = local_t2p_l1086_57a3be4a1d_1
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = local_t2p_l1087_3316335c97_26
                    value_58 = value_57
                    if math.isnan(value_58):
                        value_58 = 0
                    elif math.isinf(value_58):
                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                    else:
                        value_58 = int(value_58)
                    value_59 = int(value_58) & ((1 << 64) - 1)
                    if value_59 < 0 or value_59 >= len(value_56.cells):
                        raise PortableFault(1, None)
                    value_60 = value_56.cells[value_59]
                    value_60 = value_60._value if not value_60._state else value_60.get()
                    value_61 = value_54 < value_60
                    if value_61:
                        value_63 = -(1.0)
                        value_62 = value_63
                    else:
                        value_62 = 1.0
                    return value_62
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l1087_3316335c97_26
                value_65 = value_64 + 1.0
                local_t2p_l1087_3316335c97_26 = value_65
            except _Continue:
                continue
            except _Break:
                break
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629 = False
def fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, local_t2p_l1259_a8d27df13c_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629"
    if not _by_value:
        local_t2p_l1259_a8d27df13c_0 = local_t2p_l1259_a8d27df13c_0._value if not local_t2p_l1259_a8d27df13c_0._state else local_t2p_l1259_a8d27df13c_0.get()
    global _linked_fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629 = True
    try:
        value_2 = local_t2p_l1259_a8d27df13c_0
        value_3 = local_t2p_l1259_a8d27df13c_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_2, 0.0, value_7, True)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1 = False
def fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1"
    if not _by_value:
        local_t2p_l1300_e1827f414e_0 = local_t2p_l1300_e1827f414e_0._value if not local_t2p_l1300_e1827f414e_0._state else local_t2p_l1300_e1827f414e_0.get()
        local_t2p_l1301_92099740ff_1 = local_t2p_l1301_92099740ff_1._value if not local_t2p_l1301_92099740ff_1._state else local_t2p_l1301_92099740ff_1.get()
        local_t2p_l1302_fa0bc6be84_2 = local_t2p_l1302_fa0bc6be84_2._value if not local_t2p_l1302_fa0bc6be84_2._state else local_t2p_l1302_fa0bc6be84_2.get()
    global _linked_fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1 = True
    try:
        value_4 = local_t2p_l1302_fa0bc6be84_2
        local_t2p_l1303_885e366366_4 = value_4
        while True:
            value_6 = local_t2p_l1303_885e366366_4
            value_7 = local_t2p_l1301_92099740ff_1
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 + value_11
            value_13 = local_t2p_l1300_e1827f414e_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 <= value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l1300_e1827f414e_0
                value_21 = local_t2p_l1301_92099740ff_1
                value_22 = local_t2p_l1303_885e366366_4
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_20, value_21, value_22, True)
                if value_23:
                    value_24 = local_t2p_l1303_885e366366_4
                    return value_24
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l1303_885e366366_4
                value_26 = value_25 + 1.0
                local_t2p_l1303_885e366366_4 = value_26
            except _Continue:
                continue
            except _Break:
                break
        value_27 = -(1.0)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27 = False
def fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, local_t2p_l1308_189a6aafe6_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27"
    if not _by_value:
        local_t2p_l1308_189a6aafe6_0 = local_t2p_l1308_189a6aafe6_0._value if not local_t2p_l1308_189a6aafe6_0._state else local_t2p_l1308_189a6aafe6_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27 = True
    try:
        value_2 = local_t2p_l1308_189a6aafe6_0
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_2, True)
        local_t2p_l1309_270e541cf8_3 = value_3
        value_5 = local_t2p_l1309_270e541cf8_3
        if 0.0 == 0.0:
            value_6 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_6 = 1.0 / 0.0
        value_7 = value_5 == value_6
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l1309_270e541cf8_3
            value_10 = -(1.0)
            if 0.0 == 0.0:
                value_11 = float('nan') if value_10 == 0.0 or math.isnan(value_10) else math.copysign(float('inf'), value_10 * math.copysign(1.0, 0.0))
            else:
                value_11 = value_10 / 0.0
            value_12 = value_9 == value_11
            value_8 = value_12
        if value_8:
            return 0.0
        else:
            pass
        value_13 = local_t2p_l1309_270e541cf8_3
        if 4294967296.0 == 0.0:
            value_14 = float('nan')
        else:
            try:
                value_14 = math.fmod(value_13, 4294967296.0)
            except ValueError:
                value_14 = float('nan')
        local_t2p_l1310_3613d8cd44_14 = value_14
        value_16 = local_t2p_l1310_3613d8cd44_14
        value_17 = value_16 == 0.0
        if value_17:
            return 0.0
        else:
            pass
        value_18 = local_t2p_l1310_3613d8cd44_14
        value_19 = value_18 < 0.0
        if value_19:
            value_21 = local_t2p_l1310_3613d8cd44_14
            value_22 = value_21 + 4294967296.0
            value_20 = value_22
        else:
            value_23 = local_t2p_l1310_3613d8cd44_14
            value_20 = value_23
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b = False
def fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b(state, local_t2p_l1357_64ca0be185_0, local_t2p_l1358_38189c236d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b"
    if not _by_value:
        local_t2p_l1357_64ca0be185_0 = local_t2p_l1357_64ca0be185_0._value if not local_t2p_l1357_64ca0be185_0._state else local_t2p_l1357_64ca0be185_0.get()
        local_t2p_l1358_38189c236d_1 = local_t2p_l1358_38189c236d_1._value if not local_t2p_l1358_38189c236d_1._state else local_t2p_l1358_38189c236d_1.get()
    global _linked_fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSlice_169547____502d977c1b = True
    try:
        value_3 = local_t2p_l1357_64ca0be185_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "slice", True)
        local_t2p_l1359_dba9e304f4_4 = value_4
        value_6 = local_t2p_l1358_38189c236d_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l1359_dba9e304f4_4
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_7, value_12, 0.0, True)
        local_t2p_l1360_d60e91241d_13 = value_13
        value_15 = local_t2p_l1358_38189c236d_1
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l1359_dba9e304f4_4
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = local_t2p_l1359_dba9e304f4_4
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = len(value_23.cells)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_16, value_21, value_26, True)
        local_t2p_l1361_81e2d0bbaa_27 = value_27
        value_29 = local_t2p_l1360_d60e91241d_13
        value_30 = local_t2p_l1361_81e2d0bbaa_27
        value_31 = value_29 >= value_30
        if value_31:
            value_32 = ""
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            return value_33
        else:
            pass
        value_34 = local_t2p_l1359_dba9e304f4_4
        value_35 = local_t2p_l1360_d60e91241d_13
        value_36 = local_t2p_l1361_81e2d0bbaa_27
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_34, value_35, value_36, True)
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsDecodeUnicodeRows_18968_dc0a5e7d3d(state, local_t2p_l1584_dc044e874b_0, local_t2p_l1585_321631bf4c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDecodeUnicodeRows_18968_dc0a5e7d3d"
    if not _by_value:
        local_t2p_l1584_dc044e874b_0 = local_t2p_l1584_dc044e874b_0._value if not local_t2p_l1584_dc044e874b_0._state else local_t2p_l1584_dc044e874b_0.get()
        local_t2p_l1585_321631bf4c_1 = local_t2p_l1585_321631bf4c_1._value if not local_t2p_l1585_321631bf4c_1._state else local_t2p_l1585_321631bf4c_1.get()
    try:
        value_3 = local_t2p_l1584_dc044e874b_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l1586_768e866e13_6 = _Cell(value_6)
        value_8 = local_t2p_l1586_768e866e13_6
        value_9 = value_8
        local_t2p_l1587_003c71ccc2_9 = value_9
        local_t2p_l1588_00f54d98b5_10 = 0.0
        local_t2p_l1589_cb5f17c588_11 = 0.0
        while True:
            value_13 = local_t2p_l1589_cb5f17c588_11
            value_14 = local_t2p_l1587_003c71ccc2_9
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 <= value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l1589_cb5f17c588_11
                value_22 = local_t2p_l1587_003c71ccc2_9
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_21 == value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l1587_003c71ccc2_9
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l1589_cb5f17c588_11
                    value_32 = value_31
                    if math.isnan(value_32):
                        value_32 = 0
                    elif math.isinf(value_32):
                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                    else:
                        value_32 = int(value_32)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    if value_33 < 0 or value_33 >= len(value_30.cells):
                        raise PortableFault(1, None)
                    value_34 = value_30.cells[value_33]
                    value_34 = value_34._value if not value_34._state else value_34.get()
                    value_35 = value_34 == 32.0
                    value_28 = value_35
                if value_28:
                    value_36 = local_t2p_l1585_321631bf4c_1
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = local_t2p_l1588_00f54d98b5_10
                    value_39 = value_37.capacity
                    try:
                        value_37.cells.append(_Cell(value_38))
                        value_40 = len(value_37.cells)
                        value_37.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                        if value_37.capacity != value_39:
                            value_37.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    local_t2p_l1588_00f54d98b5_10 = 0.0
                else:
                    value_41 = local_t2p_l1588_00f54d98b5_10
                    value_42 = value_41 * 36.0
                    value_43 = local_t2p_l1587_003c71ccc2_9
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = local_t2p_l1589_cb5f17c588_11
                    value_46 = value_45
                    if math.isnan(value_46):
                        value_46 = 0
                    elif math.isinf(value_46):
                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                    else:
                        value_46 = int(value_46)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    if value_47 < 0 or value_47 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_48 = value_44.cells[value_47]
                    value_48 = value_48._value if not value_48._state else value_48.get()
                    value_49 = value_48 >= 97.0
                    if value_49:
                        value_51 = local_t2p_l1587_003c71ccc2_9
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = local_t2p_l1589_cb5f17c588_11
                        value_54 = value_53
                        if math.isnan(value_54):
                            value_54 = 0
                        elif math.isinf(value_54):
                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                        else:
                            value_54 = int(value_54)
                        value_55 = int(value_54) & ((1 << 64) - 1)
                        if value_55 < 0 or value_55 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_56 = value_52.cells[value_55]
                        value_56 = value_56._value if not value_56._state else value_56.get()
                        value_57 = value_56 - 87.0
                        value_50 = value_57
                    else:
                        value_58 = local_t2p_l1587_003c71ccc2_9
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58._value if not value_58._state else value_58.get()
                        value_60 = local_t2p_l1589_cb5f17c588_11
                        value_61 = value_60
                        if math.isnan(value_61):
                            value_61 = 0
                        elif math.isinf(value_61):
                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                        else:
                            value_61 = int(value_61)
                        value_62 = int(value_61) & ((1 << 64) - 1)
                        if value_62 < 0 or value_62 >= len(value_59.cells):
                            raise PortableFault(1, None)
                        value_63 = value_59.cells[value_62]
                        value_63 = value_63._value if not value_63._state else value_63.get()
                        value_64 = value_63 - 48.0
                        value_50 = value_64
                    value_65 = value_42 + value_50
                    local_t2p_l1588_00f54d98b5_10 = value_65
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_66 = local_t2p_l1589_cb5f17c588_11
                value_67 = value_66 + 1.0
                local_t2p_l1589_cb5f17c588_11 = value_67
            except _Continue:
                continue
            except _Break:
                break
        value_68 = local_t2p_l1585_321631bf4c_1
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c = False
def fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c(state, local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c"
    if not _by_value:
        local_t2p_l1741_52cb2ec999_0 = local_t2p_l1741_52cb2ec999_0._value if not local_t2p_l1741_52cb2ec999_0._state else local_t2p_l1741_52cb2ec999_0.get()
        local_t2p_l1742_86d2310fff_1 = local_t2p_l1742_86d2310fff_1._value if not local_t2p_l1742_86d2310fff_1._state else local_t2p_l1742_86d2310fff_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c = True
    try:
        value_3 = local_t2p_l1741_52cb2ec999_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1743_be3afb5a83_4 = value_4
        value_6 = local_t2p_l1742_86d2310fff_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1744_8831f91762_7 = value_7
        value_9 = local_t2p_l1744_8831f91762_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1742_86d2310fff_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1745_aac493346b_12 = value_12
        value_14 = local_t2p_l1741_52cb2ec999_0
        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_14, 0.0, True)
        local_t2p_l1746_0f8e5d6a4a_15 = value_15
        local_t2p_l1747_13cc937230_16 = 0.0
        local_t2p_l1748_bf64237973_17 = 0.0
        while True:
            value_19 = local_t2p_l1748_bf64237973_17
            value_20 = local_t2p_l1743_be3afb5a83_4
            value_21 = value_19 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l1748_bf64237973_17
                local_t2p_l1749_56fde570e9_23 = value_23
                value_25 = local_t2p_l1749_56fde570e9_23
                value_26 = value_25 == 0.0
                if value_26:
                    value_27 = "0"
                else:
                    value_28 = local_t2p_l1749_56fde570e9_23
                    value_29 = _t2p_float_text(value_28, 64, "Decimal")
                    value_27 = value_29
                value_30 = value_27
                value_31 = "" + value_30
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                local_t2p_l1750_e488db930d_33 = value_33
                value_35 = local_t2p_l1741_52cb2ec999_0
                value_36 = local_t2p_l1750_e488db930d_33
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_35, value_36, True)
                if value_37:
                    value_38 = local_t2p_l1744_8831f91762_7
                    value_39 = local_t2p_l1745_aac493346b_12
                    value_40 = local_t2p_l1741_52cb2ec999_0
                    value_41 = local_t2p_l1750_e488db930d_33
                    value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
                    value_43 = _Cell(value_42)
                    value_44 = local_t2p_l1748_bf64237973_17
                    value_45 = value_44
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
                    value_47 = _Cell(value_46)
                    value_48 = local_t2p_l1741_52cb2ec999_0
                    value_49 = _Cell(value_48)
                    value_50 = _Vector([value_43, value_47, value_49], 3)
                    local_t2p_l1751_5e65aafe8c_50 = _Cell(value_50)
                    value_52 = local_t2p_l1751_5e65aafe8c_50
                    value_53 = value_52
                    value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_38, value_39, value_53, True)
                    local_t2p_l1752_a379a55461_54 = value_54
                    value_56 = local_t2p_l1752_a379a55461_54
                    value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_56, True)
                    if value_57:
                        value_58 = local_t2p_l1752_a379a55461_54
                        value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_58, True)
                        local_t2p_l1753_86c471d44f_59 = value_59
                        local_t2p_l1754_c6fa8987d4_60 = 0.0
                        while True:
                            value_62 = local_t2p_l1754_c6fa8987d4_60
                            value_63 = local_t2p_l1753_86c471d44f_59
                            value_64 = value_62 < value_63
                            value_65 = value_64
                            if not value_65:
                                break
                            try:
                                def value_66():
                                    nonlocal local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, local_t2p_l1743_be3afb5a83_4, local_t2p_l1747_13cc937230_16, local_t2p_l1748_bf64237973_17, local_t2p_l1753_86c471d44f_59, local_t2p_l1754_c6fa8987d4_60
                                    value_67 = local_t2p_l1754_c6fa8987d4_60
                                    local_t2p_l1755_fd2098fd46_67 = value_67
                                    value_69 = local_t2p_l1755_fd2098fd46_67
                                    value_70 = value_69 == 0.0
                                    if value_70:
                                        value_71 = "0"
                                    else:
                                        value_72 = local_t2p_l1755_fd2098fd46_67
                                        value_73 = _t2p_float_text(value_72, 64, "Decimal")
                                        value_71 = value_73
                                    value_74 = value_71
                                    value_75 = "" + value_74
                                    value_76 = value_75
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                    local_t2p_l1756_25fbec2ec3_77 = value_77
                                    value_79 = local_t2p_l1752_a379a55461_54
                                    value_80 = local_t2p_l1756_25fbec2ec3_77
                                    value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_79, value_80, True)
                                    if value_81:
                                        value_82 = local_t2p_l1746_0f8e5d6a4a_15
                                        value_83 = local_t2p_l1747_13cc937230_16
                                        value_84 = local_t2p_l1752_a379a55461_54
                                        value_85 = local_t2p_l1756_25fbec2ec3_77
                                        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_85, True)
                                        value_87 = local_t2p_l1753_86c471d44f_59
                                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd(state, value_82, value_83, value_86, value_87, True)
                                        local_t2p_l1747_13cc937230_16 = value_88
                                    else:
                                        pass
                                value_66()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_89():
                                    nonlocal local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, local_t2p_l1743_be3afb5a83_4, local_t2p_l1747_13cc937230_16, local_t2p_l1748_bf64237973_17, local_t2p_l1753_86c471d44f_59, local_t2p_l1754_c6fa8987d4_60
                                    value_90 = local_t2p_l1754_c6fa8987d4_60
                                    value_91 = value_90 + 1.0
                                    local_t2p_l1754_c6fa8987d4_60 = value_91
                                value_89()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    else:
                        value_92 = local_t2p_l1746_0f8e5d6a4a_15
                        value_93 = local_t2p_l1747_13cc937230_16
                        value_94 = local_t2p_l1752_a379a55461_54
                        value_95 = local_t2p_l1743_be3afb5a83_4
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd(state, value_92, value_93, value_94, value_95, True)
                        local_t2p_l1747_13cc937230_16 = value_96
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_97 = local_t2p_l1748_bf64237973_17
                value_98 = value_97 + 1.0
                local_t2p_l1748_bf64237973_17 = value_98
            except _Continue:
                continue
            except _Break:
                break
        value_99 = local_t2p_l1746_0f8e5d6a4a_15
        return value_99
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243 = False
def fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243(state, local_t2p_l1831_e26e602319_0, local_t2p_l1832_71b22adde8_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243"
    if not _by_value:
        local_t2p_l1831_e26e602319_0 = local_t2p_l1831_e26e602319_0._value if not local_t2p_l1831_e26e602319_0._state else local_t2p_l1831_e26e602319_0.get()
        local_t2p_l1832_71b22adde8_1 = local_t2p_l1832_71b22adde8_1._value if not local_t2p_l1832_71b22adde8_1._state else local_t2p_l1832_71b22adde8_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayIndexOf_206991____107d0a7243 = True
    try:
        value_3 = local_t2p_l1831_e26e602319_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1833_9d67f16946_4 = value_4
        value_6 = local_t2p_l1833_9d67f16946_4
        value_7 = value_6 == 0.0
        if value_7:
            value_8 = -(1.0)
            value_9 = value_8
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l1832_71b22adde8_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        local_t2p_l1834_3aa752bfd6_12 = value_12
        value_14 = local_t2p_l1832_71b22adde8_1
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
        value_16 = local_t2p_l1833_9d67f16946_4
        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_15, value_16, 0.0, True)
        local_t2p_l1835_90b486be38_17 = value_17
        value_19 = local_t2p_l1835_90b486be38_17
        local_t2p_l1836_728bf8f32b_19 = value_19
        while True:
            value_21 = local_t2p_l1836_728bf8f32b_19
            value_22 = local_t2p_l1833_9d67f16946_4
            value_23 = value_21 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l1831_e26e602319_0
                value_26 = local_t2p_l1836_728bf8f32b_19
                local_t2p_l1837_6226aaa3da_26 = value_26
                value_28 = local_t2p_l1837_6226aaa3da_26
                value_29 = value_28 == 0.0
                if value_29:
                    value_30 = "0"
                else:
                    value_31 = local_t2p_l1837_6226aaa3da_26
                    value_32 = _t2p_float_text(value_31, 64, "Decimal")
                    value_30 = value_32
                value_33 = value_30
                value_34 = "" + value_33
                value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_25, value_34, True)
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l1831_e26e602319_0
                    value_38 = local_t2p_l1836_728bf8f32b_19
                    value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_37, value_38, True)
                    value_40 = local_t2p_l1834_3aa752bfd6_12
                    value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_39, value_40, True)
                    value_36 = value_41
                if value_36:
                    value_42 = local_t2p_l1836_728bf8f32b_19
                    value_43 = value_42
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                    return value_44
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l1836_728bf8f32b_19
                value_46 = value_45 + 1.0
                local_t2p_l1836_728bf8f32b_19 = value_46
            except _Continue:
                continue
            except _Break:
                break
        value_47 = -(1.0)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb = False
def fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb(state, local_t2p_l1933_0e7d03d5a6_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb"
    if not _by_value:
        local_t2p_l1933_0e7d03d5a6_0 = local_t2p_l1933_0e7d03d5a6_0._value if not local_t2p_l1933_0e7d03d5a6_0._state else local_t2p_l1933_0e7d03d5a6_0.get()
    global _linked_fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb = True
    try:
        value_2 = local_t2p_l1933_0e7d03d5a6_0
        value_3 = value_2.tag
        value_4 = value_3 != 0
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l1933_0e7d03d5a6_0
            value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
            value_8 = not (value_7)
            value_5 = value_8
        if value_5:
            value_9 = local_t2p_l1933_0e7d03d5a6_0
            value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_9, True)
            value_11 = "The comparison function must be either a function or undefined: " + value_10
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04 = False
def fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, local_t2p_l1974_d7cbbe605a_0, local_t2p_l1975_bfdb10d27a_1, local_t2p_l1976_c970d5e38d_2, local_t2p_l1977_65456ad143_3, local_t2p_l1978_833417d2ba_4, local_t2p_l1979_35e71cff7b_5, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04"
    if not _by_value:
        local_t2p_l1974_d7cbbe605a_0 = local_t2p_l1974_d7cbbe605a_0._value if not local_t2p_l1974_d7cbbe605a_0._state else local_t2p_l1974_d7cbbe605a_0.get()
        local_t2p_l1975_bfdb10d27a_1 = local_t2p_l1975_bfdb10d27a_1._value if not local_t2p_l1975_bfdb10d27a_1._state else local_t2p_l1975_bfdb10d27a_1.get()
        local_t2p_l1976_c970d5e38d_2 = local_t2p_l1976_c970d5e38d_2._value if not local_t2p_l1976_c970d5e38d_2._state else local_t2p_l1976_c970d5e38d_2.get()
        local_t2p_l1977_65456ad143_3 = local_t2p_l1977_65456ad143_3._value if not local_t2p_l1977_65456ad143_3._state else local_t2p_l1977_65456ad143_3.get()
        local_t2p_l1978_833417d2ba_4 = local_t2p_l1978_833417d2ba_4._value if not local_t2p_l1978_833417d2ba_4._state else local_t2p_l1978_833417d2ba_4.get()
        local_t2p_l1979_35e71cff7b_5 = local_t2p_l1979_35e71cff7b_5._value if not local_t2p_l1979_35e71cff7b_5._state else local_t2p_l1979_35e71cff7b_5.get()
    global _linked_fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04 = True
    try:
        local_t2p_l1980_83959ea4b5_6 = 0.0
        local_t2p_l1981_c0379a5fc1_7 = 1.0
        value_9 = local_t2p_l1974_d7cbbe605a_0
        value_10 = local_t2p_l1975_bfdb10d27a_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l1977_65456ad143_3
        value_13 = local_t2p_l1979_35e71cff7b_5
        value_14 = value_12 + value_13
        value_15 = value_14
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_11.cells):
            raise PortableFault(1, None)
        value_17 = value_11.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = local_t2p_l1976_c970d5e38d_2
        value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_9, value_17, value_18, True)
        value_20 = value_19 < 0.0
        if value_20:
            value_21 = local_t2p_l1978_833417d2ba_4
            value_22 = local_t2p_l1979_35e71cff7b_5
            value_23 = value_21 - value_22
            local_t2p_l1982_6cf48d280e_23 = value_23
            while True:
                value_25 = local_t2p_l1981_c0379a5fc1_7
                value_26 = local_t2p_l1982_6cf48d280e_23
                value_27 = value_25 < value_26
                value_28 = value_27
                if not value_28:
                    break
                try:
                    value_29 = local_t2p_l1974_d7cbbe605a_0
                    value_30 = local_t2p_l1975_bfdb10d27a_1
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = local_t2p_l1977_65456ad143_3
                    value_33 = local_t2p_l1979_35e71cff7b_5
                    value_34 = value_32 + value_33
                    value_35 = local_t2p_l1981_c0379a5fc1_7
                    value_36 = value_34 + value_35
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_39 = value_31.cells[value_38]
                    value_39 = value_39._value if not value_39._state else value_39.get()
                    value_40 = local_t2p_l1976_c970d5e38d_2
                    value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_29, value_39, value_40, True)
                    value_42 = value_41 >= 0.0
                    if value_42:
                        raise _Break()
                    else:
                        pass
                    value_43 = local_t2p_l1981_c0379a5fc1_7
                    local_t2p_l1980_83959ea4b5_6 = value_43
                    value_44 = local_t2p_l1981_c0379a5fc1_7
                    value_45 = value_44 * 2.0
                    value_46 = value_45 + 1.0
                    local_t2p_l1981_c0379a5fc1_7 = value_46
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_47 = local_t2p_l1981_c0379a5fc1_7
            value_48 = local_t2p_l1982_6cf48d280e_23
            value_49 = value_47 > value_48
            if value_49:
                value_50 = local_t2p_l1982_6cf48d280e_23
                local_t2p_l1981_c0379a5fc1_7 = value_50
            else:
                pass
            value_51 = local_t2p_l1980_83959ea4b5_6
            value_52 = local_t2p_l1979_35e71cff7b_5
            value_53 = value_51 + value_52
            local_t2p_l1980_83959ea4b5_6 = value_53
            value_54 = local_t2p_l1981_c0379a5fc1_7
            value_55 = local_t2p_l1979_35e71cff7b_5
            value_56 = value_54 + value_55
            local_t2p_l1981_c0379a5fc1_7 = value_56
        else:
            value_57 = local_t2p_l1979_35e71cff7b_5
            value_58 = value_57 + 1.0
            local_t2p_l1983_bde9d906fe_58 = value_58
            while True:
                value_60 = local_t2p_l1981_c0379a5fc1_7
                value_61 = local_t2p_l1983_bde9d906fe_58
                value_62 = value_60 < value_61
                value_63 = value_62
                if not value_63:
                    break
                try:
                    value_64 = local_t2p_l1974_d7cbbe605a_0
                    value_65 = local_t2p_l1975_bfdb10d27a_1
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = local_t2p_l1977_65456ad143_3
                    value_68 = local_t2p_l1979_35e71cff7b_5
                    value_69 = value_67 + value_68
                    value_70 = local_t2p_l1981_c0379a5fc1_7
                    value_71 = value_69 - value_70
                    value_72 = value_71
                    if math.isnan(value_72):
                        value_72 = 0
                    elif math.isinf(value_72):
                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                    else:
                        value_72 = int(value_72)
                    value_73 = int(value_72) & ((1 << 64) - 1)
                    if value_73 < 0 or value_73 >= len(value_66.cells):
                        raise PortableFault(1, None)
                    value_74 = value_66.cells[value_73]
                    value_74 = value_74._value if not value_74._state else value_74.get()
                    value_75 = local_t2p_l1976_c970d5e38d_2
                    value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_64, value_74, value_75, True)
                    value_77 = value_76 < 0.0
                    if value_77:
                        raise _Break()
                    else:
                        pass
                    value_78 = local_t2p_l1981_c0379a5fc1_7
                    local_t2p_l1980_83959ea4b5_6 = value_78
                    value_79 = local_t2p_l1981_c0379a5fc1_7
                    value_80 = value_79 * 2.0
                    value_81 = value_80 + 1.0
                    local_t2p_l1981_c0379a5fc1_7 = value_81
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
            value_82 = local_t2p_l1981_c0379a5fc1_7
            value_83 = local_t2p_l1983_bde9d906fe_58
            value_84 = value_82 > value_83
            if value_84:
                value_85 = local_t2p_l1983_bde9d906fe_58
                local_t2p_l1981_c0379a5fc1_7 = value_85
            else:
                pass
            value_86 = local_t2p_l1980_83959ea4b5_6
            local_t2p_l1984_2b51bcf4b0_86 = value_86
            value_88 = local_t2p_l1979_35e71cff7b_5
            value_89 = local_t2p_l1981_c0379a5fc1_7
            value_90 = value_88 - value_89
            local_t2p_l1980_83959ea4b5_6 = value_90
            value_91 = local_t2p_l1979_35e71cff7b_5
            value_92 = local_t2p_l1984_2b51bcf4b0_86
            value_93 = value_91 - value_92
            local_t2p_l1981_c0379a5fc1_7 = value_93
        value_94 = local_t2p_l1980_83959ea4b5_6
        value_95 = value_94 + 1.0
        local_t2p_l1980_83959ea4b5_6 = value_95
        while True:
            value_96 = local_t2p_l1980_83959ea4b5_6
            value_97 = local_t2p_l1981_c0379a5fc1_7
            value_98 = value_96 < value_97
            value_99 = value_98
            if not value_99:
                break
            try:
                value_100 = local_t2p_l1980_83959ea4b5_6
                value_101 = local_t2p_l1981_c0379a5fc1_7
                value_102 = local_t2p_l1980_83959ea4b5_6
                value_103 = value_101 - value_102
                value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, value_103, True)
                value_105 = value_100 + value_104
                local_t2p_l1985_5cf8a280ac_105 = value_105
                value_107 = local_t2p_l1974_d7cbbe605a_0
                value_108 = local_t2p_l1975_bfdb10d27a_1
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_110 = local_t2p_l1977_65456ad143_3
                value_111 = local_t2p_l1985_5cf8a280ac_105
                value_112 = value_110 + value_111
                value_113 = value_112
                if math.isnan(value_113):
                    value_113 = 0
                elif math.isinf(value_113):
                    value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                else:
                    value_113 = int(value_113)
                value_114 = int(value_113) & ((1 << 64) - 1)
                if value_114 < 0 or value_114 >= len(value_109.cells):
                    raise PortableFault(1, None)
                value_115 = value_109.cells[value_114]
                value_115 = value_115._value if not value_115._state else value_115.get()
                value_116 = local_t2p_l1976_c970d5e38d_2
                value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_107, value_115, value_116, True)
                value_118 = value_117 < 0.0
                if value_118:
                    value_119 = local_t2p_l1985_5cf8a280ac_105
                    value_120 = value_119 + 1.0
                    local_t2p_l1980_83959ea4b5_6 = value_120
                else:
                    value_121 = local_t2p_l1985_5cf8a280ac_105
                    local_t2p_l1981_c0379a5fc1_7 = value_121
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_122 = local_t2p_l1981_c0379a5fc1_7
        return value_122
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e = False
def fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e(state, local_t2p_l2131_81d0144348_0, local_t2p_l2132_a3de062bdb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e"
    if not _by_value:
        local_t2p_l2131_81d0144348_0 = local_t2p_l2131_81d0144348_0._value if not local_t2p_l2131_81d0144348_0._state else local_t2p_l2131_81d0144348_0.get()
        local_t2p_l2132_a3de062bdb_1 = local_t2p_l2132_a3de062bdb_1._value if not local_t2p_l2132_a3de062bdb_1._state else local_t2p_l2132_a3de062bdb_1.get()
    global _linked_fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e = True
    try:
        value_3 = local_t2p_l2131_81d0144348_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_3, True)
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l2131_81d0144348_0
            value_8 = value_7.tag
            value_9 = value_8 != 7
            value_6 = value_9
        if value_6:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Bind must be called on a function", True)
            return value_10
        else:
            pass
        value_11 = _Vector([], 0)
        local_t2p_l2133_a1f614e70a_11 = _Cell(value_11)
        value_13 = local_t2p_l2133_a1f614e70a_11
        value_14 = value_13
        local_t2p_l2134_d72e05915b_14 = value_14
        local_t2p_l2135_a8c0a85d66_15 = 1.0
        while True:
            value_17 = local_t2p_l2135_a8c0a85d66_15
            value_18 = local_t2p_l2132_a3de062bdb_1
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l2134_d72e05915b_14
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l2132_a3de062bdb_1
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l2135_a8c0a85d66_15
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                value_33 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_32))
                    value_34 = len(value_26.cells)
                    value_26.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_26.capacity != value_33:
                        value_26.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l2135_a8c0a85d66_15
                value_36 = value_35 + 1.0
                local_t2p_l2135_a8c0a85d66_15 = value_36
            except _Continue:
                continue
            except _Break:
                break
        value_37 = local_t2p_l2131_81d0144348_0
        if value_37.tag != 7:
            raise PortableFault(1, None)
        value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_38, True)
        value_40 = local_t2p_l2131_81d0144348_0
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l2132_a3de062bdb_1
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_42, 0.0, True)
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l2134_d72e05915b_14
        value_46 = _Cell(value_45)
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(6, [value_41, value_44, value_46])
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_39, value_47, True)
        local_t2p_l2136_a5b7911545_48 = value_48
        local_t2p_l2137_bb41b57ae8_49 = 0.0
        value_51 = local_t2p_l2131_81d0144348_0
        value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_51, "length", True)
        if value_52:
            value_53 = local_t2p_l2131_81d0144348_0
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "length", True)
            local_t2p_l2138_70ba8f31e4_54 = value_54
            value_56 = local_t2p_l2138_70ba8f31e4_54
            value_57 = value_56.tag
            value_58 = value_57 == 3
            if value_58:
                value_59 = local_t2p_l2138_70ba8f31e4_54
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_59, True)
                local_t2p_l2139_af7692fc3a_60 = value_60
                value_62 = local_t2p_l2139_af7692fc3a_60
                value_63 = local_t2p_l2134_d72e05915b_14
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63._value if not value_63._state else value_63.get()
                value_65 = len(value_64.cells)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = float(value_66)
                value_68 = value_62 - value_67
                local_t2p_l2137_bb41b57ae8_49 = value_68
                value_69 = local_t2p_l2137_bb41b57ae8_49
                value_70 = value_69 < 0.0
                if value_70:
                    local_t2p_l2137_bb41b57ae8_49 = 0.0
                else:
                    pass
            else:
                pass
        else:
            pass
        value_71 = local_t2p_l2131_81d0144348_0
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "name", True)
        local_t2p_l2140_a332380b36_72 = value_72
        value_74 = local_t2p_l2136_a5b7911545_48
        value_75 = local_t2p_l2140_a332380b36_72
        value_76 = value_75.tag
        value_77 = value_76 == 4
        if value_77:
            value_79 = local_t2p_l2140_a332380b36_72
            if value_79.tag != 4:
                raise PortableFault(1, None)
            value_80 = (value_79._payload[0] if type(value_79._payload) is tuple else value_79._payload[0].get())
            value_78 = value_80
        else:
            value_78 = ""
        value_81 = "bound " + value_78
        value_82 = local_t2p_l2137_bb41b57ae8_49
        value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_74, value_81, value_82, True)
        value_84 = local_t2p_l2136_a5b7911545_48
        value_85 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_84, True)
        return value_85
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453 = False
def fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, local_t2p_l2240_ef94eb23d6_0, local_t2p_l2241_fc2f39dc5b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453"
    if not _by_value:
        local_t2p_l2240_ef94eb23d6_0 = local_t2p_l2240_ef94eb23d6_0._value if not local_t2p_l2240_ef94eb23d6_0._state else local_t2p_l2240_ef94eb23d6_0.get()
        local_t2p_l2241_fc2f39dc5b_1 = local_t2p_l2241_fc2f39dc5b_1._value if not local_t2p_l2241_fc2f39dc5b_1._state else local_t2p_l2241_fc2f39dc5b_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453 = True
    try:
        value_3 = local_t2p_l2240_ef94eb23d6_0
        value_4 = local_t2p_l2241_fc2f39dc5b_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, value_4, True)
        local_t2p_l2242_5801068fa5_5 = value_5
        value_7 = local_t2p_l2242_5801068fa5_5
        value_8 = value_7.tag
        value_9 = value_8 == 0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l2242_5801068fa5_5
            value_12 = value_11.tag
            value_13 = value_12 == 1
            value_10 = value_13
        if value_10:
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_14
        else:
            pass
        value_15 = local_t2p_l2242_5801068fa5_5
        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_15, True)
        value_17 = not (value_16)
        if value_17:
            value_18 = local_t2p_l2241_fc2f39dc5b_1
            value_19 = value_18 == "apply"
            value_20 = value_19
            if not value_19:
                value_21 = local_t2p_l2241_fc2f39dc5b_1
                value_22 = value_21 == "construct"
                value_20 = value_22
            if value_20:
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: noncallable Proxy call/construct traps need original callsite diagnostics", True)
                return value_23
            else:
                pass
            value_24 = local_t2p_l2242_5801068fa5_5
            value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_24, True)
            value_26 = "'" + value_25
            value_27 = value_26 + "' returned for property '"
            value_28 = local_t2p_l2241_fc2f39dc5b_1
            value_29 = value_27 + value_28
            value_30 = value_29 + "' of object '"
            value_31 = local_t2p_l2240_ef94eb23d6_0
            value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_31, True)
            value_33 = value_30 + value_32
            value_34 = value_33 + "' is not a function"
            value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34, True)
            return value_35
        else:
            pass
        value_36 = local_t2p_l2242_5801068fa5_5
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c = False
def fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arraySome_204465____a05551b1de(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arraySome_204465____a05551b1de, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arraySome_204465____a05551b1de), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "some", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57 = False
def fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "every", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe = False
def fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arraySplice_211067____638857031e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arraySplice_211067____638857031e, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arraySplice_211067____638857031e), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "splice", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6 = False
def fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIncludes_168433____eb61735262), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "includes", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275020____23d441593d = False
def fn_t2p_rt_core_ts_t2p_top_275020____23d441593d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275020____23d441593d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275020____23d441593d, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275020____23d441593d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275020____23d441593d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadEnd_172810____8d23952c1c), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "padEnd", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d = False
def fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toWellFormed", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f = False
def fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, local_t2p_l2440_51d05a4ade_0, local_t2p_l2441_ef1319cc27_1, local_t2p_l2442_d1de26613c_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f"
    if not _by_value:
        local_t2p_l2440_51d05a4ade_0 = local_t2p_l2440_51d05a4ade_0._value if not local_t2p_l2440_51d05a4ade_0._state else local_t2p_l2440_51d05a4ade_0.get()
        local_t2p_l2441_ef1319cc27_1 = local_t2p_l2441_ef1319cc27_1._value if not local_t2p_l2441_ef1319cc27_1._state else local_t2p_l2441_ef1319cc27_1.get()
        local_t2p_l2442_d1de26613c_2 = local_t2p_l2442_d1de26613c_2._value if not local_t2p_l2442_d1de26613c_2._state else local_t2p_l2442_d1de26613c_2.get()
    global _linked_fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f = True
    try:
        value_4 = local_t2p_l2442_d1de26613c_2
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4, True)
        value_6 = local_t2p_l2440_51d05a4ade_0
        value_7 = local_t2p_l2441_ef1319cc27_1
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsBuiltinIteration_10445__8728f6046b(value_6, 0.0, value_7, False)
        local_t2p_l2443_fea6db5a37_8 = _Cell(value_8)
        value_10 = local_t2p_l2443_fea6db5a37_8
        value_11 = value_10
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(27, (value_12,))
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_13, True)
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_14, True)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603 = False
def fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, local_t2p_l2517_e2a291c2ea_0, local_t2p_l2518_949e473cf3_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603"
    if not _by_value:
        local_t2p_l2517_e2a291c2ea_0 = local_t2p_l2517_e2a291c2ea_0._value if not local_t2p_l2517_e2a291c2ea_0._state else local_t2p_l2517_e2a291c2ea_0.get()
        local_t2p_l2518_949e473cf3_1 = local_t2p_l2518_949e473cf3_1._value if not local_t2p_l2518_949e473cf3_1._state else local_t2p_l2518_949e473cf3_1.get()
    global _linked_fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603 = True
    try:
        value_3 = local_t2p_l2517_e2a291c2ea_0
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_6 = local_t2p_l2518_949e473cf3_1
            value_7 = local_t2p_l2517_e2a291c2ea_0
            if value_7.tag != 4:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            value_9 = len(value_8)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 < value_11
            if value_12:
                value_14 = local_t2p_l2518_949e473cf3_1
                value_13 = value_14
            else:
                value_15 = -(1.0)
                value_13 = value_15
            return value_13
        else:
            pass
        value_16 = local_t2p_l2517_e2a291c2ea_0
        value_17 = value_16.tag
        value_18 = value_17 == 7
        if value_18:
            value_19 = local_t2p_l2517_e2a291c2ea_0
            if value_19.tag != 7:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
            value_23 = _storage._copy_f170232bf178d6(value_22, False)
            local_t2p_l2519_b42d282cda_23 = value_23
            value_25 = local_t2p_l2519_b42d282cda_23
            value_26 = _storage._read_tag_f170232bf178d6(value_25, None)
            value_27 = value_26 == 26
            if value_27:
                value_28 = local_t2p_l2519_b42d282cda_23
                if value_28.tag != 26:
                    raise PortableFault(1, None)
                value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                local_t2p_l2520_16dbdfcc6a_29 = value_29
                value_31 = None
                try:
                    value_33 = local_t2p_l2520_16dbdfcc6a_29
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(3).value = True
                value_36 = local_t2p_l2520_16dbdfcc6a_29
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                value_39 = local_t2p_l2520_16dbdfcc6a_29
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                value_42 = _Vector([], 0)
                local_t2p_l2521_f60809a409_42 = _Cell(value_42)
                value_44 = local_t2p_l2521_f60809a409_42
                value_45 = value_44
                value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_38, value_41, value_45, True)
                local_t2p_l2522_df9b567791_46 = value_46
                value_48 = local_t2p_l2522_df9b567791_46
                value_49 = value_48.tag
                value_50 = value_49 != 7
                if value_50:
                    value_51 = local_t2p_l2522_df9b567791_46
                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_51, True)
                    value_53 = value_52 + " is not an object"
                    value_54 = "Iterator result " + value_53
                    value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_54, True)
                    value_56 = -(1.0)
                    return value_56
                else:
                    pass
                value_57 = local_t2p_l2522_df9b567791_46
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "done", True)
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
                if value_59:
                    value_60 = -(1.0)
                    return value_60
                else:
                    pass
                value_61 = None
                try:
                    value_63 = local_t2p_l2520_16dbdfcc6a_29
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_62 = value_64
                except PortableFault as value_65:
                    value_61 = value_65
                    value_62 = None
                value_66 = local_t2p_l2522_df9b567791_46
                if value_61 is not None:
                    raise value_61
                value_62._cell(2).value = value_66
                value_67 = None
                try:
                    value_69 = local_t2p_l2520_16dbdfcc6a_29
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_68 = value_70
                except PortableFault as value_71:
                    value_67 = value_71
                    value_68 = None
                if value_67 is not None:
                    raise value_67
                value_68._cell(3).value = False
                value_72 = local_t2p_l2518_949e473cf3_1
                return value_72
            else:
                pass
            value_73 = local_t2p_l2519_b42d282cda_23
            value_74 = _storage._read_tag_f170232bf178d6(value_73, None)
            value_75 = value_74 == 3
            if value_75:
                value_76 = local_t2p_l2518_949e473cf3_1
                value_77 = local_t2p_l2519_b42d282cda_23
                if value_77.tag != 3:
                    raise PortableFault(1, None)
                value_78 = (value_77._payload[2] if type(value_77._payload) is tuple else value_77._payload[2].get())
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                value_81 = value_76 < value_80
                if value_81:
                    value_83 = local_t2p_l2518_949e473cf3_1
                    value_82 = value_83
                else:
                    value_84 = -(1.0)
                    value_82 = value_84
                return value_82
            else:
                pass
            value_85 = local_t2p_l2519_b42d282cda_23
            value_86 = _storage._read_tag_f170232bf178d6(value_85, None)
            value_87 = value_86 == 17
            value_88 = value_87
            if not value_87:
                value_89 = local_t2p_l2519_b42d282cda_23
                value_90 = _storage._read_tag_f170232bf178d6(value_89, None)
                value_91 = value_90 == 18
                value_88 = value_91
            if value_88:
                value_92 = local_t2p_l2519_b42d282cda_23
                value_93 = _storage._read_tag_f170232bf178d6(value_92, None)
                value_94 = value_93 == 17
                if value_94:
                    value_96 = local_t2p_l2519_b42d282cda_23
                    if value_96.tag != 17:
                        raise PortableFault(1, None)
                    value_97 = (value_96._payload[0] if type(value_96._payload) is tuple else value_96._payload[0].get())
                    value_95 = value_97
                else:
                    value_98 = local_t2p_l2517_e2a291c2ea_0
                    value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setData_288620____17f18fa49d(state, value_98, True)
                    value_95 = value_99
                local_t2p_l2523_477ecb10a0_99 = value_95
                value_101 = local_t2p_l2518_949e473cf3_1
                local_t2p_l2524_9910aa2a64_101 = value_101
                while True:
                    value_103 = local_t2p_l2524_9910aa2a64_101
                    value_104 = local_t2p_l2523_477ecb10a0_99
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104._value if not value_104._state else value_104.get()
                    value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106._value if not value_106._state else value_106.get()
                    value_108 = len(value_107.cells)
                    value_109 = int(value_108) & ((1 << 64) - 1)
                    value_110 = float(value_109)
                    value_111 = value_103 < value_110
                    value_112 = value_111
                    if not value_112:
                        break
                    try:
                        value_113 = local_t2p_l2523_477ecb10a0_99
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113._value if not value_113._state else value_113.get()
                        value_115 = (value_114._fields[2].get() if value_114._addressed & (1 << 2) else value_114._fields[2])
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115._value if not value_115._state else value_115.get()
                        value_117 = local_t2p_l2524_9910aa2a64_101
                        value_118 = value_117
                        if math.isnan(value_118):
                            value_118 = 0
                        elif math.isinf(value_118):
                            value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                        else:
                            value_118 = int(value_118)
                        value_119 = int(value_118) & ((1 << 64) - 1)
                        if value_119 < 0 or value_119 >= len(value_116.cells):
                            raise PortableFault(1, None)
                        value_120 = value_116.cells[value_119]
                        value_120 = value_120._value if not value_120._state else value_120.get()
                        if value_120:
                            value_121 = local_t2p_l2524_9910aa2a64_101
                            return value_121
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_122 = local_t2p_l2524_9910aa2a64_101
                        value_123 = value_122 + 1.0
                        local_t2p_l2524_9910aa2a64_101 = value_123
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_124 = -(1.0)
                return value_124
            else:
                pass
        else:
            pass
        value_125 = local_t2p_l2517_e2a291c2ea_0
        value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_125, True)
        value_127 = value_126 + " is not iterable"
        value_128 = "" + value_127
        value_129 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_128, True)
        value_130 = -(1.0)
        return value_130
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee = False
def fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee(state, local_t2p_l2572_c284b25096_0, local_t2p_l2573_0f832ae1f2_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee"
    if not _by_value:
        local_t2p_l2572_c284b25096_0 = local_t2p_l2572_c284b25096_0._value if not local_t2p_l2572_c284b25096_0._state else local_t2p_l2572_c284b25096_0.get()
        local_t2p_l2573_0f832ae1f2_1 = local_t2p_l2573_0f832ae1f2_1._value if not local_t2p_l2573_0f832ae1f2_1._state else local_t2p_l2573_0f832ae1f2_1.get()
    global _linked_fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee = True
    try:
        value_3 = local_t2p_l2572_c284b25096_0
        value_4 = local_t2p_l2573_0f832ae1f2_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e(state, value_3, value_4, False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd = False
def fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd(state, local_t2p_l2574_1685376ba2_0, local_t2p_l2575_ec1aeecb31_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd"
    if not _by_value:
        local_t2p_l2574_1685376ba2_0 = local_t2p_l2574_1685376ba2_0._value if not local_t2p_l2574_1685376ba2_0._state else local_t2p_l2574_1685376ba2_0.get()
        local_t2p_l2575_ec1aeecb31_1 = local_t2p_l2575_ec1aeecb31_1._value if not local_t2p_l2575_ec1aeecb31_1._state else local_t2p_l2575_ec1aeecb31_1.get()
    global _linked_fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd = True
    try:
        value_3 = local_t2p_l2574_1685376ba2_0
        value_4 = local_t2p_l2575_ec1aeecb31_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e(state, value_3, value_4, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282 = False
def fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, local_t2p_l2668_88db75a495_0, local_t2p_l2669_51c0d98159_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282"
    if not _by_value:
        local_t2p_l2668_88db75a495_0 = local_t2p_l2668_88db75a495_0._value if not local_t2p_l2668_88db75a495_0._state else local_t2p_l2668_88db75a495_0.get()
        local_t2p_l2669_51c0d98159_1 = local_t2p_l2669_51c0d98159_1._value if not local_t2p_l2669_51c0d98159_1._state else local_t2p_l2669_51c0d98159_1.get()
    global _linked_fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282 = True
    try:
        value_3 = local_t2p_l2668_88db75a495_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l2668_88db75a495_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._copy_f170232bf178d6(value_9, False)
            local_t2p_l2670_63dc496705_10 = value_10
            value_12 = local_t2p_l2670_63dc496705_10
            value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
            value_14 = value_13 == 18
            if value_14:
                value_15 = local_t2p_l2670_63dc496705_10
                if value_15.tag != 18:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                return value_16
            else:
                pass
        else:
            pass
        value_17 = local_t2p_l2669_51c0d98159_1
        value_18 = value_17 + " called on incompatible receiver"
        value_19 = "Method Set.prototype." + value_18
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setClear_312250____de9b35034d = False
def fn_t2p_rt_core_ts_setClear_312250____de9b35034d(state, local_t2p_l2735_c034ba3038_0, local_t2p_l2736_cb9a03fa13_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setClear_312250____de9b35034d"
    if not _by_value:
        local_t2p_l2735_c034ba3038_0 = local_t2p_l2735_c034ba3038_0._value if not local_t2p_l2735_c034ba3038_0._state else local_t2p_l2735_c034ba3038_0.get()
    global _linked_fn_t2p_rt_core_ts_setClear_312250____de9b35034d, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setClear_312250____de9b35034d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setClear_312250____de9b35034d = True
    try:
        value_3 = local_t2p_l2735_c034ba3038_0
        value_4 = fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "clear", True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_entriesClear_307480____0354312898(state, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setValues_312865____96cec22bc5 = False
def fn_t2p_rt_core_ts_setValues_312865____96cec22bc5(state, local_t2p_l2746_7441c9b066_0, local_t2p_l2747_90802e0a88_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setValues_312865____96cec22bc5"
    if not _by_value:
        local_t2p_l2746_7441c9b066_0 = local_t2p_l2746_7441c9b066_0._value if not local_t2p_l2746_7441c9b066_0._state else local_t2p_l2746_7441c9b066_0.get()
    global _linked_fn_t2p_rt_core_ts_setValues_312865____96cec22bc5, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_setValues_312865____96cec22bc5:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_setValues_312865____96cec22bc5 = True
    try:
        value_3 = local_t2p_l2746_7441c9b066_0
        value_4 = fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "values", True)
        value_5 = local_t2p_l2746_7441c9b066_0
        value_6 = state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_5, "set-values", value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8 = False
def fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8(state, local_t2p_l2954_cbe89587fa_0, local_t2p_l2955_f5a85080ff_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8"
    if not _by_value:
        local_t2p_l2955_f5a85080ff_1 = local_t2p_l2955_f5a85080ff_1._value if not local_t2p_l2955_f5a85080ff_1._state else local_t2p_l2955_f5a85080ff_1.get()
    global _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8 = True
    try:
        value_3 = local_t2p_l2955_f5a85080ff_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l2956_fec476a979_5 = value_5
        value_7 = local_t2p_l2956_fec476a979_5
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_7, True)
        local_t2p_l2957_432cc1fd51_8 = value_8
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2958_1aef39de95_10 = value_10
        value_12 = local_t2p_l2958_1aef39de95_10
        value_13 = value_12.tag
        value_14 = value_13 != 7
        if value_14:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing descriptor result object", True)
            return value_15
        else:
            pass
        local_t2p_l2959_8b3942af24_15 = 0.0
        while True:
            value_17 = local_t2p_l2959_8b3942af24_15
            value_18 = local_t2p_l2957_432cc1fd51_8
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l2957_432cc1fd51_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l2959_8b3942af24_15
                value_28 = value_27
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                local_t2p_l2960_92b5eae8dd_30 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_33 = _Cell(value_32)
                value_34 = local_t2p_l2956_fec476a979_5
                value_35 = _Cell(value_34)
                value_36 = local_t2p_l2960_92b5eae8dd_30
                value_37 = _Cell(value_36)
                value_38 = _Vector([value_35, value_37], 2)
                local_t2p_l2961_d12fe6e4bb_38 = _Cell(value_38)
                value_40 = local_t2p_l2961_d12fe6e4bb_38
                value_41 = value_40
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_33, value_41, True)
                local_t2p_l2962_c6d30f3e06_42 = value_42
                value_44 = local_t2p_l2962_c6d30f3e06_42
                value_45 = value_44.tag
                value_46 = value_45 != 0
                if value_46:
                    value_47 = local_t2p_l2958_1aef39de95_10
                    if value_47.tag != 7:
                        raise PortableFault(1, None)
                    value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
                    value_49 = local_t2p_l2960_92b5eae8dd_30
                    value_50 = local_t2p_l2962_c6d30f3e06_42
                    value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_48, value_49, value_50, True, True, True, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_52 = local_t2p_l2959_8b3942af24_15
                value_53 = value_52 + 1.0
                local_t2p_l2959_8b3942af24_15 = value_53
            except _Continue:
                continue
            except _Break:
                break
        value_54 = local_t2p_l2958_1aef39de95_10
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5 = False
def fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, local_t2p_l3093_cf4d473430_0, local_t2p_l3094_66de9611a2_1, local_t2p_l3095_86cc3503ae_2, local_t2p_l3096_f84b64351e_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5"
    if not _by_value:
        local_t2p_l3093_cf4d473430_0 = local_t2p_l3093_cf4d473430_0._value if not local_t2p_l3093_cf4d473430_0._state else local_t2p_l3093_cf4d473430_0.get()
        local_t2p_l3094_66de9611a2_1 = local_t2p_l3094_66de9611a2_1._value if not local_t2p_l3094_66de9611a2_1._state else local_t2p_l3094_66de9611a2_1.get()
        local_t2p_l3095_86cc3503ae_2 = local_t2p_l3095_86cc3503ae_2._value if not local_t2p_l3095_86cc3503ae_2._state else local_t2p_l3095_86cc3503ae_2.get()
        local_t2p_l3096_f84b64351e_3 = local_t2p_l3096_f84b64351e_3._value if not local_t2p_l3096_f84b64351e_3._state else local_t2p_l3096_f84b64351e_3.get()
    global _linked_fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5 = True
    try:
        value_5 = local_t2p_l3094_66de9611a2_1
        value_6 = value_5.tag
        value_7 = value_6 == 3
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l3093_cf4d473430_0
            value_10 = value_9.tag
            value_11 = value_10 == 7
            value_8 = value_11
        value_12 = value_8
        if value_8:
            value_13 = local_t2p_l3093_cf4d473430_0
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 == 33
            value_12 = value_18
        if value_12:
            value_19 = local_t2p_l3093_cf4d473430_0
            value_20 = local_t2p_l3094_66de9611a2_1
            if value_20.tag != 3:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = local_t2p_l3095_86cc3503ae_2
            value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_19, value_21, value_22, True)
            return None
        else:
            pass
        value_24 = local_t2p_l3093_cf4d473430_0
        value_25 = local_t2p_l3094_66de9611a2_1
        value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3(state, value_24, value_25, False, True)
        value_27 = local_t2p_l3093_cf4d473430_0
        value_28 = local_t2p_l3094_66de9611a2_1
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_28, True)
        value_30 = local_t2p_l3095_86cc3503ae_2
        value_31 = local_t2p_l3096_f84b64351e_3
        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_27, value_29, value_30, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5 = False
def fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, local_t2p_l3126_7f01332f94_0, local_t2p_l3127_07d2b2bf3b_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5"
    if not _by_value:
        local_t2p_l3126_7f01332f94_0 = local_t2p_l3126_7f01332f94_0._value if not local_t2p_l3126_7f01332f94_0._state else local_t2p_l3126_7f01332f94_0.get()
        local_t2p_l3127_07d2b2bf3b_1 = local_t2p_l3127_07d2b2bf3b_1._value if not local_t2p_l3127_07d2b2bf3b_1._state else local_t2p_l3127_07d2b2bf3b_1.get()
    global _linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5, unit_232313f05355, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5 = True
    try:
        value_3 = local_t2p_l3126_7f01332f94_0
        local_t2p_l3128_288a314170_3 = _Cell(value_3)
        while True:
            value_5 = True
            if not value_5:
                break
            try:
                value_6 = local_t2p_l3128_288a314170_3._value if not local_t2p_l3128_288a314170_3._state else local_t2p_l3128_288a314170_3.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6._value if not value_6._state else value_6.get()
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                value_9 = _storage._read_tag_f170232bf178d6(value_8, None)
                value_10 = value_9 == 1
                if value_10:
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_11
                else:
                    pass
                value_12 = local_t2p_l3128_288a314170_3._value if not local_t2p_l3128_288a314170_3._state else local_t2p_l3128_288a314170_3.get()
                value_13 = local_t2p_l3127_07d2b2bf3b_1
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_12, value_13, True)
                local_t2p_l3129_0def057774_14 = value_14
                value_16 = local_t2p_l3129_0def057774_14
                value_17 = value_16 >= 0.0
                if value_17:
                    value_18 = local_t2p_l3128_288a314170_3._value if not local_t2p_l3128_288a314170_3._state else local_t2p_l3128_288a314170_3.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = local_t2p_l3129_0def057774_14
                    value_23 = value_22
                    if math.isnan(value_23):
                        value_23 = 0
                    elif math.isinf(value_23):
                        value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                    else:
                        value_23 = int(value_23)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    if value_24 < 0 or value_24 >= len(value_21.cells):
                        raise PortableFault(1, None)
                    value_25 = value_21.cells[value_24]
                    value_25 = value_25._value if not value_25._state else value_25.get()
                    local_t2p_l3130_8f4c83a7d4_25 = value_25
                    value_27 = local_t2p_l3130_8f4c83a7d4_25
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                    value_30 = value_29
                    if not value_29:
                        value_31 = local_t2p_l3130_8f4c83a7d4_25
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_33 = (value_32._fields[8].get() if value_32._addressed & (1 << 8) else value_32._fields[8])
                        value_34 = value_33 != ""
                        value_30 = value_34
                    if value_30:
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_35 = value_36
                    else:
                        value_37 = local_t2p_l3130_8f4c83a7d4_25
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        value_35 = value_39
                    return value_35
                else:
                    pass
                value_40 = local_t2p_l3128_288a314170_3._value if not local_t2p_l3128_288a314170_3._state else local_t2p_l3128_288a314170_3.get()
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_40, True)
                local_t2p_l3131_e1b3bfe0e1_41 = value_41
                value_43 = local_t2p_l3131_e1b3bfe0e1_41
                value_44 = value_43.tag
                value_45 = value_44 != 7
                if value_45:
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_46
                else:
                    pass
                value_47 = local_t2p_l3131_e1b3bfe0e1_41
                if value_47.tag != 7:
                    raise PortableFault(1, None)
                value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
                local_t2p_l3128_288a314170_3._value = value_48
                local_t2p_l3128_288a314170_3._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9(state, local_t2p_l3255_b5ae313434_0, local_t2p_l3256_7af833cd4c_1, local_t2p_l3257_9ebeba6641_2, local_t2p_l3258_b260416300_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unitsAre_374371____0c26f310e9"
    if not _by_value:
        local_t2p_l3255_b5ae313434_0 = local_t2p_l3255_b5ae313434_0._value if not local_t2p_l3255_b5ae313434_0._state else local_t2p_l3255_b5ae313434_0.get()
        local_t2p_l3256_7af833cd4c_1 = local_t2p_l3256_7af833cd4c_1._value if not local_t2p_l3256_7af833cd4c_1._state else local_t2p_l3256_7af833cd4c_1.get()
        local_t2p_l3257_9ebeba6641_2 = local_t2p_l3257_9ebeba6641_2._value if not local_t2p_l3257_9ebeba6641_2._state else local_t2p_l3257_9ebeba6641_2.get()
        local_t2p_l3258_b260416300_3 = local_t2p_l3258_b260416300_3._value if not local_t2p_l3258_b260416300_3._state else local_t2p_l3258_b260416300_3.get()
    try:
        value_5 = local_t2p_l3258_b260416300_3
        value_6 = value_5.encode('utf-16-le')
        def value_7(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_8 = value_7(value_6)
        local_t2p_l3259_144c9f9242_8 = _Cell(value_8)
        value_10 = local_t2p_l3259_144c9f9242_8
        value_11 = value_10
        local_t2p_l3260_453502d88b_11 = value_11
        value_13 = local_t2p_l3257_9ebeba6641_2
        value_14 = local_t2p_l3256_7af833cd4c_1
        value_15 = value_13 - value_14
        value_16 = local_t2p_l3260_453502d88b_11
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_15 != value_20
        if value_21:
            return False
        else:
            pass
        local_t2p_l3261_f34926ec41_21 = 0.0
        while True:
            value_23 = local_t2p_l3261_f34926ec41_21
            value_24 = local_t2p_l3260_453502d88b_11
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_23 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l3255_b5ae313434_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l3256_7af833cd4c_1
                value_34 = local_t2p_l3261_f34926ec41_21
                value_35 = value_33 + value_34
                value_36 = value_35
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_38 = value_32.cells[value_37]
                value_38 = value_38._value if not value_38._state else value_38.get()
                value_39 = local_t2p_l3260_453502d88b_11
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l3261_f34926ec41_21
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_44 = value_40.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                value_45 = value_38 != value_44
                if value_45:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l3261_f34926ec41_21
                value_47 = value_46 + 1.0
                local_t2p_l3261_f34926ec41_21 = value_47
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberArg_379037____9d289b7155 = False
def fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, local_t2p_l3304_8f1b7861fd_0, local_t2p_l3305_ec3a25ea52_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_numberArg_379037____9d289b7155"
    if not _by_value:
        local_t2p_l3304_8f1b7861fd_0 = local_t2p_l3304_8f1b7861fd_0._value if not local_t2p_l3304_8f1b7861fd_0._state else local_t2p_l3304_8f1b7861fd_0.get()
        local_t2p_l3305_ec3a25ea52_1 = local_t2p_l3305_ec3a25ea52_1._value if not local_t2p_l3305_ec3a25ea52_1._state else local_t2p_l3305_ec3a25ea52_1.get()
    global _linked_fn_t2p_rt_core_ts_numberArg_379037____9d289b7155, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_numberArg_379037____9d289b7155:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_numberArg_379037____9d289b7155 = True
    try:
        value_3 = local_t2p_l3304_8f1b7861fd_0
        value_4 = local_t2p_l3305_ec3a25ea52_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, value_4, True)
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a = False
def fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a(state, local_t2p_l3454_e1ee2b0f22_0, local_t2p_l3455_4a2a5aa69a_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a"
    if not _by_value:
        local_t2p_l3455_4a2a5aa69a_1 = local_t2p_l3455_4a2a5aa69a_1._value if not local_t2p_l3455_4a2a5aa69a_1._state else local_t2p_l3455_4a2a5aa69a_1.get()
    global _linked_fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a = True
    try:
        value_3 = local_t2p_l3455_4a2a5aa69a_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = 0.0
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l3455_4a2a5aa69a_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = 0.0
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        if value_14 < 0 or value_14 >= len(value_12.cells):
            raise PortableFault(1, None)
        value_15 = value_12.cells[value_14]
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_15, "number", True)
        local_t2p_l3456_e2f22c3609_16 = value_16
        value_18 = local_t2p_l3456_e2f22c3609_16
        value_19 = value_18.tag
        value_20 = value_19 == 8
        if value_20:
            value_21 = local_t2p_l3456_e2f22c3609_16
            if value_21.tag != 8:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, value_22, True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
            return value_25
        else:
            pass
        value_26 = local_t2p_l3456_e2f22c3609_16
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85 = False
def fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85"
    global _linked_fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_parseIntCache_15336____5e34ce00f5
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "parseInt", 2.0, value_5, True)
            state.global_t2p_rt_core_ts_parseIntCache_15336____5e34ce00f5.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_parseIntCache_15336____5e34ce00f5
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDelete_396741____4688717993 = False
def fn_t2p_rt_core_ts_jsDelete_396741____4688717993(state, local_t2p_l3473_7292f3eb38_0, local_t2p_l3474_a584154a04_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDelete_396741____4688717993"
    if not _by_value:
        local_t2p_l3473_7292f3eb38_0 = local_t2p_l3473_7292f3eb38_0._value if not local_t2p_l3473_7292f3eb38_0._state else local_t2p_l3473_7292f3eb38_0.get()
        local_t2p_l3474_a584154a04_1 = local_t2p_l3474_a584154a04_1._value if not local_t2p_l3474_a584154a04_1._state else local_t2p_l3474_a584154a04_1.get()
    global _linked_fn_t2p_rt_core_ts_jsDelete_396741____4688717993, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsDelete_396741____4688717993:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsDelete_396741____4688717993 = True
    try:
        value_3 = local_t2p_l3473_7292f3eb38_0
        value_4 = local_t2p_l3474_a584154a04_1
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63(state, value_3, value_4, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739 = False
def fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739"
    global _linked_fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739 = True
    _leaf_result = None
    value_1 = state.global_t2p_rt_core_ts_realmJobCursor_404596____297e2ffefb
    value_1 = value_1._value if not value_1._state else value_1.get()
    value_2 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7
    value_2 = value_2._value if not value_2._state else value_2.get()
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = len(value_3.cells)
    value_5 = int(value_4) & ((1 << 64) - 1)
    value_6 = float(value_5)
    value_7 = value_1 < value_6
    _leaf_result = value_7
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6 = False
def fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6"
    global _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed
        value_1 = value_1._value if not value_1._state else value_1.get()
        if value_1:
            return None
        else:
            pass
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
        local_t2p_l3560_2dabadeb34_2 = 0.0
        while True:
            value_4 = local_t2p_l3560_2dabadeb34_2
            value_5 = state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765
            value_5 = value_5._value if not value_5._state else value_5.get()
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = state.global_t2p_rt_core_ts_realmJobFinalizers_404650_f745d10765
                value_12 = value_12._value if not value_12._state else value_12.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l3560_2dabadeb34_2
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_19 = local_t2p_l3560_2dabadeb34_2
                value_20 = value_19 + 1.0
                local_t2p_l3560_2dabadeb34_2 = value_20
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d = False
def fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d(state, local_t2p_l3594_412c319140_0, local_t2p_l3595_342de6727a_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d"
    if not _by_value:
        local_t2p_l3595_342de6727a_1 = local_t2p_l3595_342de6727a_1._value if not local_t2p_l3595_342de6727a_1._state else local_t2p_l3595_342de6727a_1.get()
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d = True
    try:
        value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state)
        value_4 = local_t2p_l3595_342de6727a_1
        value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_referenceErrorClassCache__60644a8175 = False
def fn_t2p_rt_core_ts_referenceErrorClassCache__60644a8175(state):
    "Generated function: fn_t2p_rt_core_ts_referenceErrorClassCache__60644a8175"
    global _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__60644a8175, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__60644a8175:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_referenceErrorClassCache__60644a8175 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_objectGlobalCache_15008___715f5c98c7 = False
def fn_t2p_rt_core_ts_objectGlobalCache_15008___715f5c98c7(state):
    "Generated function: fn_t2p_rt_core_ts_objectGlobalCache_15008___715f5c98c7"
    global _linked_fn_t2p_rt_core_ts_objectGlobalCache_15008___715f5c98c7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectGlobalCache_15008___715f5c98c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectGlobalCache_15008___715f5c98c7 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_numberGlobalCache_15170___188c7a686a = False
def fn_t2p_rt_core_ts_numberGlobalCache_15170___188c7a686a(state):
    "Generated function: fn_t2p_rt_core_ts_numberGlobalCache_15170___188c7a686a"
    global _linked_fn_t2p_rt_core_ts_numberGlobalCache_15170___188c7a686a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberGlobalCache_15170___188c7a686a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberGlobalCache_15170___188c7a686a = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9 = False
def fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9(state):
    "Generated function: fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9"
    global _linked_fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = ""
        def value_5():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc), (state, ))
        value_6 = value_5()
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (value_4, value_7,))
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintGlobalCache_139247__0ee2f9507c = False
def fn_t2p_rt_core_ts_bigintGlobalCache_139247__0ee2f9507c(state):
    "Generated function: fn_t2p_rt_core_ts_bigintGlobalCache_139247__0ee2f9507c"
    global _linked_fn_t2p_rt_core_ts_bigintGlobalCache_139247__0ee2f9507c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintGlobalCache_139247__0ee2f9507c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintGlobalCache_139247__0ee2f9507c = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716 = False
def fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_271245_done___ini_2d86271716 = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971 = False
def fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_271386_done___ini_7a514ac971 = True
    try:
        value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_271386____51222d7288(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e = False
def fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_272295_done___ini_298cc5b56e = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b = False
def fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_273572_done___ini_327301272b = True
    try:
        value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683 = False
def fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b = False
def fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_274860_done___ini_8056ec194b = True
    try:
        value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053 = False
def fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053 = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_275265____039f034eba(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a = False
def fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a = True
    try:
        value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_275369____d5662444c2(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732 = False
def fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732 = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454 = False
def fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275971____da609a603c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_nextCollectionHash_303859_909d4de066(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_nextCollectionHash_303859_909d4de066"
    _leaf_result = None
    _leaf_result = 0.0
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4 = False
def fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_408565_done___ini_ed35b0d9b4 = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_408565____540c78693f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c = False
def fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_409189_done___ini_8333f2b40c = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
