# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5 = False
def fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, local_t2p_l30_f4b3324412_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
    global _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5 = True
    try:
        value_2 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6
        value_2 = value_2._value if not value_2._state else value_2.get()
        local_t2p_l31_c45a39a612_2 = value_2
        value_4 = local_t2p_l30_f4b3324412_0
        state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = value_4
        value_5 = local_t2p_l31_c45a39a612_2
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29 = False
def fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, local_t2p_l69_b7c6e616fa_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
    global _linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29 = True
    _leaf_result = None
    value_2 = local_t2p_l69_b7c6e616fa_0
    value_3 = value_2
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_3,))
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345 = False
def fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, local_t2p_l70_df915044d4_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
    global _linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345 = True
    _leaf_result = None
    value_2 = local_t2p_l70_df915044d4_0
    value_3 = value_2
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_3,))
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8 = False
def fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, local_t2p_l136_ae846fa7aa_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
        local_t2p_l136_ae846fa7aa_4 = local_t2p_l136_ae846fa7aa_4._value if not local_t2p_l136_ae846fa7aa_4._state else local_t2p_l136_ae846fa7aa_4.get()
    global _linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8 = True
    try:
        value_6 = local_t2p_l132_5f21fb8a24_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            return None
        else:
            pass
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l137_81d478ef98_9 = value_9
        value_11 = local_t2p_l132_5f21fb8a24_0
        if value_11.tag != 7:
            raise PortableFault(1, None)
        value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = local_t2p_l133_93c8fd8dd5_1
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = local_t2p_l137_81d478ef98_9
        value_20 = local_t2p_l137_81d478ef98_9
        value_21 = local_t2p_l137_81d478ef98_9
        value_22 = local_t2p_l135_096085a258_3
        value_23 = local_t2p_l136_ae846fa7aa_4
        value_24 = local_t2p_l135_096085a258_3
        value_25 = not (value_24)
        value_26 = local_t2p_l134_a802cd0be7_2
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_18, value_19, value_20, value_21, value_22, value_23, value_25, True, value_26)
        local_t2p_l138_ca7e7b6362_27 = _Cell(value_27)
        value_29 = local_t2p_l138_ca7e7b6362_27
        value_30 = value_29
        value_31 = value_15.capacity
        try:
            value_15.cells.append(_Cell(value_30))
            value_32 = len(value_15.cells)
            value_15.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
            if value_15.capacity != value_31:
                value_15.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931 = False
def fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
    global _linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931 = True
    try:
        value_3 = local_t2p_l205_1523613f66_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
        value_6 = value_5 != ""
        if value_6:
            value_7 = local_t2p_l204_5d2babe075_0
            value_8 = local_t2p_l205_1523613f66_1
            value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_7, value_8, True)
        else:
            pass
        value_10 = local_t2p_l205_1523613f66_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[8].get() if value_11._addressed & (1 << 8) else value_11._fields[8])
        value_13 = value_12 != ""
        if value_13:
            value_14 = local_t2p_l205_1523613f66_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[8].get() if value_15._addressed & (1 << 8) else value_15._fields[8])
            value_17 = value_16 + " needs its original builtin value protocol"
            value_18 = "t2p: " + value_17
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l204_5d2babe075_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
        value_23 = _storage._copy_f170232bf178d6(value_22, False)
        local_t2p_l206_5d7f623191_23 = value_23
        value_25 = local_t2p_l206_5d7f623191_23
        value_26 = _storage._read_tag_f170232bf178d6(value_25, None)
        value_27 = value_26 == 31
        value_28 = value_27
        if value_27:
            value_29 = local_t2p_l205_1523613f66_1
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
            value_32 = value_31.tag
            value_33 = value_32 == 4
            value_28 = value_33
        if value_28:
            value_34 = local_t2p_l204_5d2babe075_0
            value_35 = local_t2p_l205_1523613f66_1
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
            if value_37.tag != 4:
                raise PortableFault(1, None)
            value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, value_34, value_38, True)
            local_t2p_l207_f203ca8f52_39 = value_39
            value_41 = local_t2p_l207_f203ca8f52_39
            value_42 = value_41 >= 0.0
            if value_42:
                value_43 = local_t2p_l206_5d7f623191_23
                if value_43.tag != 31:
                    raise PortableFault(1, None)
                value_44 = (value_43._payload[0] if type(value_43._payload) is tuple else value_43._payload[0].get())
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l207_f203ca8f52_39
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_49 = value_45.cells[value_48]
                value_49 = value_49._value if not value_49._state else value_49.get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.invoke()
                return value_52
            else:
                pass
        else:
            pass
        value_53 = local_t2p_l205_1523613f66_1
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657 = False
def fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, local_t2p_l314_1c638b37ab_0, local_t2p_l315_124c45f2b1_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657"
    if not _by_value:
        local_t2p_l314_1c638b37ab_0 = local_t2p_l314_1c638b37ab_0._value if not local_t2p_l314_1c638b37ab_0._state else local_t2p_l314_1c638b37ab_0.get()
        local_t2p_l315_124c45f2b1_1 = local_t2p_l315_124c45f2b1_1._value if not local_t2p_l315_124c45f2b1_1._state else local_t2p_l315_124c45f2b1_1.get()
    global _linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657 = True
    try:
        value_3 = local_t2p_l314_1c638b37ab_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_3, True)
        if value_4:
            value_5 = "function"
        else:
            value_5 = "object"
        local_t2p_l316_152145f1e3_5 = value_5
        value_7 = local_t2p_l315_124c45f2b1_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_7, True)
        value_9 = value_8 + "' of "
        value_10 = "Cannot assign to read only property '" + value_9
        value_11 = local_t2p_l316_152145f1e3_5
        value_12 = value_11 + " '"
        value_13 = local_t2p_l314_1c638b37ab_0
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_13, True)
        value_15 = value_14 + "'"
        value_16 = value_12 + value_15
        value_17 = value_10 + value_16
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0 = False
def fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0(state, local_t2p_l620_e3a4465859_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0"
    if not _by_value:
        local_t2p_l620_e3a4465859_0 = local_t2p_l620_e3a4465859_0._value if not local_t2p_l620_e3a4465859_0._state else local_t2p_l620_e3a4465859_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, False, True)
        local_t2p_l621_978a7447ec_2 = value_2
        value_4 = local_t2p_l621_978a7447ec_2
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = local_t2p_l621_978a7447ec_2
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            value_9 = local_t2p_l620_e3a4465859_0
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_8, "prototype", value_9, False, False, True, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422 = False
def fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422(state, local_t2p_l637_47b830c661_0, local_t2p_l638_6444e06f1d_1):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422"
    global _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native allocating super constructors need the derived this/newTarget protocol", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df = False
def fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, local_t2p_l687_bc56bf406b_0, local_t2p_l688_493fa9e565_1, local_t2p_l689_b1b645e8d3_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df"
    if not _by_value:
        local_t2p_l687_bc56bf406b_0 = local_t2p_l687_bc56bf406b_0._value if not local_t2p_l687_bc56bf406b_0._state else local_t2p_l687_bc56bf406b_0.get()
        local_t2p_l688_493fa9e565_1 = local_t2p_l688_493fa9e565_1._value if not local_t2p_l688_493fa9e565_1._state else local_t2p_l688_493fa9e565_1.get()
        local_t2p_l689_b1b645e8d3_2 = local_t2p_l689_b1b645e8d3_2._value if not local_t2p_l689_b1b645e8d3_2._state else local_t2p_l689_b1b645e8d3_2.get()
    global _linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df = True
    try:
        value_4 = local_t2p_l687_bc56bf406b_0
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = local_t2p_l687_bc56bf406b_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._copy_f170232bf178d6(value_10, False)
            local_t2p_l690_e5fb00f723_11 = value_11
            value_13 = local_t2p_l690_e5fb00f723_11
            value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
            value_15 = value_14 == 1
            value_16 = value_15
            if value_15:
                value_17 = local_t2p_l690_e5fb00f723_11
                if value_17.tag != 1:
                    raise PortableFault(1, None)
                value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                value_16 = value_20
            if value_16:
                value_21 = local_t2p_l687_bc56bf406b_0
                value_22 = local_t2p_l688_493fa9e565_1
                value_23 = local_t2p_l689_b1b645e8d3_2
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb(state, value_21, value_22, value_23, True)
                return value_24
            else:
                pass
            value_25 = local_t2p_l690_e5fb00f723_11
            value_26 = _storage._read_tag_f170232bf178d6(value_25, None)
            value_27 = value_26 == 4
            if value_27:
                value_28 = local_t2p_l690_e5fb00f723_11
                if value_28.tag != 4:
                    raise PortableFault(1, None)
                value_29 = (value_28._payload[1] if type(value_28._payload) is tuple else value_28._payload[1].get())
                value_30 = local_t2p_l688_493fa9e565_1
                value_31 = local_t2p_l689_b1b645e8d3_2
                if value_29 is None:
                    raise PortableFault(1, None)
                value_32 = value_29.invoke(value_30, value_31)
                return value_32
            else:
                pass
            value_33 = local_t2p_l690_e5fb00f723_11
            value_34 = _storage._read_tag_f170232bf178d6(value_33, None)
            value_35 = value_34 == 5
            if value_35:
                value_36 = local_t2p_l687_bc56bf406b_0
                value_37 = local_t2p_l690_e5fb00f723_11
                if value_37.tag != 5:
                    raise PortableFault(1, None)
                value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(value_36, value_38, False, value_39)
                local_t2p_l691_23161ab220_40 = _Cell(value_40)
                value_42 = local_t2p_l691_23161ab220_40
                value_43 = value_42
                local_t2p_l692_134db50d7d_43 = value_43
                value_45 = local_t2p_l692_134db50d7d_43
                value_46 = local_t2p_l690_e5fb00f723_11
                if value_46.tag != 5:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[1] if type(value_46._payload) is tuple else value_46._payload[1].get())
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_49 = local_t2p_l688_493fa9e565_1
                value_50 = local_t2p_l689_b1b645e8d3_2
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a(state, value_45, value_47, value_48, value_49, value_50, True)
                value_52 = local_t2p_l692_134db50d7d_43
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                return value_54
            else:
                pass
            value_55 = local_t2p_l690_e5fb00f723_11
            value_56 = _storage._read_tag_f170232bf178d6(value_55, None)
            value_57 = value_56 == 6
            if value_57:
                value_58 = local_t2p_l690_e5fb00f723_11
                if value_58.tag != 6:
                    raise PortableFault(1, None)
                value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                value_60 = local_t2p_l690_e5fb00f723_11
                if value_60.tag != 6:
                    raise PortableFault(1, None)
                value_61 = (value_60._payload[1] if type(value_60._payload) is tuple else value_60._payload[1].get())
                value_62 = local_t2p_l690_e5fb00f723_11
                if value_62.tag != 6:
                    raise PortableFault(1, None)
                value_63 = (value_62._payload[2] if type(value_62._payload) is tuple else value_62._payload[2].get())
                value_64 = local_t2p_l689_b1b645e8d3_2
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9(state, value_63, value_64, True)
                value_66 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_59, value_61, value_65, True)
                return value_66
            else:
                pass
            value_67 = local_t2p_l690_e5fb00f723_11
            value_68 = _storage._read_tag_f170232bf178d6(value_67, None)
            value_69 = value_68 == 7
            if value_69:
                value_70 = local_t2p_l690_e5fb00f723_11
                if value_70.tag != 7:
                    raise PortableFault(1, None)
                value_71 = (value_70._payload[1] if type(value_70._payload) is tuple else value_70._payload[1].get())
                value_72 = local_t2p_l688_493fa9e565_1
                value_73 = local_t2p_l689_b1b645e8d3_2
                if value_71 is None:
                    raise PortableFault(1, None)
                value_74 = value_71.invoke(value_72, value_73)
                return value_74
            else:
                pass
            value_75 = local_t2p_l690_e5fb00f723_11
            value_76 = _storage._read_tag_f170232bf178d6(value_75, None)
            value_77 = value_76 == 8
            if value_77:
                value_78 = local_t2p_l690_e5fb00f723_11
                if value_78.tag != 8:
                    raise PortableFault(1, None)
                value_79 = (value_78._payload[0] if type(value_78._payload) is tuple else value_78._payload[0].get())
                value_80 = local_t2p_l687_bc56bf406b_0
                value_81 = local_t2p_l689_b1b645e8d3_2
                value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19(state, value_79, value_80, value_81, True)
                return value_82
            else:
                pass
            value_83 = local_t2p_l690_e5fb00f723_11
            value_84 = _storage._read_tag_f170232bf178d6(value_83, None)
            value_85 = value_84 == 9
            if value_85:
                value_86 = local_t2p_l690_e5fb00f723_11
                if value_86.tag != 9:
                    raise PortableFault(1, None)
                value_87 = (value_86._payload[1] if type(value_86._payload) is tuple else value_86._payload[1].get())
                value_88 = local_t2p_l688_493fa9e565_1
                value_89 = local_t2p_l689_b1b645e8d3_2
                if value_87 is None:
                    raise PortableFault(1, None)
                value_90 = value_87.invoke(value_88, value_89)
                return value_90
            else:
                pass
            value_91 = local_t2p_l690_e5fb00f723_11
            value_92 = _storage._read_tag_f170232bf178d6(value_91, None)
            value_93 = value_92 == 10
            if value_93:
                value_94 = local_t2p_l690_e5fb00f723_11
                if value_94.tag != 10:
                    raise PortableFault(1, None)
                value_95 = (value_94._payload[1] if type(value_94._payload) is tuple else value_94._payload[1].get())
                value_96 = local_t2p_l688_493fa9e565_1
                value_97 = local_t2p_l689_b1b645e8d3_2
                if value_95 is None:
                    raise PortableFault(1, None)
                value_98 = value_95.invoke(value_96, value_97)
                return value_98
            else:
                pass
            value_99 = local_t2p_l690_e5fb00f723_11
            value_100 = _storage._read_tag_f170232bf178d6(value_99, None)
            value_101 = value_100 == 11
            if value_101:
                value_102 = local_t2p_l687_bc56bf406b_0
                value_103 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb
                value_103 = value_103._value if not value_103._state else value_103.get()
                value_104 = _storage._equal_e18b50ad06c684(value_102, value_103)
                value_105 = value_104
                if not value_104:
                    value_106 = local_t2p_l687_bc56bf406b_0
                    value_107 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486
                    value_107 = value_107._value if not value_107._state else value_107.get()
                    value_108 = _storage._equal_e18b50ad06c684(value_106, value_107)
                    value_105 = value_108
                value_109 = value_105
                if not value_105:
                    value_110 = local_t2p_l687_bc56bf406b_0
                    value_111 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35
                    value_111 = value_111._value if not value_111._state else value_111.get()
                    value_112 = _storage._equal_e18b50ad06c684(value_110, value_111)
                    value_109 = value_112
                value_113 = value_109
                if not value_109:
                    value_114 = local_t2p_l687_bc56bf406b_0
                    value_115 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e
                    value_115 = value_115._value if not value_115._state else value_115.get()
                    value_116 = _storage._equal_e18b50ad06c684(value_114, value_115)
                    value_113 = value_116
                value_117 = value_113
                if not value_113:
                    value_118 = local_t2p_l687_bc56bf406b_0
                    value_119 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019
                    value_119 = value_119._value if not value_119._state else value_119.get()
                    value_120 = _storage._equal_e18b50ad06c684(value_118, value_119)
                    value_117 = value_120
                if value_117:
                    value_121 = local_t2p_l687_bc56bf406b_0
                    value_122 = local_t2p_l689_b1b645e8d3_2
                    value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_121, value_122, True)
                    return value_123
                else:
                    pass
                value_124 = local_t2p_l690_e5fb00f723_11
                if value_124.tag != 11:
                    raise PortableFault(1, None)
                value_125 = (value_124._payload[0] if type(value_124._payload) is tuple else value_124._payload[0].get())
                value_126 = value_125 + " cannot be invoked without 'new'"
                value_127 = "Class constructor " + value_126
                value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_127, True)
                return value_128
            else:
                pass
        else:
            pass
        value_129 = local_t2p_l687_bc56bf406b_0
        value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_129, True)
        value_131 = value_130 + " is not a function"
        value_132 = "" + value_131
        value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_132, True)
        return value_133
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, local_t2p_l793_344a959441_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0"
    if not _by_value:
        local_t2p_l793_344a959441_0 = local_t2p_l793_344a959441_0._value if not local_t2p_l793_344a959441_0._state else local_t2p_l793_344a959441_0.get()
    try:
        value_2 = local_t2p_l793_344a959441_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l793_344a959441_0
        if value_5.tag != 7:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._read_tag_f170232bf178d6(value_8, None)
        value_10 = value_9 == 1
        if value_10:
            value_11 = local_t2p_l793_344a959441_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            if value_14.tag != 1:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
            return value_17
        else:
            pass
        value_18 = local_t2p_l793_344a959441_0
        if value_18.tag != 7:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
        value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
        value_23 = value_22 == 6
        if value_23:
            value_24 = local_t2p_l793_344a959441_0
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
            if value_27.tag != 6:
                raise PortableFault(1, None)
            value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
            value_29 = fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_28, True)
            return value_29
        else:
            pass
        value_30 = local_t2p_l793_344a959441_0
        if value_30.tag != 7:
            raise PortableFault(1, None)
        value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
        value_34 = _storage._read_tag_f170232bf178d6(value_33, None)
        value_35 = value_34 == 5
        if value_35:
            value_36 = local_t2p_l793_344a959441_0
            if value_36.tag != 7:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
            if value_39.tag != 5:
                raise PortableFault(1, None)
            value_40 = (value_39._payload[2] if type(value_39._payload) is tuple else value_39._payload[2].get())
            return value_40
        else:
            pass
        value_41 = local_t2p_l793_344a959441_0
        if value_41.tag != 7:
            raise PortableFault(1, None)
        value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
        value_45 = _storage._read_tag_f170232bf178d6(value_44, None)
        value_46 = value_45 == 11
        value_47 = value_46
        if not value_46:
            value_48 = local_t2p_l793_344a959441_0
            if value_48.tag != 7:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
            value_52 = _storage._read_tag_f170232bf178d6(value_51, None)
            value_53 = value_52 == 10
            value_47 = value_53
        value_54 = value_47
        if not value_47:
            value_55 = local_t2p_l793_344a959441_0
            if value_55.tag != 7:
                raise PortableFault(1, None)
            value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = (value_57._fields[6].get() if value_57._addressed & (1 << 6) else value_57._fields[6])
            value_59 = _storage._read_tag_f170232bf178d6(value_58, None)
            value_60 = value_59 == 8
            value_54 = value_60
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35 = False
def fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35(state, local_t2p_l897_3dd52b6d85_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35"
    if not _by_value:
        local_t2p_l897_3dd52b6d85_0 = local_t2p_l897_3dd52b6d85_0._value if not local_t2p_l897_3dd52b6d85_0._state else local_t2p_l897_3dd52b6d85_0.get()
    global _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35 = True
    try:
        value_2 = local_t2p_l897_3dd52b6d85_0
        value_3 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af = False
def fn_t2p_rt_core_ts_symbolCall_120790____452e4679af(state, local_t2p_l903_d57d2019b6_0, local_t2p_l904_e7b9d7ae21_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolCall_120790____452e4679af"
    if not _by_value:
        local_t2p_l904_e7b9d7ae21_1 = local_t2p_l904_e7b9d7ae21_1._value if not local_t2p_l904_e7b9d7ae21_1._state else local_t2p_l904_e7b9d7ae21_1.get()
    global _linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af = True
    try:
        value_3 = local_t2p_l904_e7b9d7ae21_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l905_9650a0a178_4 = value_4
        value_6 = local_t2p_l905_9650a0a178_4
        value_7 = value_6.tag
        value_8 = value_7 == 0
        if value_8:
            value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, False, "", False, True)
            value_9 = value_10
        else:
            value_11 = local_t2p_l905_9650a0a178_4
            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_11, True)
            value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, True, value_12, False, True)
            value_9 = value_13
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2 = False
def fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, local_t2p_l957_c869e195b8_0, local_t2p_l958_98f1915cd5_1, local_t2p_l959_2bb5b029e5_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2"
    if not _by_value:
        local_t2p_l957_c869e195b8_0 = local_t2p_l957_c869e195b8_0._value if not local_t2p_l957_c869e195b8_0._state else local_t2p_l957_c869e195b8_0.get()
        local_t2p_l958_98f1915cd5_1 = local_t2p_l958_98f1915cd5_1._value if not local_t2p_l958_98f1915cd5_1._state else local_t2p_l958_98f1915cd5_1.get()
        local_t2p_l959_2bb5b029e5_2 = local_t2p_l959_2bb5b029e5_2._value if not local_t2p_l959_2bb5b029e5_2._state else local_t2p_l959_2bb5b029e5_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2 = True
    try:
        value_4 = local_t2p_l957_c869e195b8_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot define a property on a non-object", True)
            return None
        else:
            pass
        value_8 = local_t2p_l958_98f1915cd5_1
        value_9 = value_8.tag
        value_10 = value_9 == 4
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l958_98f1915cd5_1
            value_13 = value_12.tag
            value_14 = value_13 == 6
            value_11 = value_14
        value_15 = value_11
        if value_11:
            value_16 = local_t2p_l957_c869e195b8_0
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = local_t2p_l958_98f1915cd5_1
            value_19 = local_t2p_l959_2bb5b029e5_2
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1(state, value_17, value_18, value_19, True)
            value_15 = value_20
        if value_15:
            return None
        else:
            pass
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_22, True)
        value_24 = fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_23, True)
        local_t2p_l960_822107ecc4_24 = value_24
        value_26 = local_t2p_l960_822107ecc4_24
        value_27 = local_t2p_l959_2bb5b029e5_2
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "value", value_27, True)
        value_29 = local_t2p_l960_822107ecc4_24
        value_30 = True
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "writable", value_31, True)
        value_33 = local_t2p_l960_822107ecc4_24
        value_34 = True
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "enumerable", value_35, True)
        value_37 = local_t2p_l960_822107ecc4_24
        value_38 = True
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, "configurable", value_39, True)
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l957_c869e195b8_0
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l958_98f1915cd5_1
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l960_822107ecc4_24
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_44, value_46, value_48], 3)
        local_t2p_l961_2d46d8b4ae_49 = _Cell(value_49)
        value_51 = local_t2p_l961_2d46d8b4ae_49
        value_52 = value_51
        value_53 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, value_42, value_52, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37 = False
def fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state):
    "Generated function: fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37"
    global _linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
        value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_1, "Maximum BigInt size exceeded", True)
        value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792 = False
def fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, local_t2p_l1166_b1b476dc6f_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792"
    if not _by_value:
        local_t2p_l1166_b1b476dc6f_0 = local_t2p_l1166_b1b476dc6f_0._value if not local_t2p_l1166_b1b476dc6f_0._state else local_t2p_l1166_b1b476dc6f_0.get()
    global _linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792, unit_524762336638, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792 = True
    try:
        value_2 = local_t2p_l1166_b1b476dc6f_0
        value_3 = state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____d20610b548
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_3, True)
        value_5 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_2, value_4, True)
        value_6 = value_5 > 0.0
        if value_6:
            value_7 = -(1.0)
            return value_7
        else:
            pass
        local_t2p_l1167_fd2efa5cf4_7 = 0.0
        value_9 = local_t2p_l1166_b1b476dc6f_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 - 1.0
        local_t2p_l1168_3f78e27409_14 = value_14
        while True:
            value_16 = local_t2p_l1168_3f78e27409_14
            value_17 = value_16 >= 0.0
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l1167_fd2efa5cf4_7
                value_20 = value_19 * 65536.0
                value_21 = local_t2p_l1166_b1b476dc6f_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l1168_3f78e27409_14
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
                value_27 = value_20 + value_26
                local_t2p_l1167_fd2efa5cf4_7 = value_27
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l1168_3f78e27409_14
                value_29 = value_28 - 1.0
                local_t2p_l1168_3f78e27409_14 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = local_t2p_l1167_fd2efa5cf4_7
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5 = False
def fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, local_t2p_l1212_1a9f128058_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5"
    if not _by_value:
        local_t2p_l1212_1a9f128058_0 = local_t2p_l1212_1a9f128058_0._value if not local_t2p_l1212_1a9f128058_0._state else local_t2p_l1212_1a9f128058_0.get()
    global _linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5 = True
    try:
        value_2 = local_t2p_l1212_1a9f128058_0
        value_3 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_2, True)
        local_t2p_l1213_2ffbcadcdd_3 = value_3
        value_5 = local_t2p_l1213_2ffbcadcdd_3
        value_6 = value_5.tag
        value_7 = value_6 == 8
        if value_7:
            value_8 = local_t2p_l1213_2ffbcadcdd_3
            if value_8.tag != 8:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_9, True)
            local_t2p_l1214_d0c12f42cc_10 = value_10
            value_12 = local_t2p_l1214_d0c12f42cc_10
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            value_15 = not (value_14)
            value_16 = local_t2p_l1214_d0c12f42cc_10
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_15, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l1213_2ffbcadcdd_3
        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_20, True)
        value_22 = -(value_21)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c = False
def fn_t2p_rt_core_ts_stringMember_158280____df141acf9c(state, local_t2p_l1224_64b0c2da61_0, local_t2p_l1225_5f46dc2204_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringMember_158280____df141acf9c"
    if not _by_value:
        local_t2p_l1224_64b0c2da61_0 = local_t2p_l1224_64b0c2da61_0._value if not local_t2p_l1224_64b0c2da61_0._state else local_t2p_l1224_64b0c2da61_0.get()
        local_t2p_l1225_5f46dc2204_1 = local_t2p_l1225_5f46dc2204_1._value if not local_t2p_l1225_5f46dc2204_1._state else local_t2p_l1225_5f46dc2204_1.get()
    global _linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c = True
    try:
        value_3 = local_t2p_l1225_5f46dc2204_1
        value_4 = value_3 == "length"
        if value_4:
            value_5 = local_t2p_l1224_64b0c2da61_0
            value_6 = len(value_5.encode('utf-16-le')) // 2
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = value_8
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l1225_5f46dc2204_1
        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_11, True)
        local_t2p_l1226_e7e65226d2_12 = value_12
        value_14 = local_t2p_l1226_e7e65226d2_12
        value_15 = value_14 >= 0.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l1226_e7e65226d2_12
            value_18 = local_t2p_l1224_64b0c2da61_0
            value_19 = len(value_18.encode('utf-16-le')) // 2
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_17 < value_21
            value_16 = value_22
        if value_16:
            value_23 = local_t2p_l1224_64b0c2da61_0
            value_24 = local_t2p_l1226_e7e65226d2_12
            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c(state, value_23, value_24, True)
            return value_25
        else:
            pass
        value_26 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_27,))
        value_29 = local_t2p_l1225_5f46dc2204_1
        value_30 = local_t2p_l1224_64b0c2da61_0
        value_31 = value_30
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8(state, value_28, value_29, value_32, True)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed = False
def fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, local_t2p_l1264_205ab2dc4c_0, local_t2p_l1265_ed8f8ec145_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed"
    if not _by_value:
        local_t2p_l1264_205ab2dc4c_0 = local_t2p_l1264_205ab2dc4c_0._value if not local_t2p_l1264_205ab2dc4c_0._state else local_t2p_l1264_205ab2dc4c_0.get()
        local_t2p_l1265_ed8f8ec145_1 = local_t2p_l1265_ed8f8ec145_1._value if not local_t2p_l1265_ed8f8ec145_1._state else local_t2p_l1265_ed8f8ec145_1.get()
    global _linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed = True
    try:
        value_3 = local_t2p_l1264_205ab2dc4c_0
        value_4 = value_3.tag
        value_5 = value_4 == 4
        if value_5:
            value_7 = local_t2p_l1264_205ab2dc4c_0
            if value_7.tag != 4:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1(state, value_8, True)
            value_6 = value_9
        else:
            value_10 = local_t2p_l1264_205ab2dc4c_0
            value_11 = local_t2p_l1265_ed8f8ec145_1
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_10, value_11, True)
            value_6 = value_12
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481 = False
def fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481(state, local_t2p_l1304_72c49bd72d_0, local_t2p_l1305_e2e8581b30_1, local_t2p_l1306_3a991e7162_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481"
    if not _by_value:
        local_t2p_l1304_72c49bd72d_0 = local_t2p_l1304_72c49bd72d_0._value if not local_t2p_l1304_72c49bd72d_0._state else local_t2p_l1304_72c49bd72d_0.get()
        local_t2p_l1305_e2e8581b30_1 = local_t2p_l1305_e2e8581b30_1._value if not local_t2p_l1305_e2e8581b30_1._state else local_t2p_l1305_e2e8581b30_1.get()
        local_t2p_l1306_3a991e7162_2 = local_t2p_l1306_3a991e7162_2._value if not local_t2p_l1306_3a991e7162_2._state else local_t2p_l1306_3a991e7162_2.get()
    global _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481 = True
    try:
        value_4 = local_t2p_l1304_72c49bd72d_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = local_t2p_l1305_e2e8581b30_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_8 - value_13
        local_t2p_l1307_19d812566a_14 = value_14
        value_16 = local_t2p_l1306_3a991e7162_2
        value_17 = local_t2p_l1307_19d812566a_14
        value_18 = value_16 < value_17
        if value_18:
            value_19 = local_t2p_l1306_3a991e7162_2
            local_t2p_l1307_19d812566a_14 = value_19
        else:
            pass
        while True:
            value_20 = local_t2p_l1307_19d812566a_14
            value_21 = value_20 >= 0.0
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l1304_72c49bd72d_0
                value_24 = local_t2p_l1305_e2e8581b30_1
                value_25 = local_t2p_l1307_19d812566a_14
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_23, value_24, value_25, True)
                if value_26:
                    value_27 = local_t2p_l1307_19d812566a_14
                    return value_27
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l1307_19d812566a_14
                value_29 = value_28 - 1.0
                local_t2p_l1307_19d812566a_14 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = -(1.0)
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06 = False
def fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06(state, local_t2p_l1311_97e8d11cca_0, local_t2p_l1312_27ee713011_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06"
    if not _by_value:
        local_t2p_l1311_97e8d11cca_0 = local_t2p_l1311_97e8d11cca_0._value if not local_t2p_l1311_97e8d11cca_0._state else local_t2p_l1311_97e8d11cca_0.get()
        local_t2p_l1312_27ee713011_1 = local_t2p_l1312_27ee713011_1._value if not local_t2p_l1312_27ee713011_1._state else local_t2p_l1312_27ee713011_1.get()
    global _linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06 = True
    try:
        value_3 = local_t2p_l1311_97e8d11cca_0
        value_4 = fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_3, "charAt", True)
        local_t2p_l1313_2e9ecc8816_4 = value_4
        value_6 = local_t2p_l1312_27ee713011_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        local_t2p_l1314_037bf3f312_8 = value_8
        value_10 = local_t2p_l1314_037bf3f312_8
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l1314_037bf3f312_8
            value_14 = local_t2p_l1313_2e9ecc8816_4
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 >= value_18
            value_12 = value_19
        if value_12:
            value_20 = ""
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            return value_21
        else:
            pass
        value_22 = local_t2p_l1313_2e9ecc8816_4
        value_23 = local_t2p_l1314_037bf3f312_8
        value_24 = local_t2p_l1314_037bf3f312_8
        value_25 = value_24 + 1.0
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_22, value_23, value_25, True)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea = False
def fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea(state, local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea"
    if not _by_value:
        local_t2p_l1385_7ba36f6e3a_0 = local_t2p_l1385_7ba36f6e3a_0._value if not local_t2p_l1385_7ba36f6e3a_0._state else local_t2p_l1385_7ba36f6e3a_0.get()
    global _linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea = True
    try:
        value_3 = local_t2p_l1385_7ba36f6e3a_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, value_3, "trimStart", True, False, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45 = False
def fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45(state, local_t2p_l1425_1dcc05f7da_0, local_t2p_l1426_ff7fc8d328_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45"
    if not _by_value:
        local_t2p_l1425_1dcc05f7da_0 = local_t2p_l1425_1dcc05f7da_0._value if not local_t2p_l1425_1dcc05f7da_0._state else local_t2p_l1425_1dcc05f7da_0.get()
    global _linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45 = True
    try:
        value_3 = local_t2p_l1425_1dcc05f7da_0
        value_4 = value_3.tag
        value_5 = value_4 == 4
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l1425_1dcc05f7da_0
            value_8 = value_7.tag
            value_9 = value_8 == 5
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l1425_1dcc05f7da_0
            return value_10
        else:
            pass
        value_11 = local_t2p_l1425_1dcc05f7da_0
        value_12 = value_11.tag
        value_13 = value_12 == 7
        value_14 = value_13
        if value_13:
            value_15 = local_t2p_l1425_1dcc05f7da_0
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
            value_19 = _storage._read_tag_f170232bf178d6(value_18, None)
            value_20 = value_19 == 21
            value_14 = value_20
        if value_14:
            value_21 = local_t2p_l1425_1dcc05f7da_0
            if value_21.tag != 7:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
            if value_24.tag != 21:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            local_t2p_l1427_6d872f23b1_25 = value_25
            value_27 = local_t2p_l1427_6d872f23b1_25
            value_28 = value_27.tag
            value_29 = value_28 == 4
            if value_29:
                value_30 = local_t2p_l1427_6d872f23b1_25
                return value_30
            else:
                pass
        else:
            pass
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "String.prototype.toString requires that 'this' be a String", True)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_substitution_175623____ac251c0822(state, local_t2p_l1446_00fdbe6111_0, local_t2p_l1447_d40dc0db3a_1, local_t2p_l1448_57f6fbc394_2, local_t2p_l1449_bccc8241d6_3, local_t2p_l1450_b5967a632e_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_substitution_175623____ac251c0822"
    if not _by_value:
        local_t2p_l1446_00fdbe6111_0 = local_t2p_l1446_00fdbe6111_0._value if not local_t2p_l1446_00fdbe6111_0._state else local_t2p_l1446_00fdbe6111_0.get()
        local_t2p_l1447_d40dc0db3a_1 = local_t2p_l1447_d40dc0db3a_1._value if not local_t2p_l1447_d40dc0db3a_1._state else local_t2p_l1447_d40dc0db3a_1.get()
        local_t2p_l1448_57f6fbc394_2 = local_t2p_l1448_57f6fbc394_2._value if not local_t2p_l1448_57f6fbc394_2._state else local_t2p_l1448_57f6fbc394_2.get()
        local_t2p_l1449_bccc8241d6_3 = local_t2p_l1449_bccc8241d6_3._value if not local_t2p_l1449_bccc8241d6_3._state else local_t2p_l1449_bccc8241d6_3.get()
        local_t2p_l1450_b5967a632e_4 = local_t2p_l1450_b5967a632e_4._value if not local_t2p_l1450_b5967a632e_4._state else local_t2p_l1450_b5967a632e_4.get()
    try:
        value_6 = local_t2p_l1448_57f6fbc394_2
        value_7 = local_t2p_l1446_00fdbe6111_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_6 + value_11
        local_t2p_l1451_1d76c18c75_12 = value_12
        local_t2p_l1452_e5cf3b933a_13 = 0.0
        while True:
            value_15 = local_t2p_l1452_e5cf3b933a_13
            value_16 = local_t2p_l1449_bccc8241d6_3
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_15 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l1449_bccc8241d6_3
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l1452_e5cf3b933a_13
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
                local_t2p_l1453_f235627b99_28 = value_28
                value_30 = local_t2p_l1453_f235627b99_28
                value_31 = value_30 == 36.0
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l1452_e5cf3b933a_13
                    value_34 = value_33 + 1.0
                    value_35 = local_t2p_l1449_bccc8241d6_3
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = len(value_36.cells)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    value_39 = float(value_38)
                    value_40 = value_34 < value_39
                    value_32 = value_40
                if value_32:
                    value_41 = local_t2p_l1449_bccc8241d6_3
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = local_t2p_l1452_e5cf3b933a_13
                    value_44 = value_43 + 1.0
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_42.cells):
                        raise PortableFault(1, None)
                    value_47 = value_42.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    local_t2p_l1454_ea662182fb_47 = value_47
                    value_49 = local_t2p_l1454_ea662182fb_47
                    value_50 = value_49 == 36.0
                    if value_50:
                        value_51 = local_t2p_l1450_b5967a632e_4
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = value_52.capacity
                        try:
                            value_52.cells.append(_Cell(36.0))
                            value_54 = len(value_52.cells)
                            value_52.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                            if value_52.capacity != value_53:
                                value_52.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_55 = local_t2p_l1452_e5cf3b933a_13
                        value_56 = value_55 + 1.0
                        local_t2p_l1452_e5cf3b933a_13 = value_56
                        raise _Continue()
                    else:
                        pass
                    value_57 = local_t2p_l1454_ea662182fb_47
                    value_58 = value_57 == 38.0
                    if value_58:
                        local_t2p_l1455_12aa55b642_58 = 0.0
                        while True:
                            value_60 = local_t2p_l1455_12aa55b642_58
                            value_61 = local_t2p_l1446_00fdbe6111_0
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61._value if not value_61._state else value_61.get()
                            value_63 = len(value_62.cells)
                            value_64 = int(value_63) & ((1 << 64) - 1)
                            value_65 = float(value_64)
                            value_66 = value_60 < value_65
                            value_67 = value_66
                            if not value_67:
                                break
                            try:
                                value_68 = local_t2p_l1450_b5967a632e_4
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68._value if not value_68._state else value_68.get()
                                value_70 = local_t2p_l1446_00fdbe6111_0
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70._value if not value_70._state else value_70.get()
                                value_72 = local_t2p_l1455_12aa55b642_58
                                value_73 = value_72
                                if math.isnan(value_73):
                                    value_73 = 0
                                elif math.isinf(value_73):
                                    value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                else:
                                    value_73 = int(value_73)
                                value_74 = int(value_73) & ((1 << 64) - 1)
                                if value_74 < 0 or value_74 >= len(value_71.cells):
                                    raise PortableFault(1, None)
                                value_75 = value_71.cells[value_74]
                                value_75 = value_75._value if not value_75._state else value_75.get()
                                value_76 = value_69.capacity
                                try:
                                    value_69.cells.append(_Cell(value_75))
                                    value_77 = len(value_69.cells)
                                    value_69.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                                    if value_69.capacity != value_76:
                                        value_69.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_78 = local_t2p_l1455_12aa55b642_58
                                value_79 = value_78 + 1.0
                                local_t2p_l1455_12aa55b642_58 = value_79
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_80 = local_t2p_l1452_e5cf3b933a_13
                        value_81 = value_80 + 1.0
                        local_t2p_l1452_e5cf3b933a_13 = value_81
                        raise _Continue()
                    else:
                        pass
                    value_82 = local_t2p_l1454_ea662182fb_47
                    value_83 = value_82 == 96.0
                    if value_83:
                        local_t2p_l1456_c9ca9afa10_83 = 0.0
                        while True:
                            value_85 = local_t2p_l1456_c9ca9afa10_83
                            value_86 = local_t2p_l1448_57f6fbc394_2
                            value_87 = value_85 < value_86
                            value_88 = value_87
                            if not value_88:
                                break
                            try:
                                value_89 = local_t2p_l1450_b5967a632e_4
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89._value if not value_89._state else value_89.get()
                                value_91 = local_t2p_l1447_d40dc0db3a_1
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91._value if not value_91._state else value_91.get()
                                value_93 = local_t2p_l1456_c9ca9afa10_83
                                value_94 = value_93
                                if math.isnan(value_94):
                                    value_94 = 0
                                elif math.isinf(value_94):
                                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                else:
                                    value_94 = int(value_94)
                                value_95 = int(value_94) & ((1 << 64) - 1)
                                if value_95 < 0 or value_95 >= len(value_92.cells):
                                    raise PortableFault(1, None)
                                value_96 = value_92.cells[value_95]
                                value_96 = value_96._value if not value_96._state else value_96.get()
                                value_97 = value_90.capacity
                                try:
                                    value_90.cells.append(_Cell(value_96))
                                    value_98 = len(value_90.cells)
                                    value_90.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                                    if value_90.capacity != value_97:
                                        value_90.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_99 = local_t2p_l1456_c9ca9afa10_83
                                value_100 = value_99 + 1.0
                                local_t2p_l1456_c9ca9afa10_83 = value_100
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_101 = local_t2p_l1452_e5cf3b933a_13
                        value_102 = value_101 + 1.0
                        local_t2p_l1452_e5cf3b933a_13 = value_102
                        raise _Continue()
                    else:
                        pass
                    value_103 = local_t2p_l1454_ea662182fb_47
                    value_104 = value_103 == 39.0
                    if value_104:
                        value_105 = local_t2p_l1451_1d76c18c75_12
                        local_t2p_l1457_fed9838c88_105 = value_105
                        while True:
                            value_107 = local_t2p_l1457_fed9838c88_105
                            value_108 = local_t2p_l1447_d40dc0db3a_1
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108._value if not value_108._state else value_108.get()
                            value_110 = len(value_109.cells)
                            value_111 = int(value_110) & ((1 << 64) - 1)
                            value_112 = float(value_111)
                            value_113 = value_107 < value_112
                            value_114 = value_113
                            if not value_114:
                                break
                            try:
                                value_115 = local_t2p_l1450_b5967a632e_4
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115._value if not value_115._state else value_115.get()
                                value_117 = local_t2p_l1447_d40dc0db3a_1
                                if value_117 is None:
                                    raise PortableFault(1, None)
                                value_118 = value_117._value if not value_117._state else value_117.get()
                                value_119 = local_t2p_l1457_fed9838c88_105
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
                                value_123 = value_116.capacity
                                try:
                                    value_116.cells.append(_Cell(value_122))
                                    value_124 = len(value_116.cells)
                                    value_116.capacity = value_123 if value_124 <= value_123 else max(value_124, max(1, value_123 * 2))
                                    if value_116.capacity != value_123:
                                        value_116.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_125 = local_t2p_l1457_fed9838c88_105
                                value_126 = value_125 + 1.0
                                local_t2p_l1457_fed9838c88_105 = value_126
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_127 = local_t2p_l1452_e5cf3b933a_13
                        value_128 = value_127 + 1.0
                        local_t2p_l1452_e5cf3b933a_13 = value_128
                        raise _Continue()
                    else:
                        pass
                else:
                    pass
                value_129 = local_t2p_l1450_b5967a632e_4
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129._value if not value_129._state else value_129.get()
                value_131 = local_t2p_l1453_f235627b99_28
                value_132 = value_130.capacity
                try:
                    value_130.cells.append(_Cell(value_131))
                    value_133 = len(value_130.cells)
                    value_130.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                    if value_130.capacity != value_132:
                        value_130.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_134 = local_t2p_l1452_e5cf3b933a_13
                value_135 = value_134 + 1.0
                local_t2p_l1452_e5cf3b933a_13 = value_135
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sameTail_180934____d426b36c4b(state, local_t2p_l1534_2f0126af09_0, local_t2p_l1535_5856fc5108_1, local_t2p_l1536_d8bb7059b9_2, local_t2p_l1537_806582c30e_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_sameTail_180934____d426b36c4b"
    if not _by_value:
        local_t2p_l1534_2f0126af09_0 = local_t2p_l1534_2f0126af09_0._value if not local_t2p_l1534_2f0126af09_0._state else local_t2p_l1534_2f0126af09_0.get()
        local_t2p_l1535_5856fc5108_1 = local_t2p_l1535_5856fc5108_1._value if not local_t2p_l1535_5856fc5108_1._state else local_t2p_l1535_5856fc5108_1.get()
        local_t2p_l1536_d8bb7059b9_2 = local_t2p_l1536_d8bb7059b9_2._value if not local_t2p_l1536_d8bb7059b9_2._state else local_t2p_l1536_d8bb7059b9_2.get()
        local_t2p_l1537_806582c30e_3 = local_t2p_l1537_806582c30e_3._value if not local_t2p_l1537_806582c30e_3._state else local_t2p_l1537_806582c30e_3.get()
    try:
        value_5 = local_t2p_l1534_2f0126af09_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = local_t2p_l1535_5856fc5108_1
        value_11 = value_9 - value_10
        value_12 = local_t2p_l1536_d8bb7059b9_2
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = local_t2p_l1537_806582c30e_3
        value_18 = value_16 - value_17
        value_19 = value_11 != value_18
        if value_19:
            return False
        else:
            pass
        value_20 = local_t2p_l1535_5856fc5108_1
        local_t2p_l1538_ad9b9c5e2f_20 = value_20
        while True:
            value_22 = local_t2p_l1538_ad9b9c5e2f_20
            value_23 = local_t2p_l1534_2f0126af09_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_22 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l1534_2f0126af09_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l1538_ad9b9c5e2f_20
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_31.cells):
                    raise PortableFault(1, None)
                value_35 = value_31.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                value_36 = local_t2p_l1536_d8bb7059b9_2
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = local_t2p_l1537_806582c30e_3
                value_39 = local_t2p_l1538_ad9b9c5e2f_20
                value_40 = value_38 + value_39
                value_41 = local_t2p_l1535_5856fc5108_1
                value_42 = value_40 - value_41
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_45 = value_37.cells[value_44]
                value_45 = value_45._value if not value_45._state else value_45.get()
                value_46 = value_35 != value_45
                if value_46:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l1538_ad9b9c5e2f_20
                value_48 = value_47 + 1.0
                local_t2p_l1538_ad9b9c5e2f_20 = value_48
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6 = False
def fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6(state, local_t2p_l1711_eff5b67206_0, local_t2p_l1712_3c4a552f24_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6"
    if not _by_value:
        local_t2p_l1711_eff5b67206_0 = local_t2p_l1711_eff5b67206_0._value if not local_t2p_l1711_eff5b67206_0._state else local_t2p_l1711_eff5b67206_0.get()
        local_t2p_l1712_3c4a552f24_1 = local_t2p_l1712_3c4a552f24_1._value if not local_t2p_l1712_3c4a552f24_1._state else local_t2p_l1712_3c4a552f24_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6 = True
    try:
        value_3 = local_t2p_l1711_eff5b67206_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1713_0e73cc2573_4 = value_4
        value_6 = local_t2p_l1712_3c4a552f24_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1714_0656b8ade9_7 = value_7
        value_9 = local_t2p_l1714_0656b8ade9_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1712_3c4a552f24_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        local_t2p_l1715_87f095d5a5_12 = value_12
        value_14 = local_t2p_l1711_eff5b67206_0
        value_15 = local_t2p_l1713_0e73cc2573_4
        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_14, value_15, True)
        local_t2p_l1716_01c8f5e0f8_16 = value_16
        local_t2p_l1717_aa343da678_17 = 0.0
        while True:
            value_19 = local_t2p_l1717_aa343da678_17
            value_20 = local_t2p_l1713_0e73cc2573_4
            value_21 = value_19 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l1717_aa343da678_17
                local_t2p_l1718_b778939fb9_23 = value_23
                value_25 = local_t2p_l1718_b778939fb9_23
                value_26 = value_25 == 0.0
                if value_26:
                    value_27 = "0"
                else:
                    value_28 = local_t2p_l1718_b778939fb9_23
                    value_29 = _t2p_float_text(value_28, 64, "Decimal")
                    value_27 = value_29
                value_30 = value_27
                value_31 = "" + value_30
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                local_t2p_l1719_f3dbdfe22f_33 = value_33
                value_35 = local_t2p_l1711_eff5b67206_0
                value_36 = local_t2p_l1719_f3dbdfe22f_33
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_35, value_36, True)
                if value_37:
                    value_38 = local_t2p_l1716_01c8f5e0f8_16
                    value_39 = local_t2p_l1719_f3dbdfe22f_33
                    value_40 = local_t2p_l1714_0656b8ade9_7
                    value_41 = local_t2p_l1715_87f095d5a5_12
                    value_42 = local_t2p_l1711_eff5b67206_0
                    value_43 = local_t2p_l1719_f3dbdfe22f_33
                    value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
                    value_45 = _Cell(value_44)
                    value_46 = local_t2p_l1717_aa343da678_17
                    value_47 = value_46
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
                    value_49 = _Cell(value_48)
                    value_50 = local_t2p_l1711_eff5b67206_0
                    value_51 = _Cell(value_50)
                    value_52 = _Vector([value_45, value_49, value_51], 3)
                    local_t2p_l1720_a205effc23_52 = _Cell(value_52)
                    value_54 = local_t2p_l1720_a205effc23_52
                    value_55 = value_54
                    value_56 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_41, value_55, True)
                    value_57 = fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_38, value_39, value_56, True)
                else:
                    value_58 = local_t2p_l1716_01c8f5e0f8_16
                    value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_58, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l1717_aa343da678_17
                value_61 = value_60 + 1.0
                local_t2p_l1717_aa343da678_17 = value_61
            except _Continue:
                continue
            except _Break:
                break
        value_62 = local_t2p_l1716_01c8f5e0f8_16
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d = False
def fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d(state, local_t2p_l1757_1d9acc1885_0, local_t2p_l1758_fe53652931_1, local_t2p_l1759_d77ab98d2b_2, local_t2p_l1760_a56754c5c5_3, local_t2p_l1761_226bbb179e_4, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d"
    if not _by_value:
        local_t2p_l1757_1d9acc1885_0 = local_t2p_l1757_1d9acc1885_0._value if not local_t2p_l1757_1d9acc1885_0._state else local_t2p_l1757_1d9acc1885_0.get()
        local_t2p_l1758_fe53652931_1 = local_t2p_l1758_fe53652931_1._value if not local_t2p_l1758_fe53652931_1._state else local_t2p_l1758_fe53652931_1.get()
        local_t2p_l1759_d77ab98d2b_2 = local_t2p_l1759_d77ab98d2b_2._value if not local_t2p_l1759_d77ab98d2b_2._state else local_t2p_l1759_d77ab98d2b_2.get()
        local_t2p_l1760_a56754c5c5_3 = local_t2p_l1760_a56754c5c5_3._value if not local_t2p_l1760_a56754c5c5_3._state else local_t2p_l1760_a56754c5c5_3.get()
        local_t2p_l1761_226bbb179e_4 = local_t2p_l1761_226bbb179e_4._value if not local_t2p_l1761_226bbb179e_4._state else local_t2p_l1761_226bbb179e_4.get()
    global _linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d = True
    try:
        value_6 = local_t2p_l1758_fe53652931_1
        local_t2p_l1762_7b5c061821_6 = value_6
        local_t2p_l1763_196a0fa073_7 = 0.0
        while True:
            value_9 = local_t2p_l1763_196a0fa073_7
            value_10 = local_t2p_l1760_a56754c5c5_3
            value_11 = value_9 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l1763_196a0fa073_7
                local_t2p_l1764_761977bbe0_13 = value_13
                value_15 = local_t2p_l1764_761977bbe0_13
                value_16 = value_15 == 0.0
                if value_16:
                    value_17 = "0"
                else:
                    value_18 = local_t2p_l1764_761977bbe0_13
                    value_19 = _t2p_float_text(value_18, 64, "Decimal")
                    value_17 = value_19
                value_20 = value_17
                value_21 = "" + value_20
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                local_t2p_l1765_66a86edfd2_23 = value_23
                value_25 = local_t2p_l1759_d77ab98d2b_2
                value_26 = local_t2p_l1765_66a86edfd2_23
                value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_25, value_26, True)
                if value_27:
                    value_28 = local_t2p_l1759_d77ab98d2b_2
                    value_29 = local_t2p_l1765_66a86edfd2_23
                    value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
                    local_t2p_l1766_b803a03842_30 = value_30
                    value_32 = local_t2p_l1761_226bbb179e_4
                    value_33 = value_32 > 0.0
                    value_34 = value_33
                    if value_33:
                        value_35 = local_t2p_l1766_b803a03842_30
                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_35, True)
                        value_34 = value_36
                    if value_34:
                        value_37 = local_t2p_l1757_1d9acc1885_0
                        value_38 = local_t2p_l1762_7b5c061821_6
                        value_39 = local_t2p_l1766_b803a03842_30
                        value_40 = local_t2p_l1766_b803a03842_30
                        value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_40, True)
                        value_42 = local_t2p_l1761_226bbb179e_4
                        value_43 = value_42 - 1.0
                        value_44 = fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d(state, value_37, value_38, value_39, value_41, value_43, True)
                        local_t2p_l1762_7b5c061821_6 = value_44
                    else:
                        value_45 = local_t2p_l1757_1d9acc1885_0
                        value_46 = local_t2p_l1762_7b5c061821_6
                        value_47 = local_t2p_l1766_b803a03842_30
                        value_48 = local_t2p_l1760_a56754c5c5_3
                        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd(state, value_45, value_46, value_47, value_48, True)
                        local_t2p_l1762_7b5c061821_6 = value_49
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l1763_196a0fa073_7
                value_51 = value_50 + 1.0
                local_t2p_l1763_196a0fa073_7 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l1762_7b5c061821_6
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978 = False
def fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978(state, local_t2p_l1812_08ddfd15f3_0, local_t2p_l1813_869e7240c7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978"
    if not _by_value:
        local_t2p_l1812_08ddfd15f3_0 = local_t2p_l1812_08ddfd15f3_0._value if not local_t2p_l1812_08ddfd15f3_0._state else local_t2p_l1812_08ddfd15f3_0.get()
        local_t2p_l1813_869e7240c7_1 = local_t2p_l1813_869e7240c7_1._value if not local_t2p_l1813_869e7240c7_1._state else local_t2p_l1813_869e7240c7_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978 = True
    try:
        value_3 = local_t2p_l1812_08ddfd15f3_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1814_a6b4e07565_4 = value_4
        value_6 = local_t2p_l1813_869e7240c7_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1815_54b1aa7ace_7 = value_7
        value_9 = local_t2p_l1815_54b1aa7ace_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1814_a6b4e07565_4
        value_12 = value_11 - 1.0
        local_t2p_l1816_4de8ee08d1_12 = value_12
        while True:
            value_14 = local_t2p_l1816_4de8ee08d1_12
            value_15 = value_14 >= 0.0
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l1812_08ddfd15f3_0
                value_18 = local_t2p_l1816_4de8ee08d1_12
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_17, value_18, True)
                local_t2p_l1817_f1d8fe27b6_19 = value_19
                value_21 = local_t2p_l1815_54b1aa7ace_7
                value_22 = local_t2p_l1813_869e7240c7_1
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 1.0, True)
                value_24 = local_t2p_l1817_f1d8fe27b6_19
                value_25 = _Cell(value_24)
                value_26 = local_t2p_l1816_4de8ee08d1_12
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                value_29 = _Cell(value_28)
                value_30 = local_t2p_l1812_08ddfd15f3_0
                value_31 = _Cell(value_30)
                value_32 = _Vector([value_25, value_29, value_31], 3)
                local_t2p_l1818_e739cb0fcb_32 = _Cell(value_32)
                value_34 = local_t2p_l1818_e739cb0fcb_32
                value_35 = value_34
                value_36 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_21, value_23, value_35, True)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
                if value_37:
                    value_38 = local_t2p_l1817_f1d8fe27b6_19
                    return value_38
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l1816_4de8ee08d1_12
                value_40 = value_39 - 1.0
                local_t2p_l1816_4de8ee08d1_12 = value_40
            except _Continue:
                continue
            except _Break:
                break
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7 = False
def fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7(state, local_t2p_l2032_92ed1c5f80_0, local_t2p_l2033_b77441ff6e_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7"
    if not _by_value:
        local_t2p_l2032_92ed1c5f80_0 = local_t2p_l2032_92ed1c5f80_0._value if not local_t2p_l2032_92ed1c5f80_0._state else local_t2p_l2032_92ed1c5f80_0.get()
        local_t2p_l2033_b77441ff6e_1 = local_t2p_l2033_b77441ff6e_1._value if not local_t2p_l2033_b77441ff6e_1._state else local_t2p_l2033_b77441ff6e_1.get()
    global _linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7 = True
    try:
        value_3 = local_t2p_l2032_92ed1c5f80_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        local_t2p_l2034_c298b8b38f_5 = value_5
        value_7 = local_t2p_l2032_92ed1c5f80_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = local_t2p_l2033_b77441ff6e_1
        value_12 = value_11
        if math.isnan(value_12):
            value_12 = 0
        elif math.isinf(value_12):
            value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
        else:
            value_12 = int(value_12)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if value_13 < 0 or value_13 >= len(value_10.cells):
            raise PortableFault(1, None)
        value_14 = value_10.cells[value_13]
        value_14 = value_14._value if not value_14._state else value_14.get()
        local_t2p_l2035_adac0e9c46_14 = value_14
        value_16 = local_t2p_l2032_92ed1c5f80_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = local_t2p_l2033_b77441ff6e_1
        value_21 = value_20
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_23 = value_19.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        local_t2p_l2036_27cc9f395a_23 = value_23
        value_25 = local_t2p_l2032_92ed1c5f80_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = local_t2p_l2033_b77441ff6e_1
        value_30 = value_29 + 1.0
        value_31 = value_30
        if math.isnan(value_31):
            value_31 = 0
        elif math.isinf(value_31):
            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
        else:
            value_31 = int(value_31)
        value_32 = int(value_31) & ((1 << 64) - 1)
        if value_32 < 0 or value_32 >= len(value_28.cells):
            raise PortableFault(1, None)
        value_33 = value_28.cells[value_32]
        value_33 = value_33._value if not value_33._state else value_33.get()
        local_t2p_l2037_9cbfb3c1ef_33 = value_33
        value_35 = local_t2p_l2032_92ed1c5f80_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = local_t2p_l2033_b77441ff6e_1
        value_40 = value_39 + 1.0
        value_41 = value_40
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 64) - 1)
        if value_42 < 0 or value_42 >= len(value_38.cells):
            raise PortableFault(1, None)
        value_43 = value_38.cells[value_42]
        value_43 = value_43._value if not value_43._state else value_43.get()
        local_t2p_l2038_28969877e9_43 = value_43
        value_45 = None
        try:
            value_47 = local_t2p_l2032_92ed1c5f80_0
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_46 = value_50
        except PortableFault as value_51:
            value_45 = value_51
            value_46 = None
        value_52 = local_t2p_l2033_b77441ff6e_1
        value_53 = value_52
        if math.isnan(value_53):
            value_53 = 0
        elif math.isinf(value_53):
            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
        else:
            value_53 = int(value_53)
        value_54 = int(value_53) & ((1 << 64) - 1)
        value_55 = local_t2p_l2036_27cc9f395a_23
        value_56 = local_t2p_l2038_28969877e9_43
        value_57 = value_55 + value_56
        if value_45 is not None:
            raise value_45
        if value_54 < 0 or value_54 >= len(value_46.cells):
            raise PortableFault(1, None)
        value_46.cells[value_54].value = value_57
        value_58 = local_t2p_l2033_b77441ff6e_1
        value_59 = local_t2p_l2034_c298b8b38f_5
        value_60 = value_59 - 3.0
        value_61 = value_58 == value_60
        if value_61:
            value_62 = None
            try:
                value_64 = local_t2p_l2032_92ed1c5f80_0
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_63 = value_67
            except PortableFault as value_68:
                value_62 = value_68
                value_63 = None
            value_69 = local_t2p_l2033_b77441ff6e_1
            value_70 = value_69 + 1.0
            value_71 = value_70
            if math.isnan(value_71):
                value_71 = 0
            elif math.isinf(value_71):
                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
            else:
                value_71 = int(value_71)
            value_72 = int(value_71) & ((1 << 64) - 1)
            value_73 = local_t2p_l2032_92ed1c5f80_0
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = local_t2p_l2033_b77441ff6e_1
            value_78 = value_77 + 2.0
            value_79 = value_78
            if math.isnan(value_79):
                value_79 = 0
            elif math.isinf(value_79):
                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
            else:
                value_79 = int(value_79)
            value_80 = int(value_79) & ((1 << 64) - 1)
            if value_80 < 0 or value_80 >= len(value_76.cells):
                raise PortableFault(1, None)
            value_81 = value_76.cells[value_80]
            value_81 = value_81._value if not value_81._state else value_81.get()
            if value_62 is not None:
                raise value_62
            if value_72 < 0 or value_72 >= len(value_63.cells):
                raise PortableFault(1, None)
            value_63.cells[value_72].value = value_81
            value_82 = None
            try:
                value_84 = local_t2p_l2032_92ed1c5f80_0
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_83 = value_87
            except PortableFault as value_88:
                value_82 = value_88
                value_83 = None
            value_89 = local_t2p_l2033_b77441ff6e_1
            value_90 = value_89 + 1.0
            value_91 = value_90
            if math.isnan(value_91):
                value_91 = 0
            elif math.isinf(value_91):
                value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
            else:
                value_91 = int(value_91)
            value_92 = int(value_91) & ((1 << 64) - 1)
            value_93 = local_t2p_l2032_92ed1c5f80_0
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = (value_94._fields[4].get() if value_94._addressed & (1 << 4) else value_94._fields[4])
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = local_t2p_l2033_b77441ff6e_1
            value_98 = value_97 + 2.0
            value_99 = value_98
            if math.isnan(value_99):
                value_99 = 0
            elif math.isinf(value_99):
                value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
            else:
                value_99 = int(value_99)
            value_100 = int(value_99) & ((1 << 64) - 1)
            if value_100 < 0 or value_100 >= len(value_96.cells):
                raise PortableFault(1, None)
            value_101 = value_96.cells[value_100]
            value_101 = value_101._value if not value_101._state else value_101.get()
            if value_82 is not None:
                raise value_82
            if value_92 < 0 or value_92 >= len(value_83.cells):
                raise PortableFault(1, None)
            value_83.cells[value_92].value = value_101
            value_102 = None
            try:
                value_104 = local_t2p_l2032_92ed1c5f80_0
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104._value if not value_104._state else value_104.get()
                value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_103 = value_107
            except PortableFault as value_108:
                value_102 = value_108
                value_103 = None
            value_109 = local_t2p_l2033_b77441ff6e_1
            value_110 = value_109 + 1.0
            value_111 = value_110
            if math.isnan(value_111):
                value_111 = 0
            elif math.isinf(value_111):
                value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
            else:
                value_111 = int(value_111)
            value_112 = int(value_111) & ((1 << 64) - 1)
            value_113 = local_t2p_l2032_92ed1c5f80_0
            if value_113 is None:
                raise PortableFault(1, None)
            value_114 = value_113._value if not value_113._state else value_113.get()
            value_115 = (value_114._fields[5].get() if value_114._addressed & (1 << 5) else value_114._fields[5])
            if value_115 is None:
                raise PortableFault(1, None)
            value_116 = value_115._value if not value_115._state else value_115.get()
            value_117 = local_t2p_l2033_b77441ff6e_1
            value_118 = value_117 + 2.0
            value_119 = value_118
            if math.isnan(value_119):
                value_119 = 0
            elif math.isinf(value_119):
                value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
            else:
                value_119 = int(value_119)
            value_120 = int(value_119) & ((1 << 64) - 1)
            if value_120 < 0 or value_120 >= len(value_116.cells):
                raise PortableFault(1, None)
            value_121 = value_116.cells[value_120]
            value_121 = value_121._value if not value_121._state else value_121.get()
            if value_102 is not None:
                raise value_102
            if value_112 < 0 or value_112 >= len(value_103.cells):
                raise PortableFault(1, None)
            value_103.cells[value_112].value = value_121
        else:
            pass
        value_122 = None
        try:
            value_124 = local_t2p_l2032_92ed1c5f80_0
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_123 = value_125
        except PortableFault as value_126:
            value_122 = value_126
            value_123 = None
        value_127 = local_t2p_l2034_c298b8b38f_5
        value_128 = value_127 - 1.0
        if value_122 is not None:
            raise value_122
        value_123._cell(6).value = value_128
        value_129 = local_t2p_l2032_92ed1c5f80_0
        value_130 = local_t2p_l2032_92ed1c5f80_0
        if value_130 is None:
            raise PortableFault(1, None)
        value_131 = value_130._value if not value_130._state else value_130.get()
        value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
        value_133 = local_t2p_l2032_92ed1c5f80_0
        if value_133 is None:
            raise PortableFault(1, None)
        value_134 = value_133._value if not value_133._state else value_133.get()
        value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
        if value_135 is None:
            raise PortableFault(1, None)
        value_136 = value_135._value if not value_135._state else value_135.get()
        value_137 = local_t2p_l2037_9cbfb3c1ef_33
        value_138 = value_137
        if math.isnan(value_138):
            value_138 = 0
        elif math.isinf(value_138):
            value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
        else:
            value_138 = int(value_138)
        value_139 = int(value_138) & ((1 << 64) - 1)
        if value_139 < 0 or value_139 >= len(value_136.cells):
            raise PortableFault(1, None)
        value_140 = value_136.cells[value_139]
        value_140 = value_140._value if not value_140._state else value_140.get()
        value_141 = local_t2p_l2035_adac0e9c46_14
        value_142 = local_t2p_l2036_27cc9f395a_23
        value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, value_129, value_132, value_140, value_141, value_142, 0.0, True)
        local_t2p_l2039_f8881fe749_143 = value_143
        value_145 = local_t2p_l2035_adac0e9c46_14
        value_146 = local_t2p_l2039_f8881fe749_143
        value_147 = value_145 + value_146
        local_t2p_l2035_adac0e9c46_14 = value_147
        value_148 = local_t2p_l2036_27cc9f395a_23
        value_149 = local_t2p_l2039_f8881fe749_143
        value_150 = value_148 - value_149
        local_t2p_l2036_27cc9f395a_23 = value_150
        value_151 = local_t2p_l2036_27cc9f395a_23
        value_152 = value_151 == 0.0
        if value_152:
            return None
        else:
            pass
        value_153 = local_t2p_l2032_92ed1c5f80_0
        value_154 = local_t2p_l2032_92ed1c5f80_0
        if value_154 is None:
            raise PortableFault(1, None)
        value_155 = value_154._value if not value_154._state else value_154.get()
        value_156 = (value_155._fields[0].get() if value_155._addressed & (1 << 0) else value_155._fields[0])
        value_157 = local_t2p_l2032_92ed1c5f80_0
        if value_157 is None:
            raise PortableFault(1, None)
        value_158 = value_157._value if not value_157._state else value_157.get()
        value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
        if value_159 is None:
            raise PortableFault(1, None)
        value_160 = value_159._value if not value_159._state else value_159.get()
        value_161 = local_t2p_l2035_adac0e9c46_14
        value_162 = local_t2p_l2036_27cc9f395a_23
        value_163 = value_161 + value_162
        value_164 = value_163 - 1.0
        value_165 = value_164
        if math.isnan(value_165):
            value_165 = 0
        elif math.isinf(value_165):
            value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
        else:
            value_165 = int(value_165)
        value_166 = int(value_165) & ((1 << 64) - 1)
        if value_166 < 0 or value_166 >= len(value_160.cells):
            raise PortableFault(1, None)
        value_167 = value_160.cells[value_166]
        value_167 = value_167._value if not value_167._state else value_167.get()
        value_168 = local_t2p_l2037_9cbfb3c1ef_33
        value_169 = local_t2p_l2038_28969877e9_43
        value_170 = local_t2p_l2038_28969877e9_43
        value_171 = value_170 - 1.0
        value_172 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, value_153, value_156, value_167, value_168, value_169, value_171, True)
        local_t2p_l2038_28969877e9_43 = value_172
        value_173 = local_t2p_l2038_28969877e9_43
        value_174 = value_173 == 0.0
        if value_174:
            return None
        else:
            pass
        value_175 = local_t2p_l2036_27cc9f395a_23
        value_176 = local_t2p_l2038_28969877e9_43
        value_177 = value_175 <= value_176
        if value_177:
            value_178 = local_t2p_l2032_92ed1c5f80_0
            value_179 = local_t2p_l2035_adac0e9c46_14
            value_180 = local_t2p_l2036_27cc9f395a_23
            value_181 = local_t2p_l2037_9cbfb3c1ef_33
            value_182 = local_t2p_l2038_28969877e9_43
            value_183 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2(state, value_178, value_179, value_180, value_181, value_182, True)
        else:
            value_184 = local_t2p_l2032_92ed1c5f80_0
            value_185 = local_t2p_l2035_adac0e9c46_14
            value_186 = local_t2p_l2036_27cc9f395a_23
            value_187 = local_t2p_l2037_9cbfb3c1ef_33
            value_188 = local_t2p_l2038_28969877e9_43
            value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9(state, value_184, value_185, value_186, value_187, value_188, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423 = False
def fn_t2p_rt_core_ts_functionApply_234986____c6694e1423(state, local_t2p_l2141_f343ed8047_0, local_t2p_l2142_9ddc4df635_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_functionApply_234986____c6694e1423"
    if not _by_value:
        local_t2p_l2141_f343ed8047_0 = local_t2p_l2141_f343ed8047_0._value if not local_t2p_l2141_f343ed8047_0._state else local_t2p_l2141_f343ed8047_0.get()
        local_t2p_l2142_9ddc4df635_1 = local_t2p_l2142_9ddc4df635_1._value if not local_t2p_l2142_9ddc4df635_1._state else local_t2p_l2142_9ddc4df635_1.get()
    global _linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423 = True
    try:
        value_3 = local_t2p_l2142_9ddc4df635_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 1.0, True)
        local_t2p_l2143_af3c324277_4 = value_4
        value_6 = local_t2p_l2141_f343ed8047_0
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = local_t2p_l2143_af3c324277_4
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_12 = value_11
            if not value_11:
                value_13 = local_t2p_l2143_af3c324277_4
                value_14 = value_13.tag
                value_15 = value_14 == 0
                value_12 = value_15
            value_16 = value_12
            if not value_12:
                value_17 = local_t2p_l2141_f343ed8047_0
                value_18 = value_17.tag
                value_19 = value_18 == 7
                value_16 = value_19
            if value_16:
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: apply on this noncallable target needs original callsite/object diagnostics", True)
                return value_20
            else:
                pass
            value_21 = local_t2p_l2141_f343ed8047_0
            value_22 = value_21.tag
            value_23 = value_22 == 1
            if value_23:
                value_24 = "null"
            else:
                value_25 = local_t2p_l2141_f343ed8047_0
                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_25, True)
                value_27 = value_26 + ""
                value_28 = "a " + value_27
                value_24 = value_28
            local_t2p_l2144_a848b50348_28 = value_24
            value_30 = local_t2p_l2141_f343ed8047_0
            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_30, True)
            value_32 = "Function.prototype.apply was called on " + value_31
            value_33 = local_t2p_l2144_a848b50348_28
            value_34 = value_33 + " and not a function"
            value_35 = ", which is " + value_34
            value_36 = value_32 + value_35
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36, True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l2143_af3c324277_4
        value_39 = value_38.tag
        value_40 = value_39 == 1
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l2143_af3c324277_4
            value_43 = value_42.tag
            value_44 = value_43 == 0
            value_41 = value_44
        if value_41:
            value_46 = _Vector([], 0)
            local_t2p_l2145_586903718d_46 = _Cell(value_46)
            value_48 = local_t2p_l2145_586903718d_46
            value_49 = value_48
            value_45 = value_49
        else:
            value_50 = local_t2p_l2143_af3c324277_4
            value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, value_50, "apply", True)
            value_45 = value_51
        local_t2p_l2146_336636d9f4_51 = value_45
        value_53 = local_t2p_l2141_f343ed8047_0
        value_54 = local_t2p_l2142_9ddc4df635_1
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_54, 0.0, True)
        value_56 = local_t2p_l2146_336636d9f4_51
        value_57 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_53, value_55, value_56, True)
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a = False
def fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, local_t2p_l2163_6d3055cabd_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a"
    if not _by_value:
        local_t2p_l2163_6d3055cabd_0 = local_t2p_l2163_6d3055cabd_0._value if not local_t2p_l2163_6d3055cabd_0._state else local_t2p_l2163_6d3055cabd_0.get()
    global _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a = True
    try:
        value_2 = local_t2p_l2163_6d3055cabd_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = local_t2p_l2163_6d3055cabd_0
            value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_5, True)
            value_7 = "Property description must be an object: " + value_6
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_7, True)
            return value_8
        else:
            pass
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_10, True)
        value_12 = fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11, True)
        local_t2p_l2164_d42d538b08_12 = value_12
        value_14 = [_Cell(item) for item in ("enumerable", "configurable", "value", "writable", "get", "set",)]
        value_15 = _Vector(value_14, 6)
        local_t2p_l2165_2db45e4e8b_15 = _Cell(value_15)
        value_17 = local_t2p_l2165_2db45e4e8b_15
        value_18 = value_17
        local_t2p_l2166_d0676de4a1_18 = value_18
        local_t2p_l2167_87c3888e67_19 = False
        local_t2p_l2168_ed4a0afd03_20 = False
        local_t2p_l2169_c902aa9eac_21 = 0.0
        while True:
            value_23 = local_t2p_l2169_c902aa9eac_21
            value_24 = local_t2p_l2166_d0676de4a1_18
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
                value_31 = local_t2p_l2166_d0676de4a1_18
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l2169_c902aa9eac_21
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                local_t2p_l2170_7df8a7419c_36 = value_36
                value_38 = local_t2p_l2163_6d3055cabd_0
                value_39 = local_t2p_l2170_7df8a7419c_36
                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_38, value_39, True)
                value_41 = not (value_40)
                if value_41:
                    raise _Continue()
                else:
                    pass
                value_42 = local_t2p_l2163_6d3055cabd_0
                value_43 = local_t2p_l2170_7df8a7419c_36
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43, True)
                local_t2p_l2171_ce8cce2c40_44 = _Cell(value_44)
                value_46 = local_t2p_l2170_7df8a7419c_36
                value_47 = value_46 == "get"
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l2170_7df8a7419c_36
                    value_50 = value_49 == "set"
                    value_48 = value_50
                if value_48:
                    value_51 = local_t2p_l2171_ce8cce2c40_44._value if not local_t2p_l2171_ce8cce2c40_44._state else local_t2p_l2171_ce8cce2c40_44.get()
                    value_52 = value_51.tag
                    value_53 = value_52 != 0
                    value_54 = value_53
                    if value_53:
                        value_55 = local_t2p_l2171_ce8cce2c40_44._value if not local_t2p_l2171_ce8cce2c40_44._state else local_t2p_l2171_ce8cce2c40_44.get()
                        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_55, True)
                        value_57 = not (value_56)
                        value_54 = value_57
                    if value_54:
                        value_58 = local_t2p_l2170_7df8a7419c_36
                        value_59 = value_58 == "get"
                        if value_59:
                            value_60 = "Getter must be a function"
                        else:
                            value_60 = "Setter must be a function"
                        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_60, True)
                        return value_61
                    else:
                        pass
                    local_t2p_l2168_ed4a0afd03_20 = True
                else:
                    value_62 = local_t2p_l2170_7df8a7419c_36
                    value_63 = value_62 == "value"
                    value_64 = value_63
                    if not value_63:
                        value_65 = local_t2p_l2170_7df8a7419c_36
                        value_66 = value_65 == "writable"
                        value_64 = value_66
                    if value_64:
                        local_t2p_l2167_87c3888e67_19 = True
                    else:
                        pass
                value_67 = local_t2p_l2170_7df8a7419c_36
                value_68 = value_67 == "enumerable"
                value_69 = value_68
                if not value_68:
                    value_70 = local_t2p_l2170_7df8a7419c_36
                    value_71 = value_70 == "configurable"
                    value_69 = value_71
                value_72 = value_69
                if not value_69:
                    value_73 = local_t2p_l2170_7df8a7419c_36
                    value_74 = value_73 == "writable"
                    value_72 = value_74
                if value_72:
                    value_75 = local_t2p_l2171_ce8cce2c40_44._value if not local_t2p_l2171_ce8cce2c40_44._state else local_t2p_l2171_ce8cce2c40_44.get()
                    value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
                    value_77 = value_76
                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                    local_t2p_l2171_ce8cce2c40_44._value = value_78
                    local_t2p_l2171_ce8cce2c40_44._state = 0
                else:
                    pass
                value_79 = local_t2p_l2164_d42d538b08_12
                value_80 = local_t2p_l2170_7df8a7419c_36
                value_81 = local_t2p_l2171_ce8cce2c40_44._value if not local_t2p_l2171_ce8cce2c40_44._state else local_t2p_l2171_ce8cce2c40_44.get()
                value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_79, value_80, value_81, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_83 = local_t2p_l2169_c902aa9eac_21
                value_84 = value_83 + 1.0
                local_t2p_l2169_c902aa9eac_21 = value_84
            except _Continue:
                continue
            except _Break:
                break
        value_85 = local_t2p_l2167_87c3888e67_19
        value_86 = value_85
        if value_85:
            value_87 = local_t2p_l2168_ed4a0afd03_20
            value_86 = value_87
        if value_86:
            value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>", True)
            return value_88
        else:
            pass
        value_89 = local_t2p_l2164_d42d538b08_12
        return value_89
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f = False
def fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f(state, local_t2p_l2231_9b2a490b24_0, local_t2p_l2232_404e9e3f0f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f"
    if not _by_value:
        local_t2p_l2231_9b2a490b24_0 = local_t2p_l2231_9b2a490b24_0._value if not local_t2p_l2231_9b2a490b24_0._state else local_t2p_l2231_9b2a490b24_0.get()
        local_t2p_l2232_404e9e3f0f_1 = local_t2p_l2232_404e9e3f0f_1._value if not local_t2p_l2232_404e9e3f0f_1._state else local_t2p_l2232_404e9e3f0f_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f = True
    try:
        value_3 = local_t2p_l2232_404e9e3f0f_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.getPrototypeOf called on non-object", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l2231_9b2a490b24_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2232_404e9e3f0f_1
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_9, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288 = False
def fn_t2p_rt_core_ts_t2p_top_271386____51222d7288(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271386____51222d7288"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "hasOwnProperty", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "hasOwnProperty", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a = False
def fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "reverse", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe = False
def fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_51fda80c043a.fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "lastIndexOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789 = False
def fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789(state, local_t2p_l2449_b8a9244297_0, local_t2p_l2450_94a4688321_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789"
    if not _by_value:
        local_t2p_l2449_b8a9244297_0 = local_t2p_l2449_b8a9244297_0._value if not local_t2p_l2449_b8a9244297_0._state else local_t2p_l2449_b8a9244297_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789 = True
    try:
        value_3 = local_t2p_l2449_b8a9244297_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, value_3, True)
        value_5 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_4, "array-values", value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f = False
def fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f(state):
    "Generated function: fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f"
    global _linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f = True
    try:
        value_1 = _WeakMap(state._heap)
        value_2 = _WeakMap(state._heap)
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(value_1, value_2)
        local_t2p_l2542_315eb7567c_3 = _Cell(value_3)
        value_5 = local_t2p_l2542_315eb7567c_3
        value_6 = value_5
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5 = False
def fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5(state, local_t2p_l2585_fc2b3daa9a_0, local_t2p_l2586_cf1c9b0c7a_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5"
    if not _by_value:
        local_t2p_l2585_fc2b3daa9a_0 = local_t2p_l2585_fc2b3daa9a_0._value if not local_t2p_l2585_fc2b3daa9a_0._state else local_t2p_l2585_fc2b3daa9a_0.get()
        local_t2p_l2586_cf1c9b0c7a_1 = local_t2p_l2586_cf1c9b0c7a_1._value if not local_t2p_l2586_cf1c9b0c7a_1._state else local_t2p_l2586_cf1c9b0c7a_1.get()
    global _linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5 = True
    try:
        value_3 = local_t2p_l2585_fc2b3daa9a_0
        value_4 = local_t2p_l2586_cf1c9b0c7a_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, value_3, value_4, False, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae = False
def fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae(state, local_t2p_l2680_bff87c0e41_0, local_t2p_l2681_1849d71306_1, local_t2p_l2682_caff49f910_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae"
    if not _by_value:
        local_t2p_l2680_bff87c0e41_0 = local_t2p_l2680_bff87c0e41_0._value if not local_t2p_l2680_bff87c0e41_0._state else local_t2p_l2680_bff87c0e41_0.get()
        local_t2p_l2681_1849d71306_1 = local_t2p_l2681_1849d71306_1._value if not local_t2p_l2681_1849d71306_1._state else local_t2p_l2681_1849d71306_1.get()
        local_t2p_l2682_caff49f910_2 = local_t2p_l2682_caff49f910_2._value if not local_t2p_l2682_caff49f910_2._state else local_t2p_l2682_caff49f910_2.get()
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae = True
    try:
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        local_t2p_l2683_2c4d508d0a_4 = value_4
        value_6 = local_t2p_l2680_bff87c0e41_0
        value_7 = value_6.tag
        value_8 = value_7 == 7
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l2680_bff87c0e41_0
            if value_10.tag != 7:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
            value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
            value_15 = value_14 == 17
            value_9 = value_15
        if value_9:
            value_16 = local_t2p_l2680_bff87c0e41_0
            if value_16.tag != 7:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
            if value_19.tag != 17:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            local_t2p_l2684_a256f8fb03_20 = value_20
            local_t2p_l2685_0a225134e0_21 = 0.0
            while True:
                value_23 = local_t2p_l2685_0a225134e0_21
                value_24 = local_t2p_l2684_a256f8fb03_20
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = value_23 < value_30
                value_32 = value_31
                if not value_32:
                    break
                try:
                    value_33 = local_t2p_l2684_a256f8fb03_20
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l2685_0a225134e0_21
                    value_38 = value_37
                    if math.isnan(value_38):
                        value_38 = 0
                    elif math.isinf(value_38):
                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                    else:
                        value_38 = int(value_38)
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    if value_39 < 0 or value_39 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_40 = value_36.cells[value_39]
                    value_40 = value_40._value if not value_40._state else value_40.get()
                    if value_40:
                        value_41 = local_t2p_l2683_2c4d508d0a_4
                        value_42 = local_t2p_l2684_a256f8fb03_20
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42._value if not value_42._state else value_42.get()
                        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = local_t2p_l2685_0a225134e0_21
                        value_47 = value_46
                        if math.isnan(value_47):
                            value_47 = 0
                        elif math.isinf(value_47):
                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                        else:
                            value_47 = int(value_47)
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        if value_48 < 0 or value_48 >= len(value_45.cells):
                            raise PortableFault(1, None)
                        value_49 = value_45.cells[value_48]
                        value_49 = value_49._value if not value_49._state else value_49.get()
                        value_50 = local_t2p_l2684_a256f8fb03_20
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = local_t2p_l2685_0a225134e0_21
                        value_55 = value_54
                        if math.isnan(value_55):
                            value_55 = 0
                        elif math.isinf(value_55):
                            value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                        else:
                            value_55 = int(value_55)
                        value_56 = int(value_55) & ((1 << 64) - 1)
                        if value_56 < 0 or value_56 >= len(value_53.cells):
                            raise PortableFault(1, None)
                        value_57 = value_53.cells[value_56]
                        value_57 = value_57._value if not value_57._state else value_57.get()
                        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_41, value_49, value_57, True)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_59 = local_t2p_l2685_0a225134e0_21
                    value_60 = value_59 + 1.0
                    local_t2p_l2685_0a225134e0_21 = value_60
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_61 = local_t2p_l2680_bff87c0e41_0
            value_62 = value_61.tag
            value_63 = value_62 != 0
            if value_63:
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async context frame needs its original Map parent", True)
            else:
                pass
        value_65 = local_t2p_l2683_2c4d508d0a_4
        value_66 = local_t2p_l2681_1849d71306_1
        value_67 = local_t2p_l2682_caff49f910_2
        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_65, value_66, value_67, True)
        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_70 = local_t2p_l2683_2c4d508d0a_4
        value_71 = value_70
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (value_71,))
        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_69, value_72, True)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_74,))
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce = False
def fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce(state, local_t2p_l2733_78d7a10d67_0, local_t2p_l2734_635ad4ada6_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce"
    if not _by_value:
        local_t2p_l2733_78d7a10d67_0 = local_t2p_l2733_78d7a10d67_0._value if not local_t2p_l2733_78d7a10d67_0._state else local_t2p_l2733_78d7a10d67_0.get()
        local_t2p_l2734_635ad4ada6_1 = local_t2p_l2734_635ad4ada6_1._value if not local_t2p_l2734_635ad4ada6_1._state else local_t2p_l2734_635ad4ada6_1.get()
    global _linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce, unit_4d89f1d7a209, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce = True
    try:
        value_3 = local_t2p_l2733_78d7a10d67_0
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_3, "delete", True)
        value_5 = local_t2p_l2734_635ad4ada6_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, value_4, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0 = False
def fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, local_t2p_l2800_89ff6f3a56_0, local_t2p_l2801_c641143c4d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0"
    if not _by_value:
        local_t2p_l2800_89ff6f3a56_0 = local_t2p_l2800_89ff6f3a56_0._value if not local_t2p_l2800_89ff6f3a56_0._state else local_t2p_l2800_89ff6f3a56_0.get()
        local_t2p_l2801_c641143c4d_1 = local_t2p_l2801_c641143c4d_1._value if not local_t2p_l2801_c641143c4d_1._state else local_t2p_l2801_c641143c4d_1.get()
    global _linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l2802_7dd8cf4d89_3 = _Cell(value_3)
        value_5 = local_t2p_l2802_7dd8cf4d89_3
        value_6 = value_5
        local_t2p_l2803_0569d49b4d_6 = value_6
        value_8 = local_t2p_l2800_89ff6f3a56_0
        value_9 = value_8.tag
        value_10 = value_9 == 7
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l2800_89ff6f3a56_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
            value_16 = _storage._read_tag_f170232bf178d6(value_15, None)
            value_17 = value_16 == 1
            value_11 = value_17
        if value_11:
            value_18 = local_t2p_l2800_89ff6f3a56_0
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_18, True)
            local_t2p_l2804_adede86484_19 = value_19
            local_t2p_l2805_e6992b8e8d_20 = 0.0
            while True:
                value_22 = local_t2p_l2805_e6992b8e8d_20
                value_23 = local_t2p_l2804_adede86484_19
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_22 < value_27
                value_29 = value_28
                if not value_29:
                    break
                try:
                    value_30 = local_t2p_l2804_adede86484_19
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = local_t2p_l2805_e6992b8e8d_20
                    value_33 = value_32
                    if math.isnan(value_33):
                        value_33 = 0
                    elif math.isinf(value_33):
                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                    else:
                        value_33 = int(value_33)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    if value_34 < 0 or value_34 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_35 = value_31.cells[value_34]
                    value_35 = value_35._value if not value_35._state else value_35.get()
                    local_t2p_l2806_5ddb714e46_35 = value_35
                    value_37 = local_t2p_l2806_5ddb714e46_35
                    value_38 = value_37.tag
                    value_39 = value_38 == 4
                    value_40 = value_39
                    if value_39:
                        value_41 = local_t2p_l2801_c641143c4d_1
                        value_42 = not (value_41)
                        value_43 = value_42
                        if not value_42:
                            value_44 = local_t2p_l2800_89ff6f3a56_0
                            value_45 = local_t2p_l2806_5ddb714e46_35
                            value_46 = fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_44, value_45, True, True)
                            value_43 = value_46
                        value_40 = value_43
                    if value_40:
                        value_47 = local_t2p_l2803_0569d49b4d_6
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = local_t2p_l2806_5ddb714e46_35
                        if value_49.tag != 4:
                            raise PortableFault(1, None)
                        value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                        value_51 = value_48.capacity
                        try:
                            value_48.cells.append(_Cell(value_50))
                            value_52 = len(value_48.cells)
                            value_48.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                            if value_48.capacity != value_51:
                                value_48.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_53 = local_t2p_l2805_e6992b8e8d_20
                    value_54 = value_53 + 1.0
                    local_t2p_l2805_e6992b8e8d_20 = value_54
                except _Continue:
                    continue
                except _Break:
                    break
            value_55 = local_t2p_l2803_0569d49b4d_6
            return value_55
        else:
            pass
        value_56 = local_t2p_l2800_89ff6f3a56_0
        value_57 = value_56.tag
        value_58 = value_57 == 4
        if value_58:
            local_t2p_l2807_c88bc5687f_58 = 0.0
            while True:
                value_60 = local_t2p_l2807_c88bc5687f_58
                value_61 = local_t2p_l2800_89ff6f3a56_0
                if value_61.tag != 4:
                    raise PortableFault(1, None)
                value_62 = (value_61._payload[0] if type(value_61._payload) is tuple else value_61._payload[0].get())
                value_63 = len(value_62.encode('utf-16-le')) // 2
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_66 = value_60 < value_65
                value_67 = value_66
                if not value_67:
                    break
                try:
                    value_68 = local_t2p_l2803_0569d49b4d_6
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = local_t2p_l2807_c88bc5687f_58
                    local_t2p_l2808_bf6e59b581_70 = value_70
                    value_72 = local_t2p_l2808_bf6e59b581_70
                    value_73 = value_72 == 0.0
                    if value_73:
                        value_74 = "0"
                    else:
                        value_75 = local_t2p_l2808_bf6e59b581_70
                        value_76 = _t2p_float_text(value_75, 64, "Decimal")
                        value_74 = value_76
                    value_77 = value_74
                    value_78 = "" + value_77
                    value_79 = value_69.capacity
                    try:
                        value_69.cells.append(_Cell(value_78))
                        value_80 = len(value_69.cells)
                        value_69.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                        if value_69.capacity != value_79:
                            value_69.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_81 = local_t2p_l2807_c88bc5687f_58
                    value_82 = value_81 + 1.0
                    local_t2p_l2807_c88bc5687f_58 = value_82
                except _Continue:
                    continue
                except _Break:
                    break
            value_83 = local_t2p_l2801_c641143c4d_1
            value_84 = not (value_83)
            if value_84:
                value_85 = local_t2p_l2803_0569d49b4d_6
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = value_86.capacity
                try:
                    value_86.cells.append(_Cell("length"))
                    value_88 = len(value_86.cells)
                    value_86.capacity = value_87 if value_88 <= value_87 else max(value_88, max(1, value_87 * 2))
                    if value_86.capacity != value_87:
                        value_86.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
            value_89 = local_t2p_l2803_0569d49b4d_6
            return value_89
        else:
            pass
        value_90 = local_t2p_l2800_89ff6f3a56_0
        value_91 = value_90.tag
        value_92 = value_91 != 7
        if value_92:
            value_93 = local_t2p_l2803_0569d49b4d_6
            return value_93
        else:
            pass
        value_94 = local_t2p_l2800_89ff6f3a56_0
        if value_94.tag != 7:
            raise PortableFault(1, None)
        value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
        local_t2p_l2809_0debf99127_95 = value_95
        value_97 = local_t2p_l2809_0debf99127_95
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = (value_98._fields[6].get() if value_98._addressed & (1 << 6) else value_98._fields[6])
        value_100 = _storage._copy_f170232bf178d6(value_99, False)
        local_t2p_l2810_ed32808df7_100 = value_100
        value_102 = local_t2p_l2809_0debf99127_95
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[11].get() if value_103._addressed & (1 << 11) else value_103._fields[11])
        value_105 = value_104 != ""
        if value_105:
            value_106 = local_t2p_l2809_0debf99127_95
            if value_106 is None:
                raise PortableFault(1, None)
            value_107 = value_106._value if not value_106._state else value_106.get()
            value_108 = (value_107._fields[11].get() if value_107._addressed & (1 << 11) else value_107._fields[11])
            value_109 = value_108 + " own-key enumeration is not translated yet"
            value_110 = "t2p: " + value_109
            value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_110, True)
            value_112 = local_t2p_l2803_0569d49b4d_6
            return value_112
        else:
            pass
        value_113 = local_t2p_l2810_ed32808df7_100
        value_114 = _storage._read_tag_f170232bf178d6(value_113, None)
        value_115 = value_114 == 32
        value_116 = value_115
        if value_115:
            value_117 = local_t2p_l2801_c641143c4d_1
            value_118 = not (value_117)
            value_119 = value_118
            if not value_118:
                value_120 = local_t2p_l2810_ed32808df7_100
                if value_120.tag != 32:
                    raise PortableFault(1, None)
                value_121 = (value_120._payload[2] if type(value_120._payload) is tuple else value_120._payload[2].get())
                value_122 = not (value_121)
                value_119 = value_122
            value_116 = value_119
        if value_116:
            value_123 = local_t2p_l2810_ed32808df7_100
            if value_123.tag != 32:
                raise PortableFault(1, None)
            value_124 = (value_123._payload[0] if type(value_123._payload) is tuple else value_123._payload[0].get())
            value_125 = value_124 + " own-key enumeration is not translated yet"
            value_126 = "t2p: " + value_125
            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_126, True)
            value_128 = local_t2p_l2803_0569d49b4d_6
            return value_128
        else:
            pass
        value_129 = local_t2p_l2810_ed32808df7_100
        value_130 = _storage._read_tag_f170232bf178d6(value_129, None)
        value_131 = value_130 == 16
        if value_131:
            value_132 = local_t2p_l2810_ed32808df7_100
            if value_132.tag != 16:
                raise PortableFault(1, None)
            value_133 = (value_132._payload[3] if type(value_132._payload) is tuple else value_132._payload[3].get())
            value_134 = local_t2p_l2801_c641143c4d_1
            if value_133 is None:
                raise PortableFault(1, None)
            value_135 = value_133.invoke(value_134)
            local_t2p_l2811_8f06773cca_135 = value_135
            value_137 = _Vector([], 0)
            local_t2p_l2812_10c0989933_137 = _Cell(value_137)
            value_139 = local_t2p_l2812_10c0989933_137
            value_140 = value_139
            local_t2p_l2813_0e06b263a7_140 = value_140
            value_142 = _Vector([], 0)
            local_t2p_l2814_3423e72b97_142 = _Cell(value_142)
            value_144 = local_t2p_l2814_3423e72b97_142
            value_145 = value_144
            local_t2p_l2815_762c15c3b1_145 = value_145
            local_t2p_l2816_2b9d7cce37_146 = 0.0
            while True:
                value_148 = local_t2p_l2816_2b9d7cce37_146
                value_149 = local_t2p_l2811_8f06773cca_135
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149._value if not value_149._state else value_149.get()
                value_151 = len(value_150.cells)
                value_152 = int(value_151) & ((1 << 64) - 1)
                value_153 = float(value_152)
                value_154 = value_148 < value_153
                value_155 = value_154
                if not value_155:
                    break
                try:
                    value_156 = local_t2p_l2811_8f06773cca_135
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156._value if not value_156._state else value_156.get()
                    value_158 = local_t2p_l2816_2b9d7cce37_146
                    value_159 = value_158
                    if math.isnan(value_159):
                        value_159 = 0
                    elif math.isinf(value_159):
                        value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                    else:
                        value_159 = int(value_159)
                    value_160 = int(value_159) & ((1 << 64) - 1)
                    if value_160 < 0 or value_160 >= len(value_157.cells):
                        raise PortableFault(1, None)
                    value_161 = value_157.cells[value_160]
                    value_161 = value_161._value if not value_161._state else value_161.get()
                    value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_161, True)
                    local_t2p_l2817_95189fc10e_162 = value_162
                    value_164 = local_t2p_l2817_95189fc10e_162
                    value_165 = value_164 >= 0.0
                    if value_165:
                        value_166 = local_t2p_l2815_762c15c3b1_145
                        if value_166 is None:
                            raise PortableFault(1, None)
                        value_167 = value_166._value if not value_166._state else value_166.get()
                        value_168 = len(value_167.cells)
                        value_169 = int(value_168) & ((1 << 64) - 1)
                        value_170 = float(value_169)
                        local_t2p_l2818_1ece93c328_170 = value_170
                        while True:
                            value_172 = local_t2p_l2818_1ece93c328_170
                            value_173 = value_172 > 0.0
                            value_174 = value_173
                            if value_173:
                                value_175 = local_t2p_l2815_762c15c3b1_145
                                if value_175 is None:
                                    raise PortableFault(1, None)
                                value_176 = value_175._value if not value_175._state else value_175.get()
                                value_177 = local_t2p_l2818_1ece93c328_170
                                value_178 = value_177 - 1.0
                                value_179 = value_178
                                if math.isnan(value_179):
                                    value_179 = 0
                                elif math.isinf(value_179):
                                    value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                else:
                                    value_179 = int(value_179)
                                value_180 = int(value_179) & ((1 << 64) - 1)
                                if value_180 < 0 or value_180 >= len(value_176.cells):
                                    raise PortableFault(1, None)
                                value_181 = value_176.cells[value_180]
                                value_181 = value_181._value if not value_181._state else value_181.get()
                                value_182 = local_t2p_l2817_95189fc10e_162
                                value_183 = value_181 > value_182
                                value_174 = value_183
                            value_184 = value_174
                            if not value_184:
                                break
                            try:
                                value_185 = local_t2p_l2818_1ece93c328_170
                                value_186 = value_185 - 1.0
                                local_t2p_l2818_1ece93c328_170 = value_186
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
                        value_187 = local_t2p_l2813_0e06b263a7_140
                        value_188 = local_t2p_l2815_762c15c3b1_145
                        value_189 = local_t2p_l2818_1ece93c328_170
                        value_190 = local_t2p_l2811_8f06773cca_135
                        if value_190 is None:
                            raise PortableFault(1, None)
                        value_191 = value_190._value if not value_190._state else value_190.get()
                        value_192 = local_t2p_l2816_2b9d7cce37_146
                        value_193 = value_192
                        if math.isnan(value_193):
                            value_193 = 0
                        elif math.isinf(value_193):
                            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                        else:
                            value_193 = int(value_193)
                        value_194 = int(value_193) & ((1 << 64) - 1)
                        if value_194 < 0 or value_194 >= len(value_191.cells):
                            raise PortableFault(1, None)
                        value_195 = value_191.cells[value_194]
                        value_195 = value_195._value if not value_195._state else value_195.get()
                        value_196 = local_t2p_l2817_95189fc10e_162
                        value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_187, value_188, value_189, value_195, value_196, True)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_198 = local_t2p_l2816_2b9d7cce37_146
                    value_199 = value_198 + 1.0
                    local_t2p_l2816_2b9d7cce37_146 = value_199
                except _Continue:
                    continue
                except _Break:
                    break
            local_t2p_l2819_d2f4277c5f_199 = 0.0
            while True:
                value_201 = local_t2p_l2819_d2f4277c5f_199
                value_202 = local_t2p_l2813_0e06b263a7_140
                if value_202 is None:
                    raise PortableFault(1, None)
                value_203 = value_202._value if not value_202._state else value_202.get()
                value_204 = len(value_203.cells)
                value_205 = int(value_204) & ((1 << 64) - 1)
                value_206 = float(value_205)
                value_207 = value_201 < value_206
                value_208 = value_207
                if not value_208:
                    break
                try:
                    value_209 = local_t2p_l2803_0569d49b4d_6
                    if value_209 is None:
                        raise PortableFault(1, None)
                    value_210 = value_209._value if not value_209._state else value_209.get()
                    value_211 = local_t2p_l2813_0e06b263a7_140
                    if value_211 is None:
                        raise PortableFault(1, None)
                    value_212 = value_211._value if not value_211._state else value_211.get()
                    value_213 = local_t2p_l2819_d2f4277c5f_199
                    value_214 = value_213
                    if math.isnan(value_214):
                        value_214 = 0
                    elif math.isinf(value_214):
                        value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                    else:
                        value_214 = int(value_214)
                    value_215 = int(value_214) & ((1 << 64) - 1)
                    if value_215 < 0 or value_215 >= len(value_212.cells):
                        raise PortableFault(1, None)
                    value_216 = value_212.cells[value_215]
                    value_216 = value_216._value if not value_216._state else value_216.get()
                    value_217 = value_210.capacity
                    try:
                        value_210.cells.append(_Cell(value_216))
                        value_218 = len(value_210.cells)
                        value_210.capacity = value_217 if value_218 <= value_217 else max(value_218, max(1, value_217 * 2))
                        if value_210.capacity != value_217:
                            value_210.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_219 = local_t2p_l2819_d2f4277c5f_199
                    value_220 = value_219 + 1.0
                    local_t2p_l2819_d2f4277c5f_199 = value_220
                except _Continue:
                    continue
                except _Break:
                    break
            local_t2p_l2820_10ff7550bc_220 = 0.0
            while True:
                value_222 = local_t2p_l2820_10ff7550bc_220
                value_223 = local_t2p_l2811_8f06773cca_135
                if value_223 is None:
                    raise PortableFault(1, None)
                value_224 = value_223._value if not value_223._state else value_223.get()
                value_225 = len(value_224.cells)
                value_226 = int(value_225) & ((1 << 64) - 1)
                value_227 = float(value_226)
                value_228 = value_222 < value_227
                value_229 = value_228
                if not value_229:
                    break
                try:
                    value_230 = local_t2p_l2811_8f06773cca_135
                    if value_230 is None:
                        raise PortableFault(1, None)
                    value_231 = value_230._value if not value_230._state else value_230.get()
                    value_232 = local_t2p_l2820_10ff7550bc_220
                    value_233 = value_232
                    if math.isnan(value_233):
                        value_233 = 0
                    elif math.isinf(value_233):
                        value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                    else:
                        value_233 = int(value_233)
                    value_234 = int(value_233) & ((1 << 64) - 1)
                    if value_234 < 0 or value_234 >= len(value_231.cells):
                        raise PortableFault(1, None)
                    value_235 = value_231.cells[value_234]
                    value_235 = value_235._value if not value_235._state else value_235.get()
                    value_236 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_235, True)
                    value_237 = value_236 < 0.0
                    if value_237:
                        value_238 = local_t2p_l2803_0569d49b4d_6
                        if value_238 is None:
                            raise PortableFault(1, None)
                        value_239 = value_238._value if not value_238._state else value_238.get()
                        value_240 = local_t2p_l2811_8f06773cca_135
                        if value_240 is None:
                            raise PortableFault(1, None)
                        value_241 = value_240._value if not value_240._state else value_240.get()
                        value_242 = local_t2p_l2820_10ff7550bc_220
                        value_243 = value_242
                        if math.isnan(value_243):
                            value_243 = 0
                        elif math.isinf(value_243):
                            value_243 = ((1 << 64) - 1) if value_243 > 0 else 0
                        else:
                            value_243 = int(value_243)
                        value_244 = int(value_243) & ((1 << 64) - 1)
                        if value_244 < 0 or value_244 >= len(value_241.cells):
                            raise PortableFault(1, None)
                        value_245 = value_241.cells[value_244]
                        value_245 = value_245._value if not value_245._state else value_245.get()
                        value_246 = value_239.capacity
                        try:
                            value_239.cells.append(_Cell(value_245))
                            value_247 = len(value_239.cells)
                            value_239.capacity = value_246 if value_247 <= value_246 else max(value_247, max(1, value_246 * 2))
                            if value_239.capacity != value_246:
                                value_239.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_248 = local_t2p_l2820_10ff7550bc_220
                    value_249 = value_248 + 1.0
                    local_t2p_l2820_10ff7550bc_220 = value_249
                except _Continue:
                    continue
                except _Break:
                    break
            value_250 = local_t2p_l2803_0569d49b4d_6
            return value_250
        else:
            pass
        value_251 = local_t2p_l2810_ed32808df7_100
        value_252 = _storage._read_tag_f170232bf178d6(value_251, None)
        value_253 = value_252 == 30
        if value_253:
            value_254 = _Vector([], 0)
            local_t2p_l2821_4a8e970189_254 = _Cell(value_254)
            value_256 = local_t2p_l2821_4a8e970189_254
            value_257 = value_256
            local_t2p_l2822_87e959a3f5_257 = value_257
            value_259 = _Vector([], 0)
            local_t2p_l2823_0fa3890b04_259 = _Cell(value_259)
            value_261 = local_t2p_l2823_0fa3890b04_259
            value_262 = value_261
            local_t2p_l2824_d54d396d1b_262 = value_262
            local_t2p_l2825_7f01bf7a72_263 = 0.0
            while True:
                value_265 = local_t2p_l2825_7f01bf7a72_263
                value_266 = local_t2p_l2810_ed32808df7_100
                if value_266.tag != 30:
                    raise PortableFault(1, None)
                value_267 = (value_266._payload[0] if type(value_266._payload) is tuple else value_266._payload[0].get())
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267._value if not value_267._state else value_267.get()
                value_269 = len(value_268.cells)
                value_270 = int(value_269) & ((1 << 64) - 1)
                value_271 = float(value_270)
                value_272 = value_265 < value_271
                value_273 = value_272
                if not value_273:
                    break
                try:
                    value_274 = local_t2p_l2810_ed32808df7_100
                    if value_274.tag != 30:
                        raise PortableFault(1, None)
                    value_275 = (value_274._payload[0] if type(value_274._payload) is tuple else value_274._payload[0].get())
                    if value_275 is None:
                        raise PortableFault(1, None)
                    value_276 = value_275._value if not value_275._state else value_275.get()
                    value_277 = local_t2p_l2825_7f01bf7a72_263
                    value_278 = value_277
                    if math.isnan(value_278):
                        value_278 = 0
                    elif math.isinf(value_278):
                        value_278 = ((1 << 64) - 1) if value_278 > 0 else 0
                    else:
                        value_278 = int(value_278)
                    value_279 = int(value_278) & ((1 << 64) - 1)
                    if value_279 < 0 or value_279 >= len(value_276.cells):
                        raise PortableFault(1, None)
                    value_280 = value_276.cells[value_279]
                    value_280 = value_280._value if not value_280._state else value_280.get()
                    if value_280 is None:
                        raise PortableFault(1, None)
                    value_281 = value_280._value if not value_280._state else value_280.get()
                    value_282 = (value_281._fields[0].get() if value_281._addressed & (1 << 0) else value_281._fields[0])
                    local_t2p_l2826_4d5ee6d41e_282 = value_282
                    value_284 = local_t2p_l2826_4d5ee6d41e_282
                    value_285 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_284, True)
                    local_t2p_l2827_437ffdb266_285 = value_285
                    value_287 = local_t2p_l2827_437ffdb266_285
                    value_288 = value_287 >= 0.0
                    if value_288:
                        value_289 = local_t2p_l2824_d54d396d1b_262
                        if value_289 is None:
                            raise PortableFault(1, None)
                        value_290 = value_289._value if not value_289._state else value_289.get()
                        value_291 = len(value_290.cells)
                        value_292 = int(value_291) & ((1 << 64) - 1)
                        value_293 = float(value_292)
                        local_t2p_l2828_43e9d7cc39_293 = value_293
                        while True:
                            value_295 = local_t2p_l2828_43e9d7cc39_293
                            value_296 = value_295 > 0.0
                            value_297 = value_296
                            if value_296:
                                value_298 = local_t2p_l2824_d54d396d1b_262
                                if value_298 is None:
                                    raise PortableFault(1, None)
                                value_299 = value_298._value if not value_298._state else value_298.get()
                                value_300 = local_t2p_l2828_43e9d7cc39_293
                                value_301 = value_300 - 1.0
                                value_302 = value_301
                                if math.isnan(value_302):
                                    value_302 = 0
                                elif math.isinf(value_302):
                                    value_302 = ((1 << 64) - 1) if value_302 > 0 else 0
                                else:
                                    value_302 = int(value_302)
                                value_303 = int(value_302) & ((1 << 64) - 1)
                                if value_303 < 0 or value_303 >= len(value_299.cells):
                                    raise PortableFault(1, None)
                                value_304 = value_299.cells[value_303]
                                value_304 = value_304._value if not value_304._state else value_304.get()
                                value_305 = local_t2p_l2827_437ffdb266_285
                                value_306 = value_304 > value_305
                                value_297 = value_306
                            value_307 = value_297
                            if not value_307:
                                break
                            try:
                                value_308 = local_t2p_l2828_43e9d7cc39_293
                                value_309 = value_308 - 1.0
                                local_t2p_l2828_43e9d7cc39_293 = value_309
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
                        value_310 = local_t2p_l2822_87e959a3f5_257
                        value_311 = local_t2p_l2824_d54d396d1b_262
                        value_312 = local_t2p_l2828_43e9d7cc39_293
                        value_313 = local_t2p_l2826_4d5ee6d41e_282
                        value_314 = local_t2p_l2827_437ffdb266_285
                        value_315 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_310, value_311, value_312, value_313, value_314, True)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_316 = local_t2p_l2825_7f01bf7a72_263
                    value_317 = value_316 + 1.0
                    local_t2p_l2825_7f01bf7a72_263 = value_317
                except _Continue:
                    continue
                except _Break:
                    break
            local_t2p_l2829_46c3f3d9ea_317 = 0.0
            while True:
                value_319 = local_t2p_l2829_46c3f3d9ea_317
                value_320 = local_t2p_l2822_87e959a3f5_257
                if value_320 is None:
                    raise PortableFault(1, None)
                value_321 = value_320._value if not value_320._state else value_320.get()
                value_322 = len(value_321.cells)
                value_323 = int(value_322) & ((1 << 64) - 1)
                value_324 = float(value_323)
                value_325 = value_319 < value_324
                value_326 = value_325
                if not value_326:
                    break
                try:
                    value_327 = local_t2p_l2803_0569d49b4d_6
                    if value_327 is None:
                        raise PortableFault(1, None)
                    value_328 = value_327._value if not value_327._state else value_327.get()
                    value_329 = local_t2p_l2822_87e959a3f5_257
                    if value_329 is None:
                        raise PortableFault(1, None)
                    value_330 = value_329._value if not value_329._state else value_329.get()
                    value_331 = local_t2p_l2829_46c3f3d9ea_317
                    value_332 = value_331
                    if math.isnan(value_332):
                        value_332 = 0
                    elif math.isinf(value_332):
                        value_332 = ((1 << 64) - 1) if value_332 > 0 else 0
                    else:
                        value_332 = int(value_332)
                    value_333 = int(value_332) & ((1 << 64) - 1)
                    if value_333 < 0 or value_333 >= len(value_330.cells):
                        raise PortableFault(1, None)
                    value_334 = value_330.cells[value_333]
                    value_334 = value_334._value if not value_334._state else value_334.get()
                    value_335 = value_328.capacity
                    try:
                        value_328.cells.append(_Cell(value_334))
                        value_336 = len(value_328.cells)
                        value_328.capacity = value_335 if value_336 <= value_335 else max(value_336, max(1, value_335 * 2))
                        if value_328.capacity != value_335:
                            value_328.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_337 = local_t2p_l2829_46c3f3d9ea_317
                    value_338 = value_337 + 1.0
                    local_t2p_l2829_46c3f3d9ea_317 = value_338
                except _Continue:
                    continue
                except _Break:
                    break
            local_t2p_l2830_06e9b8a91d_338 = 0.0
            while True:
                value_340 = local_t2p_l2830_06e9b8a91d_338
                value_341 = local_t2p_l2810_ed32808df7_100
                if value_341.tag != 30:
                    raise PortableFault(1, None)
                value_342 = (value_341._payload[0] if type(value_341._payload) is tuple else value_341._payload[0].get())
                if value_342 is None:
                    raise PortableFault(1, None)
                value_343 = value_342._value if not value_342._state else value_342.get()
                value_344 = len(value_343.cells)
                value_345 = int(value_344) & ((1 << 64) - 1)
                value_346 = float(value_345)
                value_347 = value_340 < value_346
                value_348 = value_347
                if not value_348:
                    break
                try:
                    value_349 = local_t2p_l2810_ed32808df7_100
                    if value_349.tag != 30:
                        raise PortableFault(1, None)
                    value_350 = (value_349._payload[0] if type(value_349._payload) is tuple else value_349._payload[0].get())
                    if value_350 is None:
                        raise PortableFault(1, None)
                    value_351 = value_350._value if not value_350._state else value_350.get()
                    value_352 = local_t2p_l2830_06e9b8a91d_338
                    value_353 = value_352
                    if math.isnan(value_353):
                        value_353 = 0
                    elif math.isinf(value_353):
                        value_353 = ((1 << 64) - 1) if value_353 > 0 else 0
                    else:
                        value_353 = int(value_353)
                    value_354 = int(value_353) & ((1 << 64) - 1)
                    if value_354 < 0 or value_354 >= len(value_351.cells):
                        raise PortableFault(1, None)
                    value_355 = value_351.cells[value_354]
                    value_355 = value_355._value if not value_355._state else value_355.get()
                    if value_355 is None:
                        raise PortableFault(1, None)
                    value_356 = value_355._value if not value_355._state else value_355.get()
                    value_357 = (value_356._fields[0].get() if value_356._addressed & (1 << 0) else value_356._fields[0])
                    local_t2p_l2831_ff698e289d_357 = value_357
                    value_359 = local_t2p_l2831_ff698e289d_357
                    value_360 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_359, True)
                    value_361 = value_360 < 0.0
                    if value_361:
                        value_362 = local_t2p_l2803_0569d49b4d_6
                        if value_362 is None:
                            raise PortableFault(1, None)
                        value_363 = value_362._value if not value_362._state else value_362.get()
                        value_364 = local_t2p_l2831_ff698e289d_357
                        value_365 = value_363.capacity
                        try:
                            value_363.cells.append(_Cell(value_364))
                            value_366 = len(value_363.cells)
                            value_363.capacity = value_365 if value_366 <= value_365 else max(value_366, max(1, value_365 * 2))
                            if value_363.capacity != value_365:
                                value_363.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_367 = local_t2p_l2830_06e9b8a91d_338
                    value_368 = value_367 + 1.0
                    local_t2p_l2830_06e9b8a91d_338 = value_368
                except _Continue:
                    continue
                except _Break:
                    break
            value_369 = local_t2p_l2803_0569d49b4d_6
            return value_369
        else:
            pass
        value_370 = _Vector([], 0)
        local_t2p_l2832_bc805943a5_370 = _Cell(value_370)
        value_372 = local_t2p_l2832_bc805943a5_370
        value_373 = value_372
        local_t2p_l2833_48273588a6_373 = value_373
        value_375 = _Vector([], 0)
        local_t2p_l2834_9e271826bf_375 = _Cell(value_375)
        value_377 = local_t2p_l2834_9e271826bf_375
        value_378 = value_377
        local_t2p_l2835_b54cb63013_378 = value_378
        value_380 = _Vector([], 0)
        local_t2p_l2836_8b350e58bf_380 = _Cell(value_380)
        value_382 = local_t2p_l2836_8b350e58bf_380
        value_383 = value_382
        local_t2p_l2837_08f82a80b7_383 = value_383
        value_385 = local_t2p_l2810_ed32808df7_100
        value_386 = _storage._read_tag_f170232bf178d6(value_385, None)
        value_387 = value_386 == 3
        if value_387:
            local_t2p_l2838_670635f262_387 = 0.0
            while True:
                value_389 = local_t2p_l2838_670635f262_387
                value_390 = local_t2p_l2810_ed32808df7_100
                if value_390.tag != 3:
                    raise PortableFault(1, None)
                value_391 = (value_390._payload[0] if type(value_390._payload) is tuple else value_390._payload[0].get())
                if value_391 is None:
                    raise PortableFault(1, None)
                value_392 = value_391._value if not value_391._state else value_391.get()
                value_393 = len(value_392.cells)
                value_394 = int(value_393) & ((1 << 64) - 1)
                value_395 = float(value_394)
                value_396 = value_389 < value_395
                value_397 = value_396
                if not value_397:
                    break
                try:
                    value_398 = local_t2p_l2810_ed32808df7_100
                    if value_398.tag != 3:
                        raise PortableFault(1, None)
                    value_399 = (value_398._payload[1] if type(value_398._payload) is tuple else value_398._payload[1].get())
                    if value_399 is None:
                        raise PortableFault(1, None)
                    value_400 = value_399._value if not value_399._state else value_399.get()
                    value_401 = local_t2p_l2838_670635f262_387
                    value_402 = value_401
                    if math.isnan(value_402):
                        value_402 = 0
                    elif math.isinf(value_402):
                        value_402 = ((1 << 64) - 1) if value_402 > 0 else 0
                    else:
                        value_402 = int(value_402)
                    value_403 = int(value_402) & ((1 << 64) - 1)
                    if value_403 < 0 or value_403 >= len(value_400.cells):
                        raise PortableFault(1, None)
                    value_404 = value_400.cells[value_403]
                    value_404 = value_404._value if not value_404._state else value_404.get()
                    if value_404:
                        value_405 = local_t2p_l2833_48273588a6_373
                        if value_405 is None:
                            raise PortableFault(1, None)
                        value_406 = value_405._value if not value_405._state else value_405.get()
                        value_407 = local_t2p_l2838_670635f262_387
                        local_t2p_l2839_c79ffa820d_407 = value_407
                        value_409 = local_t2p_l2839_c79ffa820d_407
                        value_410 = value_409 == 0.0
                        if value_410:
                            value_411 = "0"
                        else:
                            value_412 = local_t2p_l2839_c79ffa820d_407
                            value_413 = _t2p_float_text(value_412, 64, "Decimal")
                            value_411 = value_413
                        value_414 = value_411
                        value_415 = value_414 + ""
                        value_416 = "" + value_415
                        value_417 = value_406.capacity
                        try:
                            value_406.cells.append(_Cell(value_416))
                            value_418 = len(value_406.cells)
                            value_406.capacity = value_417 if value_418 <= value_417 else max(value_418, max(1, value_417 * 2))
                            if value_406.capacity != value_417:
                                value_406.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_419 = local_t2p_l2837_08f82a80b7_383
                        if value_419 is None:
                            raise PortableFault(1, None)
                        value_420 = value_419._value if not value_419._state else value_419.get()
                        value_421 = local_t2p_l2838_670635f262_387
                        value_422 = value_420.capacity
                        try:
                            value_420.cells.append(_Cell(value_421))
                            value_423 = len(value_420.cells)
                            value_420.capacity = value_422 if value_423 <= value_422 else max(value_423, max(1, value_422 * 2))
                            if value_420.capacity != value_422:
                                value_420.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_424 = local_t2p_l2838_670635f262_387
                    value_425 = value_424 + 1.0
                    local_t2p_l2838_670635f262_387 = value_425
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_426 = local_t2p_l2810_ed32808df7_100
        value_427 = _storage._read_tag_f170232bf178d6(value_426, None)
        value_428 = value_427 == 33
        if value_428:
            local_t2p_l2840_81ff64ef66_428 = 0.0
            while True:
                value_430 = local_t2p_l2840_81ff64ef66_428
                value_431 = local_t2p_l2810_ed32808df7_100
                if value_431.tag != 33:
                    raise PortableFault(1, None)
                value_432 = (value_431._payload[0] if type(value_431._payload) is tuple else value_431._payload[0].get())
                if value_432 is None:
                    raise PortableFault(1, None)
                value_433 = value_432._value if not value_432._state else value_432.get()
                value_434 = (value_433._fields[2].get() if value_433._addressed & (1 << 2) else value_433._fields[2])
                value_435 = value_430 < value_434
                value_436 = value_435
                if not value_436:
                    break
                try:
                    value_437 = local_t2p_l2833_48273588a6_373
                    if value_437 is None:
                        raise PortableFault(1, None)
                    value_438 = value_437._value if not value_437._state else value_437.get()
                    value_439 = local_t2p_l2840_81ff64ef66_428
                    local_t2p_l2841_db0f8ef34d_439 = value_439
                    value_441 = local_t2p_l2841_db0f8ef34d_439
                    value_442 = value_441 == 0.0
                    if value_442:
                        value_443 = "0"
                    else:
                        value_444 = local_t2p_l2841_db0f8ef34d_439
                        value_445 = _t2p_float_text(value_444, 64, "Decimal")
                        value_443 = value_445
                    value_446 = value_443
                    value_447 = value_446 + ""
                    value_448 = "" + value_447
                    value_449 = value_438.capacity
                    try:
                        value_438.cells.append(_Cell(value_448))
                        value_450 = len(value_438.cells)
                        value_438.capacity = value_449 if value_450 <= value_449 else max(value_450, max(1, value_449 * 2))
                        if value_438.capacity != value_449:
                            value_438.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_451 = local_t2p_l2837_08f82a80b7_383
                    if value_451 is None:
                        raise PortableFault(1, None)
                    value_452 = value_451._value if not value_451._state else value_451.get()
                    value_453 = local_t2p_l2840_81ff64ef66_428
                    value_454 = value_452.capacity
                    try:
                        value_452.cells.append(_Cell(value_453))
                        value_455 = len(value_452.cells)
                        value_452.capacity = value_454 if value_455 <= value_454 else max(value_455, max(1, value_454 * 2))
                        if value_452.capacity != value_454:
                            value_452.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_456 = local_t2p_l2840_81ff64ef66_428
                    value_457 = value_456 + 1.0
                    local_t2p_l2840_81ff64ef66_428 = value_457
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l2842_8fdfd07cf8_457 = 0.0
        while True:
            value_459 = local_t2p_l2842_8fdfd07cf8_457
            value_460 = local_t2p_l2809_0debf99127_95
            if value_460 is None:
                raise PortableFault(1, None)
            value_461 = value_460._value if not value_460._state else value_460.get()
            value_462 = (value_461._fields[3].get() if value_461._addressed & (1 << 3) else value_461._fields[3])
            if value_462 is None:
                raise PortableFault(1, None)
            value_463 = value_462._value if not value_462._state else value_462.get()
            value_464 = len(value_463.cells)
            value_465 = int(value_464) & ((1 << 64) - 1)
            value_466 = float(value_465)
            value_467 = value_459 < value_466
            value_468 = value_467
            if not value_468:
                break
            try:
                value_469 = local_t2p_l2809_0debf99127_95
                if value_469 is None:
                    raise PortableFault(1, None)
                value_470 = value_469._value if not value_469._state else value_469.get()
                value_471 = (value_470._fields[3].get() if value_470._addressed & (1 << 3) else value_470._fields[3])
                if value_471 is None:
                    raise PortableFault(1, None)
                value_472 = value_471._value if not value_471._state else value_471.get()
                value_473 = local_t2p_l2842_8fdfd07cf8_457
                value_474 = value_473
                if math.isnan(value_474):
                    value_474 = 0
                elif math.isinf(value_474):
                    value_474 = ((1 << 64) - 1) if value_474 > 0 else 0
                else:
                    value_474 = int(value_474)
                value_475 = int(value_474) & ((1 << 64) - 1)
                if value_475 < 0 or value_475 >= len(value_472.cells):
                    raise PortableFault(1, None)
                value_476 = value_472.cells[value_475]
                value_476 = value_476._value if not value_476._state else value_476.get()
                local_t2p_l2843_3e13e3fdcc_476 = value_476
                value_478 = local_t2p_l2843_3e13e3fdcc_476
                if value_478 is None:
                    raise PortableFault(1, None)
                value_479 = value_478._value if not value_478._state else value_478.get()
                value_480 = (value_479._fields[0].get() if value_479._addressed & (1 << 0) else value_479._fields[0])
                value_481 = value_480.tag
                value_482 = value_481 == 4
                value_483 = value_482
                if value_482:
                    value_484 = local_t2p_l2843_3e13e3fdcc_476
                    if value_484 is None:
                        raise PortableFault(1, None)
                    value_485 = value_484._value if not value_484._state else value_484.get()
                    value_486 = (value_485._fields[5].get() if value_485._addressed & (1 << 5) else value_485._fields[5])
                    value_487 = value_486
                    if not value_486:
                        value_488 = local_t2p_l2801_c641143c4d_1
                        value_489 = not (value_488)
                        value_487 = value_489
                    value_483 = value_487
                if value_483:
                    value_490 = local_t2p_l2843_3e13e3fdcc_476
                    if value_490 is None:
                        raise PortableFault(1, None)
                    value_491 = value_490._value if not value_490._state else value_490.get()
                    value_492 = (value_491._fields[0].get() if value_491._addressed & (1 << 0) else value_491._fields[0])
                    if value_492.tag != 4:
                        raise PortableFault(1, None)
                    value_493 = (value_492._payload[0] if type(value_492._payload) is tuple else value_492._payload[0].get())
                    value_494 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_493, True)
                    local_t2p_l2844_52f5119ac8_494 = value_494
                    value_496 = local_t2p_l2844_52f5119ac8_494
                    value_497 = value_496 >= 0.0
                    value_498 = value_497
                    if value_497:
                        value_499 = local_t2p_l2810_ed32808df7_100
                        value_500 = _storage._read_tag_f170232bf178d6(value_499, None)
                        value_501 = value_500 == 3
                        value_502 = value_501
                        if value_501:
                            value_503 = local_t2p_l2844_52f5119ac8_494
                            value_504 = local_t2p_l2810_ed32808df7_100
                            if value_504.tag != 3:
                                raise PortableFault(1, None)
                            value_505 = (value_504._payload[0] if type(value_504._payload) is tuple else value_504._payload[0].get())
                            if value_505 is None:
                                raise PortableFault(1, None)
                            value_506 = value_505._value if not value_505._state else value_505.get()
                            value_507 = len(value_506.cells)
                            value_508 = int(value_507) & ((1 << 64) - 1)
                            value_509 = float(value_508)
                            value_510 = value_503 < value_509
                            value_502 = value_510
                        value_511 = value_502
                        if value_502:
                            value_512 = local_t2p_l2810_ed32808df7_100
                            if value_512.tag != 3:
                                raise PortableFault(1, None)
                            value_513 = (value_512._payload[1] if type(value_512._payload) is tuple else value_512._payload[1].get())
                            if value_513 is None:
                                raise PortableFault(1, None)
                            value_514 = value_513._value if not value_513._state else value_513.get()
                            value_515 = local_t2p_l2844_52f5119ac8_494
                            value_516 = value_515
                            if math.isnan(value_516):
                                value_516 = 0
                            elif math.isinf(value_516):
                                value_516 = ((1 << 64) - 1) if value_516 > 0 else 0
                            else:
                                value_516 = int(value_516)
                            value_517 = int(value_516) & ((1 << 64) - 1)
                            if value_517 < 0 or value_517 >= len(value_514.cells):
                                raise PortableFault(1, None)
                            value_518 = value_514.cells[value_517]
                            value_518 = value_518._value if not value_518._state else value_518.get()
                            value_511 = value_518
                        value_519 = not (value_511)
                        value_498 = value_519
                    if value_498:
                        value_520 = local_t2p_l2837_08f82a80b7_383
                        if value_520 is None:
                            raise PortableFault(1, None)
                        value_521 = value_520._value if not value_520._state else value_520.get()
                        value_522 = len(value_521.cells)
                        value_523 = int(value_522) & ((1 << 64) - 1)
                        value_524 = float(value_523)
                        local_t2p_l2845_44f7e27253_524 = value_524
                        while True:
                            value_526 = local_t2p_l2845_44f7e27253_524
                            value_527 = value_526 > 0.0
                            value_528 = value_527
                            if value_527:
                                value_529 = local_t2p_l2837_08f82a80b7_383
                                if value_529 is None:
                                    raise PortableFault(1, None)
                                value_530 = value_529._value if not value_529._state else value_529.get()
                                value_531 = local_t2p_l2845_44f7e27253_524
                                value_532 = value_531 - 1.0
                                value_533 = value_532
                                if math.isnan(value_533):
                                    value_533 = 0
                                elif math.isinf(value_533):
                                    value_533 = ((1 << 64) - 1) if value_533 > 0 else 0
                                else:
                                    value_533 = int(value_533)
                                value_534 = int(value_533) & ((1 << 64) - 1)
                                if value_534 < 0 or value_534 >= len(value_530.cells):
                                    raise PortableFault(1, None)
                                value_535 = value_530.cells[value_534]
                                value_535 = value_535._value if not value_535._state else value_535.get()
                                value_536 = local_t2p_l2844_52f5119ac8_494
                                value_537 = value_535 > value_536
                                value_528 = value_537
                            value_538 = value_528
                            if not value_538:
                                break
                            try:
                                value_539 = local_t2p_l2845_44f7e27253_524
                                value_540 = value_539 - 1.0
                                local_t2p_l2845_44f7e27253_524 = value_540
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
                        value_541 = local_t2p_l2833_48273588a6_373
                        value_542 = local_t2p_l2837_08f82a80b7_383
                        value_543 = local_t2p_l2845_44f7e27253_524
                        value_544 = local_t2p_l2843_3e13e3fdcc_476
                        if value_544 is None:
                            raise PortableFault(1, None)
                        value_545 = value_544._value if not value_544._state else value_544.get()
                        value_546 = (value_545._fields[0].get() if value_545._addressed & (1 << 0) else value_545._fields[0])
                        if value_546.tag != 4:
                            raise PortableFault(1, None)
                        value_547 = (value_546._payload[0] if type(value_546._payload) is tuple else value_546._payload[0].get())
                        value_548 = local_t2p_l2844_52f5119ac8_494
                        value_549 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_541, value_542, value_543, value_547, value_548, True)
                    else:
                        value_550 = local_t2p_l2844_52f5119ac8_494
                        value_551 = value_550 < 0.0
                        value_552 = value_551
                        if value_551:
                            value_553 = local_t2p_l2810_ed32808df7_100
                            value_554 = _storage._read_tag_f170232bf178d6(value_553, None)
                            value_555 = value_554 == 3
                            value_556 = value_555
                            if value_555:
                                value_557 = local_t2p_l2843_3e13e3fdcc_476
                                if value_557 is None:
                                    raise PortableFault(1, None)
                                value_558 = value_557._value if not value_557._state else value_557.get()
                                value_559 = (value_558._fields[0].get() if value_558._addressed & (1 << 0) else value_558._fields[0])
                                if value_559.tag != 4:
                                    raise PortableFault(1, None)
                                value_560 = (value_559._payload[0] if type(value_559._payload) is tuple else value_559._payload[0].get())
                                value_561 = value_560 == "length"
                                value_556 = value_561
                            value_562 = not (value_556)
                            value_552 = value_562
                        if value_552:
                            value_563 = local_t2p_l2835_b54cb63013_378
                            if value_563 is None:
                                raise PortableFault(1, None)
                            value_564 = value_563._value if not value_563._state else value_563.get()
                            value_565 = local_t2p_l2843_3e13e3fdcc_476
                            if value_565 is None:
                                raise PortableFault(1, None)
                            value_566 = value_565._value if not value_565._state else value_565.get()
                            value_567 = (value_566._fields[0].get() if value_566._addressed & (1 << 0) else value_566._fields[0])
                            if value_567.tag != 4:
                                raise PortableFault(1, None)
                            value_568 = (value_567._payload[0] if type(value_567._payload) is tuple else value_567._payload[0].get())
                            value_569 = value_564.capacity
                            try:
                                value_564.cells.append(_Cell(value_568))
                                value_570 = len(value_564.cells)
                                value_564.capacity = value_569 if value_570 <= value_569 else max(value_570, max(1, value_569 * 2))
                                if value_564.capacity != value_569:
                                    value_564.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_571 = local_t2p_l2842_8fdfd07cf8_457
                value_572 = value_571 + 1.0
                local_t2p_l2842_8fdfd07cf8_457 = value_572
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l2846_5d05969dbe_572 = 0.0
        while True:
            value_574 = local_t2p_l2846_5d05969dbe_572
            value_575 = local_t2p_l2833_48273588a6_373
            if value_575 is None:
                raise PortableFault(1, None)
            value_576 = value_575._value if not value_575._state else value_575.get()
            value_577 = len(value_576.cells)
            value_578 = int(value_577) & ((1 << 64) - 1)
            value_579 = float(value_578)
            value_580 = value_574 < value_579
            value_581 = value_580
            if not value_581:
                break
            try:
                value_582 = local_t2p_l2803_0569d49b4d_6
                if value_582 is None:
                    raise PortableFault(1, None)
                value_583 = value_582._value if not value_582._state else value_582.get()
                value_584 = local_t2p_l2833_48273588a6_373
                if value_584 is None:
                    raise PortableFault(1, None)
                value_585 = value_584._value if not value_584._state else value_584.get()
                value_586 = local_t2p_l2846_5d05969dbe_572
                value_587 = value_586
                if math.isnan(value_587):
                    value_587 = 0
                elif math.isinf(value_587):
                    value_587 = ((1 << 64) - 1) if value_587 > 0 else 0
                else:
                    value_587 = int(value_587)
                value_588 = int(value_587) & ((1 << 64) - 1)
                if value_588 < 0 or value_588 >= len(value_585.cells):
                    raise PortableFault(1, None)
                value_589 = value_585.cells[value_588]
                value_589 = value_589._value if not value_589._state else value_589.get()
                value_590 = value_583.capacity
                try:
                    value_583.cells.append(_Cell(value_589))
                    value_591 = len(value_583.cells)
                    value_583.capacity = value_590 if value_591 <= value_590 else max(value_591, max(1, value_590 * 2))
                    if value_583.capacity != value_590:
                        value_583.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_592 = local_t2p_l2846_5d05969dbe_572
                value_593 = value_592 + 1.0
                local_t2p_l2846_5d05969dbe_572 = value_593
            except _Continue:
                continue
            except _Break:
                break
        value_594 = local_t2p_l2801_c641143c4d_1
        value_595 = not (value_594)
        value_596 = value_595
        if value_595:
            value_597 = local_t2p_l2810_ed32808df7_100
            value_598 = _storage._read_tag_f170232bf178d6(value_597, None)
            value_599 = value_598 == 3
            value_596 = value_599
        if value_596:
            value_600 = local_t2p_l2803_0569d49b4d_6
            if value_600 is None:
                raise PortableFault(1, None)
            value_601 = value_600._value if not value_600._state else value_600.get()
            value_602 = value_601.capacity
            try:
                value_601.cells.append(_Cell("length"))
                value_603 = len(value_601.cells)
                value_601.capacity = value_602 if value_603 <= value_602 else max(value_603, max(1, value_602 * 2))
                if value_601.capacity != value_602:
                    value_601.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        local_t2p_l2847_1a874daf27_603 = 0.0
        while True:
            value_605 = local_t2p_l2847_1a874daf27_603
            value_606 = local_t2p_l2835_b54cb63013_378
            if value_606 is None:
                raise PortableFault(1, None)
            value_607 = value_606._value if not value_606._state else value_606.get()
            value_608 = len(value_607.cells)
            value_609 = int(value_608) & ((1 << 64) - 1)
            value_610 = float(value_609)
            value_611 = value_605 < value_610
            value_612 = value_611
            if not value_612:
                break
            try:
                value_613 = local_t2p_l2803_0569d49b4d_6
                if value_613 is None:
                    raise PortableFault(1, None)
                value_614 = value_613._value if not value_613._state else value_613.get()
                value_615 = local_t2p_l2835_b54cb63013_378
                if value_615 is None:
                    raise PortableFault(1, None)
                value_616 = value_615._value if not value_615._state else value_615.get()
                value_617 = local_t2p_l2847_1a874daf27_603
                value_618 = value_617
                if math.isnan(value_618):
                    value_618 = 0
                elif math.isinf(value_618):
                    value_618 = ((1 << 64) - 1) if value_618 > 0 else 0
                else:
                    value_618 = int(value_618)
                value_619 = int(value_618) & ((1 << 64) - 1)
                if value_619 < 0 or value_619 >= len(value_616.cells):
                    raise PortableFault(1, None)
                value_620 = value_616.cells[value_619]
                value_620 = value_620._value if not value_620._state else value_620.get()
                value_621 = value_614.capacity
                try:
                    value_614.cells.append(_Cell(value_620))
                    value_622 = len(value_614.cells)
                    value_614.capacity = value_621 if value_622 <= value_621 else max(value_622, max(1, value_621 * 2))
                    if value_614.capacity != value_621:
                        value_614.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_623 = local_t2p_l2847_1a874daf27_603
                value_624 = value_623 + 1.0
                local_t2p_l2847_1a874daf27_603 = value_624
            except _Continue:
                continue
            except _Break:
                break
        value_625 = local_t2p_l2803_0569d49b4d_6
        return value_625
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f = False
def fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, local_t2p_l2851_bdb525e834_0, local_t2p_l2852_530140f03a_1, local_t2p_l2853_07ca7b0b3b_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f"
    if not _by_value:
        local_t2p_l2851_bdb525e834_0 = local_t2p_l2851_bdb525e834_0._value if not local_t2p_l2851_bdb525e834_0._state else local_t2p_l2851_bdb525e834_0.get()
        local_t2p_l2852_530140f03a_1 = local_t2p_l2852_530140f03a_1._value if not local_t2p_l2852_530140f03a_1._state else local_t2p_l2852_530140f03a_1.get()
        local_t2p_l2853_07ca7b0b3b_2 = local_t2p_l2853_07ca7b0b3b_2._value if not local_t2p_l2853_07ca7b0b3b_2._state else local_t2p_l2853_07ca7b0b3b_2.get()
    global _linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f = True
    try:
        value_4 = local_t2p_l2851_bdb525e834_0
        value_5 = value_4.tag
        value_6 = value_5 == 4
        if value_6:
            value_7 = local_t2p_l2852_530140f03a_1
            value_8 = value_7.tag
            value_9 = value_8 == 4
            if value_9:
                value_11 = local_t2p_l2852_530140f03a_1
                if value_11.tag != 4:
                    raise PortableFault(1, None)
                value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_12, True)
                value_10 = value_13
            else:
                value_14 = -(1.0)
                value_10 = value_14
            local_t2p_l2854_057b14c808_14 = value_10
            value_16 = local_t2p_l2854_057b14c808_14
            value_17 = value_16 >= 0.0
            value_18 = value_17
            if value_17:
                value_19 = local_t2p_l2854_057b14c808_14
                value_20 = local_t2p_l2851_bdb525e834_0
                if value_20.tag != 4:
                    raise PortableFault(1, None)
                value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                value_22 = len(value_21.encode('utf-16-le')) // 2
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_19 < value_24
                value_18 = value_25
            return value_18
        else:
            pass
        value_26 = local_t2p_l2851_bdb525e834_0
        value_27 = value_26.tag
        value_28 = value_27 != 7
        if value_28:
            return False
        else:
            pass
        value_29 = local_t2p_l2851_bdb525e834_0
        if value_29.tag != 7:
            raise PortableFault(1, None)
        value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[6].get() if value_31._addressed & (1 << 6) else value_31._fields[6])
        value_33 = _storage._copy_f170232bf178d6(value_32, False)
        local_t2p_l2855_6f52219a3d_33 = value_33
        value_35 = local_t2p_l2855_6f52219a3d_33
        value_36 = _storage._read_tag_f170232bf178d6(value_35, None)
        value_37 = value_36 == 1
        if value_37:
            value_38 = local_t2p_l2851_bdb525e834_0
            value_39 = local_t2p_l2852_530140f03a_1
            value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_38, value_39, True)
            local_t2p_l2856_5d0ed34e59_40 = value_40
            value_42 = local_t2p_l2856_5d0ed34e59_40
            value_43 = value_42.tag
            value_44 = value_43 != 0
            value_45 = value_44
            if value_44:
                value_46 = local_t2p_l2856_5d0ed34e59_40
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "enumerable", True)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                value_45 = value_48
            return value_45
        else:
            pass
        value_49 = local_t2p_l2855_6f52219a3d_33
        value_50 = _storage._read_tag_f170232bf178d6(value_49, None)
        value_51 = value_50 == 30
        value_52 = value_51
        if value_51:
            value_53 = local_t2p_l2852_530140f03a_1
            value_54 = value_53.tag
            value_55 = value_54 == 4
            value_52 = value_55
        if value_52:
            value_56 = local_t2p_l2855_6f52219a3d_33
            if value_56.tag != 30:
                raise PortableFault(1, None)
            value_57 = (value_56._payload[1] if type(value_56._payload) is tuple else value_56._payload[1].get())
            value_58 = local_t2p_l2852_530140f03a_1
            if value_58.tag != 4:
                raise PortableFault(1, None)
            value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
            value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_57, value_59, True)
            local_t2p_l2857_f78e45654b_60 = value_60
            value_62 = local_t2p_l2857_f78e45654b_60
            value_63 = value_62 < 0.0
            if value_63:
                return False
            else:
                pass
            value_64 = local_t2p_l2855_6f52219a3d_33
            if value_64.tag != 30:
                raise PortableFault(1, None)
            value_65 = (value_64._payload[0] if type(value_64._payload) is tuple else value_64._payload[0].get())
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = local_t2p_l2857_f78e45654b_60
            value_68 = value_67
            if math.isnan(value_68):
                value_68 = 0
            elif math.isinf(value_68):
                value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
            else:
                value_68 = int(value_68)
            value_69 = int(value_68) & ((1 << 64) - 1)
            if value_69 < 0 or value_69 >= len(value_66.cells):
                raise PortableFault(1, None)
            value_70 = value_66.cells[value_69]
            value_70 = value_70._value if not value_70._state else value_70.get()
            value_71 = local_t2p_l2853_07ca7b0b3b_2
            value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_70, value_71, True)
            return True
        else:
            pass
        value_73 = local_t2p_l2855_6f52219a3d_33
        value_74 = _storage._read_tag_f170232bf178d6(value_73, None)
        value_75 = value_74 == 3
        if value_75:
            value_76 = local_t2p_l2852_530140f03a_1
            value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_76, "length", True)
            if value_77:
                return False
            else:
                pass
            value_78 = local_t2p_l2852_530140f03a_1
            value_79 = value_78.tag
            value_80 = value_79 == 4
            if value_80:
                value_82 = local_t2p_l2852_530140f03a_1
                if value_82.tag != 4:
                    raise PortableFault(1, None)
                value_83 = (value_82._payload[0] if type(value_82._payload) is tuple else value_82._payload[0].get())
                value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_83, True)
                value_81 = value_84
            else:
                value_85 = -(1.0)
                value_81 = value_85
            local_t2p_l2858_a5ea0523f1_85 = value_81
            value_87 = local_t2p_l2858_a5ea0523f1_85
            value_88 = value_87 >= 0.0
            value_89 = value_88
            if value_88:
                value_90 = local_t2p_l2858_a5ea0523f1_85
                value_91 = local_t2p_l2855_6f52219a3d_33
                if value_91.tag != 3:
                    raise PortableFault(1, None)
                value_92 = (value_91._payload[0] if type(value_91._payload) is tuple else value_91._payload[0].get())
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = len(value_93.cells)
                value_95 = int(value_94) & ((1 << 64) - 1)
                value_96 = float(value_95)
                value_97 = value_90 < value_96
                value_89 = value_97
            value_98 = value_89
            if value_89:
                value_99 = local_t2p_l2855_6f52219a3d_33
                if value_99.tag != 3:
                    raise PortableFault(1, None)
                value_100 = (value_99._payload[1] if type(value_99._payload) is tuple else value_99._payload[1].get())
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = local_t2p_l2858_a5ea0523f1_85
                value_103 = value_102
                if math.isnan(value_103):
                    value_103 = 0
                elif math.isinf(value_103):
                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                else:
                    value_103 = int(value_103)
                value_104 = int(value_103) & ((1 << 64) - 1)
                if value_104 < 0 or value_104 >= len(value_101.cells):
                    raise PortableFault(1, None)
                value_105 = value_101.cells[value_104]
                value_105 = value_105._value if not value_105._state else value_105.get()
                value_98 = value_105
            if value_98:
                return True
            else:
                pass
        else:
            pass
        value_106 = local_t2p_l2855_6f52219a3d_33
        value_107 = _storage._read_tag_f170232bf178d6(value_106, None)
        value_108 = value_107 == 33
        value_109 = value_108
        if value_108:
            value_110 = local_t2p_l2855_6f52219a3d_33
            if value_110.tag != 33:
                raise PortableFault(1, None)
            value_111 = (value_110._payload[0] if type(value_110._payload) is tuple else value_110._payload[0].get())
            value_112 = local_t2p_l2852_530140f03a_1
            value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_111, value_112, True)
            value_114 = -(2.0)
            value_115 = value_113 != value_114
            value_109 = value_115
        if value_109:
            value_116 = local_t2p_l2851_bdb525e834_0
            value_117 = local_t2p_l2852_530140f03a_1
            value_118 = unit_232313f05355.fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959(state, value_116, value_117, False, True)
            return value_118
        else:
            pass
        value_119 = local_t2p_l2851_bdb525e834_0
        if value_119.tag != 7:
            raise PortableFault(1, None)
        value_120 = (value_119._payload[0] if type(value_119._payload) is tuple else value_119._payload[0].get())
        value_121 = local_t2p_l2852_530140f03a_1
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_120, value_121, True)
        local_t2p_l2859_3c82ec4b61_122 = value_122
        value_124 = local_t2p_l2859_3c82ec4b61_122
        value_125 = value_124 >= 0.0
        value_126 = value_125
        if value_125:
            value_127 = local_t2p_l2851_bdb525e834_0
            if value_127.tag != 7:
                raise PortableFault(1, None)
            value_128 = (value_127._payload[0] if type(value_127._payload) is tuple else value_127._payload[0].get())
            if value_128 is None:
                raise PortableFault(1, None)
            value_129 = value_128._value if not value_128._state else value_128.get()
            value_130 = (value_129._fields[3].get() if value_129._addressed & (1 << 3) else value_129._fields[3])
            if value_130 is None:
                raise PortableFault(1, None)
            value_131 = value_130._value if not value_130._state else value_130.get()
            value_132 = local_t2p_l2859_3c82ec4b61_122
            value_133 = value_132
            if math.isnan(value_133):
                value_133 = 0
            elif math.isinf(value_133):
                value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
            else:
                value_133 = int(value_133)
            value_134 = int(value_133) & ((1 << 64) - 1)
            if value_134 < 0 or value_134 >= len(value_131.cells):
                raise PortableFault(1, None)
            value_135 = value_131.cells[value_134]
            value_135 = value_135._value if not value_135._state else value_135.get()
            if value_135 is None:
                raise PortableFault(1, None)
            value_136 = value_135._value if not value_135._state else value_135.get()
            value_137 = (value_136._fields[5].get() if value_136._addressed & (1 << 5) else value_136._fields[5])
            value_126 = value_137
        return value_126
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013 = False
def fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013(state, local_t2p_l2921_da523468e0_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013"
    if not _by_value:
        local_t2p_l2921_da523468e0_0 = local_t2p_l2921_da523468e0_0._value if not local_t2p_l2921_da523468e0_0._state else local_t2p_l2921_da523468e0_0.get()
    global _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013 = True
    try:
        value_2 = local_t2p_l2921_da523468e0_0
        value_3 = value_2.tag
        value_4 = value_3 == 6
        if value_4:
            value_6 = local_t2p_l2921_da523468e0_0
            if value_6.tag != 6:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            if value_9:
                value_11 = local_t2p_l2921_da523468e0_0
                if value_11.tag != 6:
                    raise PortableFault(1, None)
                value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                value_10 = value_14
            else:
                value_10 = ""
            value_15 = "Symbol(" + value_10
            value_16 = value_15 + ")"
            value_5 = value_16
        else:
            value_17 = local_t2p_l2921_da523468e0_0
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17, True)
            value_5 = value_18
        local_t2p_l2922_03dfb49f2b_18 = value_5
        value_20 = local_t2p_l2922_03dfb49f2b_18
        value_21 = "Object prototype may only be an Object or null: " + value_20
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21, True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c = False
def fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c(state, local_t2p_l3008_50fe057c14_0, local_t2p_l3009_cb549b8a5f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c"
    if not _by_value:
        local_t2p_l3009_cb549b8a5f_1 = local_t2p_l3009_cb549b8a5f_1._value if not local_t2p_l3009_cb549b8a5f_1._state else local_t2p_l3009_cb549b8a5f_1.get()
    global _linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c = True
    try:
        value_3 = local_t2p_l3009_cb549b8a5f_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3010_fc6055190d_4 = value_4
        value_6 = local_t2p_l3010_fc6055190d_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3010_fc6055190d_4
            value_11 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_10, True)
            value_9 = value_11
        value_12 = value_9
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f = False
def fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f(state, local_t2p_l3055_d150929899_0, local_t2p_l3056_654241a421_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f"
    if not _by_value:
        local_t2p_l3056_654241a421_1 = local_t2p_l3056_654241a421_1._value if not local_t2p_l3056_654241a421_1._state else local_t2p_l3056_654241a421_1.get()
    global _linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f = True
    try:
        value_3 = local_t2p_l3056_654241a421_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l3057_1f04b71e77_5 = value_5
        value_7 = local_t2p_l3057_1f04b71e77_5
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c(state, value_7, True)
        local_t2p_l3058_393c50e273_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l3059_e17b1495a5_10 = _Cell(value_10)
        value_12 = local_t2p_l3059_e17b1495a5_10
        value_13 = value_12
        local_t2p_l3060_d7dffe13b2_13 = value_13
        local_t2p_l3061_cc8022d6d4_14 = 0.0
        while True:
            value_16 = local_t2p_l3061_cc8022d6d4_14
            value_17 = local_t2p_l3058_393c50e273_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l3057_1f04b71e77_5
                value_25 = local_t2p_l3058_393c50e273_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l3061_cc8022d6d4_14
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
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_24, value_30, True, True)
                if value_31:
                    value_32 = local_t2p_l3060_d7dffe13b2_13
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l3057_1f04b71e77_5
                    value_35 = local_t2p_l3058_393c50e273_8
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l3061_cc8022d6d4_14
                    value_38 = value_37
                    if math.isnan(value_38):
                        value_38 = 0
                    elif math.isinf(value_38):
                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                    else:
                        value_38 = int(value_38)
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    if value_39 < 0 or value_39 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_40 = value_36.cells[value_39]
                    value_40 = value_40._value if not value_40._state else value_40.get()
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, value_40, True)
                    value_42 = value_33.capacity
                    try:
                        value_33.cells.append(_Cell(value_41))
                        value_43 = len(value_33.cells)
                        value_33.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                        if value_33.capacity != value_42:
                            value_33.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l3061_cc8022d6d4_14
                value_45 = value_44 + 1.0
                local_t2p_l3061_cc8022d6d4_14 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l3060_d7dffe13b2_13
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_46, True)
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72 = False
def fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72(state, local_t2p_l3070_3c97677913_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72"
    if not _by_value:
        local_t2p_l3070_3c97677913_0 = local_t2p_l3070_3c97677913_0._value if not local_t2p_l3070_3c97677913_0._state else local_t2p_l3070_3c97677913_0.get()
    global _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72 = True
    try:
        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_3 = _Cell(value_2)
        value_4 = local_t2p_l3070_3c97677913_0
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l3071_13aeff033f_6 = _Cell(value_6)
        value_8 = local_t2p_l3071_13aeff033f_6
        value_9 = value_8
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942(state, value_3, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26 = False
def fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26(state, local_t2p_l3072_0e774b8190_0, local_t2p_l3073_c6859974d5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26"
    if not _by_value:
        local_t2p_l3073_c6859974d5_1 = local_t2p_l3073_c6859974d5_1._value if not local_t2p_l3073_c6859974d5_1._state else local_t2p_l3073_c6859974d5_1.get()
    global _linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26, unit_232313f05355, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26 = True
    try:
        value_3 = local_t2p_l3073_c6859974d5_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l3074_088d5522ce_5 = value_5
        local_t2p_l3075_6087d86eba_6 = 1.0
        while True:
            value_8 = local_t2p_l3075_6087d86eba_6
            value_9 = local_t2p_l3073_c6859974d5_1
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l3073_c6859974d5_1
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l3075_6087d86eba_6
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                local_t2p_l3076_2d7ffab9e3_21 = value_21
                value_23 = local_t2p_l3074_088d5522ce_5
                value_24 = local_t2p_l3076_2d7ffab9e3_21
                value_25 = _Vector([], 0)
                local_t2p_l3077_38f4d7bd52_25 = _Cell(value_25)
                value_27 = local_t2p_l3077_38f4d7bd52_25
                value_28 = value_27
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, value_23, value_24, value_28, False, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l3075_6087d86eba_6
                value_31 = value_30 + 1.0
                local_t2p_l3075_6087d86eba_6 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = local_t2p_l3074_088d5522ce_5
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a = False
def fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a(state, local_t2p_l3110_03467bd73a_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a"
    if not _by_value:
        local_t2p_l3110_03467bd73a_0 = local_t2p_l3110_03467bd73a_0._value if not local_t2p_l3110_03467bd73a_0._state else local_t2p_l3110_03467bd73a_0.get()
    global _linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a = True
    try:
        value_2 = local_t2p_l3110_03467bd73a_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = local_t2p_l3110_03467bd73a_0
            value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_5, True)
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_6)
            local_t2p_l3111_24f8cf993e_7 = _Cell(value_7)
            value_9 = local_t2p_l3111_24f8cf993e_7
            value_10 = value_9
            return value_10
        else:
            pass
        value_11 = local_t2p_l3110_03467bd73a_0
        if value_11.tag != 7:
            raise PortableFault(1, None)
        value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
        value_15 = _storage._copy_f170232bf178d6(value_14, False)
        local_t2p_l3112_0f9e52150b_15 = value_15
        value_17 = local_t2p_l3112_0f9e52150b_15
        value_18 = _storage._read_tag_f170232bf178d6(value_17, None)
        value_19 = value_18 == 12
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l3112_0f9e52150b_15
            value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
            value_23 = value_22 == 32
            value_24 = value_23
            if value_23:
                value_25 = local_t2p_l3110_03467bd73a_0
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                value_29 = value_28 == "Error"
                value_24 = value_29
            value_20 = value_24
        if value_20:
            value_30 = local_t2p_l3110_03467bd73a_0
            if value_30.tag != 7:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_31, "name", True)
            local_t2p_l3113_ef9a7a62f9_32 = value_32
            value_34 = local_t2p_l3110_03467bd73a_0
            if value_34.tag != 7:
                raise PortableFault(1, None)
            value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
            value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_35, "message", True)
            local_t2p_l3114_2b5dd8e47c_36 = value_36
            value_38 = local_t2p_l3113_ef9a7a62f9_32
            value_39 = value_38.tag
            value_40 = value_39 == 4
            if value_40:
                value_42 = local_t2p_l3113_ef9a7a62f9_32
                if value_42.tag != 4:
                    raise PortableFault(1, None)
                value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
                value_41 = value_43
            else:
                value_41 = ""
            local_t2p_l3115_b7f9135b16_43 = value_41
            value_45 = local_t2p_l3114_2b5dd8e47c_36
            value_46 = value_45.tag
            value_47 = value_46 == 4
            if value_47:
                value_49 = local_t2p_l3114_2b5dd8e47c_36
                if value_49.tag != 4:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                value_48 = value_50
            else:
                value_48 = ""
            local_t2p_l3116_c5b73a65bf_50 = value_48
            value_52 = local_t2p_l3115_b7f9135b16_43
            value_53 = value_52 == ""
            if value_53:
                value_55 = local_t2p_l3116_c5b73a65bf_50
                value_54 = value_55
            else:
                value_56 = local_t2p_l3116_c5b73a65bf_50
                value_57 = value_56 == ""
                if value_57:
                    value_59 = local_t2p_l3115_b7f9135b16_43
                    value_58 = value_59
                else:
                    value_60 = local_t2p_l3115_b7f9135b16_43
                    value_61 = value_60 + ": "
                    value_62 = local_t2p_l3116_c5b73a65bf_50
                    value_63 = value_61 + value_62
                    value_58 = value_63
                value_54 = value_58
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_54)
            local_t2p_l3117_5fc5e3bfd6_64 = _Cell(value_64)
            value_66 = local_t2p_l3117_5fc5e3bfd6_64
            value_67 = value_66
            return value_67
        else:
            pass
        value_68 = local_t2p_l3110_03467bd73a_0
        value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_68, True)
        value_70 = value_69
        if value_69:
            value_71 = local_t2p_l3112_0f9e52150b_15
            value_72 = _storage._read_tag_f170232bf178d6(value_71, None)
            value_73 = value_72 != 1
            value_70 = value_73
        if value_70:
            value_74 = local_t2p_l3110_03467bd73a_0
            value_75 = _Vector([], 0)
            local_t2p_l3118_3b84a237d3_75 = _Cell(value_75)
            value_77 = local_t2p_l3118_3b84a237d3_75
            value_78 = value_77
            value_79 = _Cell(value_78)
            value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, value_74, value_79, True)
            local_t2p_l3119_29b6ccba9a_80 = value_80
            value_82 = local_t2p_l3119_29b6ccba9a_80
            value_83 = value_82.tag
            value_84 = value_83 == 4
            value_85 = value_84
            if value_84:
                value_86 = local_t2p_l3119_29b6ccba9a_80
                if value_86.tag != 4:
                    raise PortableFault(1, None)
                value_87 = (value_86._payload[0] if type(value_86._payload) is tuple else value_86._payload[0].get())
                value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_87, True)
                value_89 = value_88 <= 128.0
                value_85 = value_89
            if value_85:
                value_90 = local_t2p_l3119_29b6ccba9a_80
                if value_90.tag != 4:
                    raise PortableFault(1, None)
                value_91 = (value_90._payload[0] if type(value_90._payload) is tuple else value_90._payload[0].get())
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_91)
                local_t2p_l3120_f328fcec97_92 = _Cell(value_92)
                value_94 = local_t2p_l3120_f328fcec97_92
                value_95 = value_94
                return value_95
            else:
                pass
            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: callable property diagnostics need the native long-source rendering profile", True)
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(False, "")
            local_t2p_l3121_ba47a88579_97 = _Cell(value_97)
            value_99 = local_t2p_l3121_ba47a88579_97
            value_100 = value_99
            return value_100
        else:
            pass
        value_101 = local_t2p_l3110_03467bd73a_0
        if value_101.tag != 7:
            raise PortableFault(1, None)
        value_102 = (value_101._payload[0] if type(value_101._payload) is tuple else value_101._payload[0].get())
        value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_102, "toString", True)
        value_104 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3
        value_104 = value_104._value if not value_104._state else value_104.get()
        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_103, value_104, True)
        value_106 = not (value_105)
        if value_106:
            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(False, "")
            local_t2p_l3122_b8f189c34b_107 = _Cell(value_107)
            value_109 = local_t2p_l3122_b8f189c34b_107
            value_110 = value_109
            return value_110
        else:
            pass
        value_111 = local_t2p_l3110_03467bd73a_0
        if value_111.tag != 7:
            raise PortableFault(1, None)
        value_112 = (value_111._payload[0] if type(value_111._payload) is tuple else value_111._payload[0].get())
        value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_112, "constructor", True)
        value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636(state, value_113, True)
        local_t2p_l3123_8779e9e419_114 = value_114
        value_116 = local_t2p_l3123_8779e9e419_114
        value_117 = value_116 == ""
        if value_117:
            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(False, "")
            local_t2p_l3124_e78ff10980_118 = _Cell(value_118)
            value_120 = local_t2p_l3124_e78ff10980_118
            value_121 = value_120
            return value_121
        else:
            pass
        value_122 = local_t2p_l3123_8779e9e419_114
        value_123 = value_122 + ">"
        value_124 = "#<" + value_123
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_124)
        local_t2p_l3125_a94cffe735_125 = _Cell(value_125)
        value_127 = local_t2p_l3125_a94cffe735_125
        value_128 = value_127
        return value_128
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, local_t2p_l3217_77cf40e605_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d"
    if not _by_value:
        local_t2p_l3217_77cf40e605_0 = local_t2p_l3217_77cf40e605_0._value if not local_t2p_l3217_77cf40e605_0._state else local_t2p_l3217_77cf40e605_0.get()
    _leaf_result = None
    value_2 = local_t2p_l3217_77cf40e605_0
    value_3 = value_2.tag
    value_4 = value_3 != 8
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l3217_77cf40e605_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        value_5 = value_8
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d = False
def fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, local_t2p_l3220_2dd9b2a8c0_0, local_t2p_l3221_3c150a60c9_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d"
    if not _by_value:
        local_t2p_l3220_2dd9b2a8c0_0 = local_t2p_l3220_2dd9b2a8c0_0._value if not local_t2p_l3220_2dd9b2a8c0_0._state else local_t2p_l3220_2dd9b2a8c0_0.get()
        local_t2p_l3221_3c150a60c9_1 = local_t2p_l3221_3c150a60c9_1._value if not local_t2p_l3221_3c150a60c9_1._state else local_t2p_l3221_3c150a60c9_1.get()
    global _linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d = True
    try:
        value_3 = local_t2p_l3220_2dd9b2a8c0_0
        value_4 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_3, True)
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l3221_3c150a60c9_1
            value_8 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_7, True)
            value_9 = not (value_8)
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l3220_2dd9b2a8c0_0
            value_11 = local_t2p_l3221_3c150a60c9_1
            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, "Mul", value_10, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l3220_2dd9b2a8c0_0
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_13, True)
        value_15 = local_t2p_l3221_3c150a60c9_1
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_15, True)
        value_17 = value_14 * value_16
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1 = False
def fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, local_t2p_l3222_cfa87a9e7e_0, local_t2p_l3223_9d685d90fa_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1"
    if not _by_value:
        local_t2p_l3222_cfa87a9e7e_0 = local_t2p_l3222_cfa87a9e7e_0._value if not local_t2p_l3222_cfa87a9e7e_0._state else local_t2p_l3222_cfa87a9e7e_0.get()
        local_t2p_l3223_9d685d90fa_1 = local_t2p_l3223_9d685d90fa_1._value if not local_t2p_l3223_9d685d90fa_1._state else local_t2p_l3223_9d685d90fa_1.get()
    global _linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1 = True
    try:
        value_3 = local_t2p_l3222_cfa87a9e7e_0
        value_4 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_3, True)
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l3223_9d685d90fa_1
            value_8 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_7, True)
            value_9 = not (value_8)
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l3222_cfa87a9e7e_0
            value_11 = local_t2p_l3223_9d685d90fa_1
            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, "Div", value_10, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l3222_cfa87a9e7e_0
        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_13, True)
        value_15 = local_t2p_l3223_9d685d90fa_1
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_15, True)
        if value_16 == 0.0:
            value_17 = float('nan') if value_14 == 0.0 or math.isnan(value_14) else math.copysign(float('inf'), value_14 * math.copysign(1.0, value_16))
        else:
            value_17 = value_14 / value_16
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, local_t2p_l3251_10fe7ea290_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c"
    if not _by_value:
        local_t2p_l3251_10fe7ea290_0 = local_t2p_l3251_10fe7ea290_0._value if not local_t2p_l3251_10fe7ea290_0._state else local_t2p_l3251_10fe7ea290_0.get()
    _leaf_result = None
    value_2 = local_t2p_l3251_10fe7ea290_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l3251_10fe7ea290_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141 = False
def fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141(state, local_t2p_l3300_7db9375bac_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141"
    if not _by_value:
        local_t2p_l3300_7db9375bac_0 = local_t2p_l3300_7db9375bac_0._value if not local_t2p_l3300_7db9375bac_0._state else local_t2p_l3300_7db9375bac_0.get()
    global _linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141 = True
    try:
        value_2 = local_t2p_l3300_7db9375bac_0
        value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l3300_7db9375bac_0
            value_7 = value_6 == 0.0
            value_5 = value_7
        if value_5:
            value_8 = local_t2p_l3300_7db9375bac_0
            return value_8
        else:
            pass
        value_9 = local_t2p_l3300_7db9375bac_0
        value_10 = local_t2p_l3300_7db9375bac_0
        if 1.0 == 0.0:
            value_11 = float('nan')
        else:
            try:
                value_11 = math.fmod(value_10, 1.0)
            except ValueError:
                value_11 = float('nan')
        value_12 = value_9 - value_11
        local_t2p_l3301_3ebd075ef5_12 = value_12
        value_14 = local_t2p_l3300_7db9375bac_0
        value_15 = value_14 > 0.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l3301_3ebd075ef5_12
            value_18 = local_t2p_l3300_7db9375bac_0
            value_19 = value_17 != value_18
            value_16 = value_19
        if value_16:
            value_20 = local_t2p_l3301_3ebd075ef5_12
            value_21 = value_20 + 1.0
            return value_21
        else:
            pass
        value_22 = local_t2p_l3301_3ebd075ef5_12
        value_23 = value_22 == 0.0
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l3300_7db9375bac_0
            value_26 = value_25 < 0.0
            value_24 = value_26
        if value_24:
            value_27 = -(0.0)
            return value_27
        else:
            pass
        value_28 = local_t2p_l3301_3ebd075ef5_12
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1 = False
def fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1(state, local_t2p_l3306_19165e2f02_0, local_t2p_l3307_40083859ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1"
    if not _by_value:
        local_t2p_l3307_40083859ad_1 = local_t2p_l3307_40083859ad_1._value if not local_t2p_l3307_40083859ad_1._state else local_t2p_l3307_40083859ad_1.get()
    global _linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1 = True
    try:
        value_3 = local_t2p_l3307_40083859ad_1
        value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_3, 0.0, True)
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_4, True)
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe = False
def fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe(state, local_t2p_l3416_442bdf858d_0, local_t2p_l3417_de4d0dd0af_1):
    "Generated function: fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe"
    global _linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe, unit_3c889f07539d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe:
        from pcc_js.runtime.units.runtime_source import host_entropy_c305c098f9 as unit_3c889f07539d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe = True
    try:
        value_3 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34(state)
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406 = False
def fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406(state, local_t2p_l3445_fef477ac8b_0, local_t2p_l3446_624f51f0cd_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406"
    if not _by_value:
        local_t2p_l3446_624f51f0cd_1 = local_t2p_l3446_624f51f0cd_1._value if not local_t2p_l3446_624f51f0cd_1._state else local_t2p_l3446_624f51f0cd_1.get()
    global _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406 = True
    try:
        value_3 = local_t2p_l3446_624f51f0cd_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3447_fb377e4c0a_4 = value_4
        value_6 = local_t2p_l3447_fb377e4c0a_4
        value_7 = value_6.tag
        value_8 = value_7 == 3
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3447_fb377e4c0a_4
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_11, True)
            value_9 = value_12
        value_13 = value_9
        if value_9:
            value_14 = local_t2p_l3447_fb377e4c0a_4
            if value_14.tag != 3:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if 1.0 == 0.0:
                value_16 = float('nan')
            else:
                try:
                    value_16 = math.fmod(value_15, 1.0)
                except ValueError:
                    value_16 = float('nan')
            value_17 = value_16 == 0.0
            value_13 = value_17
        value_18 = value_13
        if value_13:
            value_19 = local_t2p_l3447_fb377e4c0a_4
            if value_19.tag != 3:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            value_21 = value_20 <= 9007199254740991.0
            value_18 = value_21
        value_22 = value_18
        if value_18:
            value_23 = local_t2p_l3447_fb377e4c0a_4
            if value_23.tag != 3:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_25 = -(9007199254740991.0)
            value_26 = value_24 >= value_25
            value_22 = value_26
        value_27 = value_22
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d = False
def fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, local_t2p_l3491_9855b17314_0, local_t2p_l3492_880fc14f88_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d"
    if not _by_value:
        local_t2p_l3491_9855b17314_0 = local_t2p_l3491_9855b17314_0._value if not local_t2p_l3491_9855b17314_0._state else local_t2p_l3491_9855b17314_0.get()
        local_t2p_l3492_880fc14f88_1 = local_t2p_l3492_880fc14f88_1._value if not local_t2p_l3492_880fc14f88_1._state else local_t2p_l3492_880fc14f88_1.get()
    global _linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d = True
    try:
        value_3 = local_t2p_l3491_9855b17314_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l3492_880fc14f88_1
            value_7 = value_6.tag
            value_8 = value_7 == 7
            if value_8:
                value_9 = "#<Object>"
            else:
                value_10 = local_t2p_l3492_880fc14f88_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_10, True)
                value_9 = value_11
            value_12 = "Cannot use 'in' operator to search for '" + value_9
            value_13 = local_t2p_l3491_9855b17314_0
            value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_13, True)
            value_15 = value_14 + ""
            value_16 = "' in " + value_15
            value_17 = value_12 + value_16
            value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17, True)
            return False
        else:
            pass
        value_19 = local_t2p_l3491_9855b17314_0
        value_20 = local_t2p_l3492_880fc14f88_1
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_20, True)
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_19, value_21, True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5 = False
def fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5(state, local_t2p_l3502_b90e8677f0_0, local_t2p_l3503_b2e1ac67d3_1, local_t2p_l3504_3c974b26ad_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5"
    if not _by_value:
        local_t2p_l3502_b90e8677f0_0 = local_t2p_l3502_b90e8677f0_0._value if not local_t2p_l3502_b90e8677f0_0._state else local_t2p_l3502_b90e8677f0_0.get()
        local_t2p_l3503_b2e1ac67d3_1 = local_t2p_l3503_b2e1ac67d3_1._value if not local_t2p_l3503_b2e1ac67d3_1._state else local_t2p_l3503_b2e1ac67d3_1.get()
        local_t2p_l3504_3c974b26ad_2 = local_t2p_l3504_3c974b26ad_2._value if not local_t2p_l3504_3c974b26ad_2._state else local_t2p_l3504_3c974b26ad_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5 = True
    try:
        value_4 = local_t2p_l3502_b90e8677f0_0
        value_5 = value_4.tag
        value_6 = value_5 != 0
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l3502_b90e8677f0_0
            value_9 = value_8.tag
            value_10 = value_9 != 1
            value_7 = value_10
        if value_7:
            value_11 = local_t2p_l3502_b90e8677f0_0
            return value_11
        else:
            pass
        value_12 = local_t2p_l3504_3c974b26ad_2
        value_13 = value_12 == ""
        if value_13:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this destructured value's V8 rendering is not admitted", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l3502_b90e8677f0_0
        value_16 = value_15.tag
        value_17 = value_16 == 1
        if value_17:
            value_18 = "null"
        else:
            value_18 = "undefined"
        local_t2p_l3505_0ef5cbbeff_18 = value_18
        value_20 = local_t2p_l3503_b2e1ac67d3_1
        value_21 = value_20 != ""
        if value_21:
            value_23 = local_t2p_l3503_b2e1ac67d3_1
            value_24 = value_23 + "' of '"
            value_25 = "Cannot destructure property '" + value_24
            value_26 = local_t2p_l3504_3c974b26ad_2
            value_27 = value_26 + "' as it is "
            value_28 = local_t2p_l3505_0ef5cbbeff_18
            value_29 = value_28 + "."
            value_30 = value_27 + value_29
            value_31 = value_25 + value_30
            value_22 = value_31
        else:
            value_32 = local_t2p_l3504_3c974b26ad_2
            value_33 = "Cannot destructure '" + value_32
            value_34 = local_t2p_l3505_0ef5cbbeff_18
            value_35 = value_34 + "."
            value_36 = "' as it is " + value_35
            value_37 = value_33 + value_36
            value_22 = value_37
        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_22, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472 = False
def fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, local_t2p_l3506_929d39f650_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472"
    if not _by_value:
        local_t2p_l3506_929d39f650_0 = local_t2p_l3506_929d39f650_0._value if not local_t2p_l3506_929d39f650_0._state else local_t2p_l3506_929d39f650_0.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472 = True
    try:
        value_2 = local_t2p_l3506_929d39f650_0
        value_3 = value_2.tag
        value_4 = value_3 == 0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l3506_929d39f650_0
            value_7 = value_6.tag
            value_8 = value_7 == 1
            value_5 = value_8
        if value_5:
            value_9 = local_t2p_l3506_929d39f650_0
            value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_9, True)
            value_11 = value_10 + " is not iterable"
            value_12 = "" + value_11
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l3506_929d39f650_0
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(value_15, 0.0, 0.0, False)
        local_t2p_l3507_bf992c9323_16 = _Cell(value_16)
        value_18 = local_t2p_l3507_bf992c9323_16
        value_19 = value_18
        local_t2p_l3508_14f6fda606_19 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_22 = local_t2p_l3508_14f6fda606_19
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, (value_23,))
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_24, True)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb(state, local_t2p_l3575_3c3b1571fb_0, local_t2p_l3576_49738b6733_1, local_t2p_l3577_d234fabb1c_2, local_t2p_l3578_65c3bac1b9_3, local_t2p_l3579_bbf169cd2e_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb"
    if not _by_value:
        local_t2p_l3575_3c3b1571fb_0 = local_t2p_l3575_3c3b1571fb_0._value if not local_t2p_l3575_3c3b1571fb_0._state else local_t2p_l3575_3c3b1571fb_0.get()
        local_t2p_l3578_65c3bac1b9_3 = local_t2p_l3578_65c3bac1b9_3._value if not local_t2p_l3578_65c3bac1b9_3._state else local_t2p_l3578_65c3bac1b9_3.get()
        local_t2p_l3579_bbf169cd2e_4 = local_t2p_l3579_bbf169cd2e_4._value if not local_t2p_l3579_bbf169cd2e_4._state else local_t2p_l3579_bbf169cd2e_4.get()
    try:
        value_6 = local_t2p_l3575_3c3b1571fb_0
        value_7 = local_t2p_l3578_65c3bac1b9_3
        value_8 = local_t2p_l3579_bbf169cd2e_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015 = False
def fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015(state):
    "Generated function: fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015"
    global _linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535 = False
def fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535(state):
    "Generated function: fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535"
    global _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_nextSymbolHash_16382___in_45284d625b(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_nextSymbolHash_16382___in_45284d625b"
    _leaf_result = None
    _leaf_result = 0.0
    return _leaf_result

def fn_t2p_rt_core_ts_compiledFunctionBodies_75_45b5bcda9f(state):
    "Generated function: fn_t2p_rt_core_ts_compiledFunctionBodies_75_45b5bcda9f"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_1 = _Cell(value_1)
        value_3 = local_t2p_l10_bfb1783f2d_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_uppercaseRows_189317___in_c9ef5f5a1a(state):
    "Generated function: fn_t2p_rt_core_ts_uppercaseRows_189317___in_c9ef5f5a1a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_1 = _Cell(value_1)
        value_3 = local_t2p_l19_4c1a73dcb3_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7 = False
def fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7(state):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3 = False
def fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3 = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658 = False
def fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658 = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4 = False
def fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273070____bd61417261(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53 = False
def fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53 = True
    try:
        value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf = False
def fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273970____17b0621600(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30 = False
def fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30 = True
    try:
        value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_274079____43b5596540(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b = False
def fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd = False
def fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
