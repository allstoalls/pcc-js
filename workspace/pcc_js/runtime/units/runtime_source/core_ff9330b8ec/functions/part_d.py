# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed = False
def fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed(state, local_t2p_l32_adacdc6612_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
    global _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsContinuationJob_3438____e77b2daaed = True
    try:
        value_2 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6
        value_2 = value_2._value if not value_2._state else value_2.get()
        local_t2p_l33_2273933e52_2 = value_2
        value_4 = local_t2p_l32_adacdc6612_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l33_2273933e52_2
        value_7 = _Cell(value_6)
        def value_8(capture0, capture1):
            def invoke():
                return unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04(state, capture0, capture1)
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = value_9.clone() if value_9 is not None else None
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                return value_8(value_11, value_14)
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_3522____a1f5042c04), (state, capture0, capture1,))
        value_15 = value_8(value_5, value_7)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1 = False
def fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    global _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1 = True
    try:
        value_2 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
        value_2 = value_2._value if not value_2._state else value_2.get()
        local_t2p_l35_b2aa569bbd_2 = value_2
        value_4 = local_t2p_l34_ff37ecc8ca_0
        state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.value = value_4
        value_5 = local_t2p_l35_b2aa569bbd_2
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2 = False
def fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_newObject_16848____012781e5c2"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
    global _linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newObject_16848____012781e5c2 = True
    try:
        value_3 = local_t2p_l71_410ee583b3_0
        value_4 = _Vector([], 0)
        local_t2p_l73_0c46b7f83c_4 = _Cell(value_4)
        value_6 = local_t2p_l73_0c46b7f83c_4
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0
        value_9 = local_t2p_l72_8a8b358134_1
        value_10 = _storage._copy_f170232bf178d6(value_9, False)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _Vector([], 0)
        local_t2p_l74_dfd2936577_12 = _Cell(value_12)
        value_14 = local_t2p_l74_dfd2936577_12
        value_15 = value_14
        value_16 = _Vector([], 0)
        local_t2p_l75_8904cfc5f1_16 = _Cell(value_16)
        value_18 = local_t2p_l75_8904cfc5f1_16
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(value_3, "", "", value_7, value_8, 0.0, value_10, value_11, "", True, False, "", value_15, value_19)
        local_t2p_l76_7abea40ec6_20 = _Cell(value_20)
        value_22 = local_t2p_l76_7abea40ec6_20
        value_23 = value_22
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110 = False
def fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
    global _linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110 = True
    try:
        value_3 = local_t2p_l174_40543aba3e_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
        local_t2p_l176_e12fe5541c_5 = value_5
        value_7 = local_t2p_l176_e12fe5541c_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        local_t2p_l177_6943ff4e80_11 = value_11
        value_13 = local_t2p_l177_6943ff4e80_11
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = -(1.0)
            return value_15
        else:
            pass
        value_16 = local_t2p_l177_6943ff4e80_11
        value_17 = value_16 >= 8.0
        if value_17:
            value_18 = local_t2p_l174_40543aba3e_0
            value_19 = local_t2p_l175_9a4619eb6b_1
            value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5(state, value_18, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l175_9a4619eb6b_1
        value_22 = value_21.tag
        value_23 = value_22 == 4
        if value_23:
            value_24 = local_t2p_l175_9a4619eb6b_1
            if value_24.tag != 4:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            local_t2p_l178_3fae759af4_25 = value_25
            local_t2p_l179_3f91bb9e57_26 = 0.0
            while True:
                value_28 = local_t2p_l179_3f91bb9e57_26
                value_29 = local_t2p_l177_6943ff4e80_11
                value_30 = value_28 < value_29
                value_31 = value_30
                if not value_31:
                    break
                try:
                    value_32 = local_t2p_l176_e12fe5541c_5
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l179_3f91bb9e57_26
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_33.cells):
                        raise PortableFault(1, None)
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    local_t2p_l180_1b5db7117d_39 = value_39
                    value_41 = local_t2p_l180_1b5db7117d_39
                    value_42 = value_41.tag
                    value_43 = value_42 == 4
                    value_44 = value_43
                    if value_43:
                        value_45 = local_t2p_l180_1b5db7117d_39
                        if value_45.tag != 4:
                            raise PortableFault(1, None)
                        value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
                        value_47 = local_t2p_l178_3fae759af4_25
                        value_48 = value_46 == value_47
                        value_44 = value_48
                    if value_44:
                        value_49 = local_t2p_l179_3f91bb9e57_26
                        return value_49
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_50 = local_t2p_l179_3f91bb9e57_26
                    value_51 = value_50 + 1.0
                    local_t2p_l179_3f91bb9e57_26 = value_51
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_52 = local_t2p_l175_9a4619eb6b_1
            value_53 = value_52.tag
            value_54 = value_53 == 6
            if value_54:
                value_55 = local_t2p_l175_9a4619eb6b_1
                if value_55.tag != 6:
                    raise PortableFault(1, None)
                value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
                local_t2p_l181_d33c509333_56 = value_56
                local_t2p_l182_cadb927072_57 = 0.0
                while True:
                    value_59 = local_t2p_l182_cadb927072_57
                    value_60 = local_t2p_l177_6943ff4e80_11
                    value_61 = value_59 < value_60
                    value_62 = value_61
                    if not value_62:
                        break
                    try:
                        value_63 = local_t2p_l176_e12fe5541c_5
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_65 = local_t2p_l182_cadb927072_57
                        value_66 = value_65
                        if math.isnan(value_66):
                            value_66 = 0
                        elif math.isinf(value_66):
                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                        else:
                            value_66 = int(value_66)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        if value_67 < 0 or value_67 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_68 = value_64.cells[value_67]
                        value_68 = value_68._value if not value_68._state else value_68.get()
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                        local_t2p_l183_c8ce4b4dfb_70 = value_70
                        value_72 = local_t2p_l183_c8ce4b4dfb_70
                        value_73 = value_72.tag
                        value_74 = value_73 == 6
                        value_75 = value_74
                        if value_74:
                            value_76 = local_t2p_l183_c8ce4b4dfb_70
                            if value_76.tag != 6:
                                raise PortableFault(1, None)
                            value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
                            value_78 = local_t2p_l181_d33c509333_56
                            value_79 = _reference_identity(value_77) == _reference_identity(value_78)
                            value_75 = value_79
                        if value_75:
                            value_80 = local_t2p_l182_cadb927072_57
                            return value_80
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_81 = local_t2p_l182_cadb927072_57
                        value_82 = value_81 + 1.0
                        local_t2p_l182_cadb927072_57 = value_82
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
        value_83 = -(1.0)
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6 = False
def fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6"
    if not _by_value:
        local_t2p_l296_e9b6d1fa5b_0 = local_t2p_l296_e9b6d1fa5b_0._value if not local_t2p_l296_e9b6d1fa5b_0._state else local_t2p_l296_e9b6d1fa5b_0.get()
        local_t2p_l297_2848b409cc_1 = local_t2p_l297_2848b409cc_1._value if not local_t2p_l297_2848b409cc_1._state else local_t2p_l297_2848b409cc_1.get()
    global _linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6 = True
    try:
        value_3 = local_t2p_l296_e9b6d1fa5b_0
        value_4 = value_3.tag
        value_5 = value_4 == 5
        if value_5:
            value_6 = local_t2p_l297_2848b409cc_1
            value_7 = value_6.tag
            value_8 = value_7 == 4
            if value_8:
                value_9 = local_t2p_l297_2848b409cc_1
                if value_9.tag != 4:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                value_11 = value_10 == "length"
                if value_11:
                    value_12 = local_t2p_l296_e9b6d1fa5b_0
                    if value_12.tag != 5:
                        raise PortableFault(1, None)
                    value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
                    value_14 = len(value_13.encode('utf-16-le')) // 2
                    value_15 = int(value_14) & ((1 << 64) - 1)
                    value_16 = float(value_15)
                    if 4.0 == 0.0:
                        value_17 = float('nan') if value_16 == 0.0 or math.isnan(value_16) else math.copysign(float('inf'), value_16 * math.copysign(1.0, 4.0))
                    else:
                        value_17 = value_16 / 4.0
                    value_18 = value_17
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                    return value_19
                else:
                    pass
                value_20 = local_t2p_l297_2848b409cc_1
                if value_20.tag != 4:
                    raise PortableFault(1, None)
                value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_21, True)
                local_t2p_l298_485020c907_22 = value_22
                value_24 = local_t2p_l298_485020c907_22
                value_25 = value_24 >= 0.0
                value_26 = value_25
                if value_25:
                    value_27 = local_t2p_l298_485020c907_22
                    value_28 = local_t2p_l296_e9b6d1fa5b_0
                    if value_28.tag != 5:
                        raise PortableFault(1, None)
                    value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                    value_30 = len(value_29.encode('utf-16-le')) // 2
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    value_32 = float(value_31)
                    if 4.0 == 0.0:
                        value_33 = float('nan') if value_32 == 0.0 or math.isnan(value_32) else math.copysign(float('inf'), value_32 * math.copysign(1.0, 4.0))
                    else:
                        value_33 = value_32 / 4.0
                    value_34 = value_27 < value_33
                    value_26 = value_34
                if value_26:
                    value_35 = local_t2p_l296_e9b6d1fa5b_0
                    if value_35.tag != 5:
                        raise PortableFault(1, None)
                    value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
                    value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_36, True)
                    value_38 = local_t2p_l298_485020c907_22
                    value_39 = local_t2p_l298_485020c907_22
                    value_40 = value_39 + 1.0
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_37, value_38, value_40, True)
                    return value_41
                else:
                    pass
            else:
                pass
            value_42 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
            value_42 = value_42._value if not value_42._state else value_42.get()
            value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_42, True)
            value_44 = local_t2p_l297_2848b409cc_1
            value_45 = local_t2p_l296_e9b6d1fa5b_0
            value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_43, value_44, value_45, True)
            return value_46
        else:
            pass
        value_47 = local_t2p_l296_e9b6d1fa5b_0
        value_48 = value_47.tag
        value_49 = value_48 == 4
        if value_49:
            value_50 = local_t2p_l297_2848b409cc_1
            value_51 = value_50.tag
            value_52 = value_51 == 4
            if value_52:
                value_53 = local_t2p_l296_e9b6d1fa5b_0
                if value_53.tag != 4:
                    raise PortableFault(1, None)
                value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
                value_55 = local_t2p_l297_2848b409cc_1
                if value_55.tag != 4:
                    raise PortableFault(1, None)
                value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
                value_57 = unit_de618a50001c.fn_t2p_rt_core_ts_stringMember_158280____df141acf9c(state, value_54, value_56, True)
                return value_57
            else:
                pass
            value_58 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
            value_58 = value_58._value if not value_58._state else value_58.get()
            value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_58, True)
            value_60 = local_t2p_l297_2848b409cc_1
            value_61 = local_t2p_l296_e9b6d1fa5b_0
            value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_59, value_60, value_61, True)
            return value_62
        else:
            pass
        value_63 = local_t2p_l296_e9b6d1fa5b_0
        value_64 = value_63.tag
        value_65 = value_64 == 6
        if value_65:
            value_66 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_66 = value_66._value if not value_66._state else value_66.get()
            value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_66, True)
            value_68 = local_t2p_l297_2848b409cc_1
            value_69 = local_t2p_l296_e9b6d1fa5b_0
            value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_67, value_68, value_69, True)
            return value_70
        else:
            pass
        value_71 = local_t2p_l296_e9b6d1fa5b_0
        value_72 = value_71.tag
        value_73 = value_72 == 8
        if value_73:
            value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state)
            value_75 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71
            value_75 = value_75._value if not value_75._state else value_75.get()
            value_76 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_75, True)
            value_77 = local_t2p_l297_2848b409cc_1
            value_78 = local_t2p_l296_e9b6d1fa5b_0
            value_79 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_76, value_77, value_78, True)
            return value_79
        else:
            pass
        value_80 = local_t2p_l296_e9b6d1fa5b_0
        value_81 = value_80.tag
        value_82 = value_81 == 3
        if value_82:
            value_83 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
            value_83 = value_83._value if not value_83._state else value_83.get()
            value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_83, True)
            value_85 = local_t2p_l297_2848b409cc_1
            value_86 = local_t2p_l296_e9b6d1fa5b_0
            value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_84, value_85, value_86, True)
            return value_87
        else:
            pass
        value_88 = local_t2p_l296_e9b6d1fa5b_0
        value_89 = value_88.tag
        value_90 = value_89 == 2
        if value_90:
            value_91 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
            value_91 = value_91._value if not value_91._state else value_91.get()
            value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_91, True)
            value_93 = local_t2p_l297_2848b409cc_1
            value_94 = local_t2p_l296_e9b6d1fa5b_0
            value_95 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_92, value_93, value_94, True)
            return value_95
        else:
            pass
        value_96 = local_t2p_l296_e9b6d1fa5b_0
        value_97 = value_96.tag
        value_98 = value_97 == 0
        value_99 = value_98
        if not value_98:
            value_100 = local_t2p_l296_e9b6d1fa5b_0
            value_101 = value_100.tag
            value_102 = value_101 == 1
            value_99 = value_102
        if value_99:
            value_103 = local_t2p_l296_e9b6d1fa5b_0
            value_104 = local_t2p_l297_2848b409cc_1
            value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, value_103, value_104, True, True)
            return value_105
        else:
            pass
        value_106 = local_t2p_l296_e9b6d1fa5b_0
        value_107 = local_t2p_l297_2848b409cc_1
        value_108 = local_t2p_l296_e9b6d1fa5b_0
        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_106, value_107, value_108, True)
        return value_109
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636(state, local_t2p_l299_75376850f1_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636"
    if not _by_value:
        local_t2p_l299_75376850f1_0 = local_t2p_l299_75376850f1_0._value if not local_t2p_l299_75376850f1_0._state else local_t2p_l299_75376850f1_0.get()
    try:
        value_2 = local_t2p_l299_75376850f1_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return ""
        else:
            pass
        value_5 = local_t2p_l299_75376850f1_0
        if value_5.tag != 7:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._copy_f170232bf178d6(value_8, False)
        local_t2p_l300_5837fcac6d_9 = value_9
        value_11 = local_t2p_l300_5837fcac6d_9
        value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
        value_13 = value_12 == 5
        if value_13:
            value_14 = local_t2p_l300_5837fcac6d_9
            if value_14.tag != 5:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            return value_15
        else:
            pass
        value_16 = local_t2p_l300_5837fcac6d_9
        value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
        value_18 = value_17 == 4
        if value_18:
            value_19 = local_t2p_l300_5837fcac6d_9
            if value_19.tag != 4:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            return value_20
        else:
            pass
        value_21 = local_t2p_l300_5837fcac6d_9
        value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
        value_23 = value_22 == 7
        if value_23:
            value_24 = local_t2p_l300_5837fcac6d_9
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            return value_25
        else:
            pass
        value_26 = local_t2p_l300_5837fcac6d_9
        value_27 = _storage._read_tag_f170232bf178d6(value_26, None)
        value_28 = value_27 == 9
        if value_28:
            value_29 = local_t2p_l300_5837fcac6d_9
            if value_29.tag != 9:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            return value_30
        else:
            pass
        value_31 = local_t2p_l300_5837fcac6d_9
        value_32 = _storage._read_tag_f170232bf178d6(value_31, None)
        value_33 = value_32 == 10
        if value_33:
            value_34 = local_t2p_l300_5837fcac6d_9
            if value_34.tag != 10:
                raise PortableFault(1, None)
            value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
            return value_35
        else:
            pass
        value_36 = local_t2p_l300_5837fcac6d_9
        value_37 = _storage._read_tag_f170232bf178d6(value_36, None)
        value_38 = value_37 == 11
        if value_38:
            value_39 = local_t2p_l300_5837fcac6d_9
            if value_39.tag != 11:
                raise PortableFault(1, None)
            value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
            return value_40
        else:
            pass
        value_41 = local_t2p_l300_5837fcac6d_9
        value_42 = _storage._read_tag_f170232bf178d6(value_41, None)
        value_43 = value_42 == 8
        if value_43:
            value_44 = local_t2p_l300_5837fcac6d_9
            if value_44.tag != 8:
                raise PortableFault(1, None)
            value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
            return value_45
        else:
            pass
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f"
    if not _by_value:
        local_t2p_l365_dc11485d25_0 = local_t2p_l365_dc11485d25_0._value if not local_t2p_l365_dc11485d25_0._state else local_t2p_l365_dc11485d25_0.get()
        local_t2p_l366_a68c10f84e_1 = local_t2p_l366_a68c10f84e_1._value if not local_t2p_l366_a68c10f84e_1._state else local_t2p_l366_a68c10f84e_1.get()
        local_t2p_l367_14d9630820_2 = local_t2p_l367_14d9630820_2._value if not local_t2p_l367_14d9630820_2._state else local_t2p_l367_14d9630820_2.get()
    try:
        value_4 = local_t2p_l367_14d9630820_2
        local_t2p_l368_362cc58a57_4 = value_4
        local_t2p_l369_94f30f14f9_5 = 0.0
        while True:
            value_7 = local_t2p_l369_94f30f14f9_5
            value_8 = value_7 < 4.0
            value_9 = value_8
            if not value_9:
                break
            try:
                value_10 = local_t2p_l368_362cc58a57_4
                if 256.0 == 0.0:
                    value_11 = float('nan')
                else:
                    try:
                        value_11 = math.fmod(value_10, 256.0)
                    except ValueError:
                        value_11 = float('nan')
                local_t2p_l370_2b87c65c33_11 = value_11
                value_13 = None
                try:
                    value_15 = local_t2p_l365_dc11485d25_0
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15._value if not value_15._state else value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l366_a68c10f84e_1
                value_19 = local_t2p_l369_94f30f14f9_5
                value_20 = value_18 + value_19
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = local_t2p_l370_2b87c65c33_11
                if value_13 is not None:
                    raise value_13
                if value_22 < 0 or value_22 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_14.cells[value_22].value = value_23
                value_24 = local_t2p_l368_362cc58a57_4
                value_25 = local_t2p_l370_2b87c65c33_11
                value_26 = value_24 - value_25
                if 256.0 == 0.0:
                    value_27 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, 256.0))
                else:
                    value_27 = value_26 / 256.0
                local_t2p_l368_362cc58a57_4 = value_27
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l369_94f30f14f9_5
                value_29 = value_28 + 1.0
                local_t2p_l369_94f30f14f9_5 = value_29
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea = False
def fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, local_t2p_l400_502dc902b0_0, local_t2p_l401_708029a851_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea"
    if not _by_value:
        local_t2p_l400_502dc902b0_0 = local_t2p_l400_502dc902b0_0._value if not local_t2p_l400_502dc902b0_0._state else local_t2p_l400_502dc902b0_0.get()
        local_t2p_l401_708029a851_1 = local_t2p_l401_708029a851_1._value if not local_t2p_l401_708029a851_1._state else local_t2p_l401_708029a851_1.get()
    global _linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea = True
    try:
        value_3 = local_t2p_l400_502dc902b0_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l400_502dc902b0_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
            value_12 = value_11 == 33
            value_6 = value_12
        if value_6:
            value_13 = local_t2p_l400_502dc902b0_0
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
            if value_16.tag != 33:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            local_t2p_l402_f15f260e94_17 = value_17
            value_19 = local_t2p_l402_f15f260e94_17
            value_20 = local_t2p_l402_f15f260e94_17
            value_21 = local_t2p_l401_708029a851_1
            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_viewNumber_52439____6771415307(state, value_20, value_21, True)
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, value_19, value_22, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l400_502dc902b0_0
        value_25 = local_t2p_l401_708029a851_1
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_numberKey_64285____d577227c50(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca = False
def fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, local_t2p_l466_b2a921a891_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca = True
    try:
        value_2 = local_t2p_l466_b2a921a891_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l466_b2a921a891_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
            value_11 = value_10 != 3
            value_5 = value_11
        if value_5:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: array freeze needs array storage", True)
            return None
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l466_b2a921a891_0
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
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_14 = value_20
        except PortableFault as value_21:
            value_13 = value_21
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(2).value = True
        value_22 = None
        try:
            value_24 = local_t2p_l466_b2a921a891_0
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
            if value_27.tag != 3:
                raise PortableFault(1, None)
            value_28 = (value_27._payload[2] if type(value_27._payload) is tuple else value_27._payload[2].get())
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_23 = value_29
        except PortableFault as value_30:
            value_22 = value_30
            value_23 = None
        if value_22 is not None:
            raise value_22
        value_23._cell(3).value = True
        value_31 = None
        try:
            value_33 = local_t2p_l466_b2a921a891_0
            if value_33.tag != 7:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
            if value_36.tag != 3:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[2] if type(value_36._payload) is tuple else value_36._payload[2].get())
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_32 = value_38
        except PortableFault as value_39:
            value_31 = value_39
            value_32 = None
        if value_31 is not None:
            raise value_31
        value_32._cell(4).value = False
        value_40 = None
        try:
            value_42 = local_t2p_l466_b2a921a891_0
            if value_42.tag != 7:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_41 = value_44
        except PortableFault as value_45:
            value_40 = value_45
            value_41 = None
        if value_40 is not None:
            raise value_40
        value_41._cell(9).value = False
        local_t2p_l467_77efe3b9a4_45 = 0.0
        while True:
            value_47 = local_t2p_l467_77efe3b9a4_45
            value_48 = local_t2p_l466_b2a921a891_0
            if value_48.tag != 7:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = len(value_52.cells)
            value_54 = int(value_53) & ((1 << 64) - 1)
            value_55 = float(value_54)
            value_56 = value_47 < value_55
            value_57 = value_56
            if not value_57:
                break
            try:
                value_58 = None
                try:
                    value_60 = local_t2p_l466_b2a921a891_0
                    if value_60.tag != 7:
                        raise PortableFault(1, None)
                    value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[3].get() if value_62._addressed & (1 << 3) else value_62._fields[3])
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63._value if not value_63._state else value_63.get()
                    value_65 = local_t2p_l467_77efe3b9a4_45
                    value_66 = value_65
                    if math.isnan(value_66):
                        value_66 = 0
                    elif math.isinf(value_66):
                        value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                    else:
                        value_66 = int(value_66)
                    value_67 = int(value_66) & ((1 << 64) - 1)
                    if value_67 < 0 or value_67 >= len(value_64.cells):
                        raise PortableFault(1, None)
                    value_68 = value_64.cells[value_67]
                    value_68 = value_68._value if not value_68._state else value_68.get()
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_59 = value_69
                except PortableFault as value_70:
                    value_58 = value_70
                    value_59 = None
                if value_58 is not None:
                    raise value_58
                value_59._cell(7).value = False
                value_71 = local_t2p_l466_b2a921a891_0
                if value_71.tag != 7:
                    raise PortableFault(1, None)
                value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74._value if not value_74._state else value_74.get()
                value_76 = local_t2p_l467_77efe3b9a4_45
                value_77 = value_76
                if math.isnan(value_77):
                    value_77 = 0
                elif math.isinf(value_77):
                    value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                else:
                    value_77 = int(value_77)
                value_78 = int(value_77) & ((1 << 64) - 1)
                if value_78 < 0 or value_78 >= len(value_75.cells):
                    raise PortableFault(1, None)
                value_79 = value_75.cells[value_78]
                value_79 = value_79._value if not value_79._state else value_79.get()
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = (value_80._fields[4].get() if value_80._addressed & (1 << 4) else value_80._fields[4])
                value_82 = not (value_81)
                if value_82:
                    value_83 = None
                    try:
                        value_85 = local_t2p_l466_b2a921a891_0
                        if value_85.tag != 7:
                            raise PortableFault(1, None)
                        value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86._value if not value_86._state else value_86.get()
                        value_88 = (value_87._fields[3].get() if value_87._addressed & (1 << 3) else value_87._fields[3])
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = local_t2p_l467_77efe3b9a4_45
                        value_91 = value_90
                        if math.isnan(value_91):
                            value_91 = 0
                        elif math.isinf(value_91):
                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                        else:
                            value_91 = int(value_91)
                        value_92 = int(value_91) & ((1 << 64) - 1)
                        if value_92 < 0 or value_92 >= len(value_89.cells):
                            raise PortableFault(1, None)
                        value_93 = value_89.cells[value_92]
                        value_93 = value_93._value if not value_93._state else value_93.get()
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93._value if not value_93._state else value_93.get()
                        value_84 = value_94
                    except PortableFault as value_95:
                        value_83 = value_95
                        value_84 = None
                    if value_83 is not None:
                        raise value_83
                    value_84._cell(6).value = False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_96 = local_t2p_l467_77efe3b9a4_45
                value_97 = value_96 + 1.0
                local_t2p_l467_77efe3b9a4_45 = value_97
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, local_t2p_l494_ab787e6efb_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43"
    if not _by_value:
        local_t2p_l494_ab787e6efb_0 = local_t2p_l494_ab787e6efb_0._value if not local_t2p_l494_ab787e6efb_0._state else local_t2p_l494_ab787e6efb_0.get()
    try:
        value_2 = local_t2p_l494_ab787e6efb_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l494_ab787e6efb_0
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
            value_11 = local_t2p_l494_ab787e6efb_0
            value_12 = fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_11, "IsArray", True)
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            value_15 = fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_14, True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l494_ab787e6efb_0
        if value_16.tag != 7:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
        value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
        value_21 = value_20 == 3
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf = False
def fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, local_t2p_l516_ae30b01bc5_0, local_t2p_l517_0d317d136f_1, local_t2p_l518_0660c091ee_2, local_t2p_l519_8cffd8b1b1_3, local_t2p_l520_24a0ed1c81_4, local_t2p_l521_fb7dbd9e24_5, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf"
    if not _by_value:
        local_t2p_l516_ae30b01bc5_0 = local_t2p_l516_ae30b01bc5_0._value if not local_t2p_l516_ae30b01bc5_0._state else local_t2p_l516_ae30b01bc5_0.get()
        local_t2p_l517_0d317d136f_1 = local_t2p_l517_0d317d136f_1._value if not local_t2p_l517_0d317d136f_1._state else local_t2p_l517_0d317d136f_1.get()
        local_t2p_l518_0660c091ee_2 = local_t2p_l518_0660c091ee_2._value if not local_t2p_l518_0660c091ee_2._state else local_t2p_l518_0660c091ee_2.get()
        local_t2p_l519_8cffd8b1b1_3 = local_t2p_l519_8cffd8b1b1_3._value if not local_t2p_l519_8cffd8b1b1_3._state else local_t2p_l519_8cffd8b1b1_3.get()
        local_t2p_l520_24a0ed1c81_4 = local_t2p_l520_24a0ed1c81_4._value if not local_t2p_l520_24a0ed1c81_4._state else local_t2p_l520_24a0ed1c81_4.get()
        local_t2p_l521_fb7dbd9e24_5 = local_t2p_l521_fb7dbd9e24_5._value if not local_t2p_l521_fb7dbd9e24_5._state else local_t2p_l521_fb7dbd9e24_5.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf = True
    try:
        value_7 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_8,))
        value_10 = local_t2p_l516_ae30b01bc5_0
        value_11 = value_10
        value_12 = local_t2p_l521_fb7dbd9e24_5
        value_13 = value_12
        value_14 = local_t2p_l519_8cffd8b1b1_3
        value_15 = value_14
        value_16 = local_t2p_l518_0660c091ee_2
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (value_11, value_13, value_15, value_17,))
        value_19 = fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_20,))
        local_t2p_l522_60f1e343f3_21 = value_21
        value_23 = local_t2p_l522_60f1e343f3_21
        if value_23.tag != 7:
            raise PortableFault(1, None)
        value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
        value_25 = local_t2p_l516_ae30b01bc5_0
        value_26 = local_t2p_l517_0d317d136f_1
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_24, value_25, value_26, True)
        value_28 = local_t2p_l519_8cffd8b1b1_3
        if value_28:
            value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l523_dc52ff6926_29 = value_29
            value_31 = local_t2p_l523_dc52ff6926_29
            value_32 = value_31.tag
            value_33 = value_32 == 7
            if value_33:
                value_34 = local_t2p_l523_dc52ff6926_29
                if value_34.tag != 7:
                    raise PortableFault(1, None)
                value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
                value_36 = local_t2p_l522_60f1e343f3_21
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_35, "constructor", value_36, False, True, True, True)
            else:
                pass
            value_38 = local_t2p_l522_60f1e343f3_21
            if value_38.tag != 7:
                raise PortableFault(1, None)
            value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
            value_40 = local_t2p_l523_dc52ff6926_29
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, "prototype", value_40, False, True, False, True)
            value_42 = local_t2p_l520_24a0ed1c81_4
            value_43 = not (value_42)
            if value_43:
                value_44 = local_t2p_l522_60f1e343f3_21
                value_45 = _Cell("caller")
                value_46 = _Cell("arguments")
                value_47 = _Vector([value_45, value_46], 2)
                local_t2p_l524_fe15ee999e_47 = _Cell(value_47)
                value_49 = local_t2p_l524_fe15ee999e_47
                value_50 = value_49
                value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3(state, value_44, "sloppy source function", value_50, True)
                value_52 = local_t2p_l522_60f1e343f3_21
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
                value_54 = _Cell(value_53)
                value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
                value_56 = _Cell(value_55)
                value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "hasInstance", True)
                value_58 = _Cell(value_57)
                value_59 = _Vector([value_54, value_56, value_58], 3)
                local_t2p_l525_a3d70e171d_59 = _Cell(value_59)
                value_61 = local_t2p_l525_a3d70e171d_59
                value_62 = value_61
                value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_52, value_62, True)
            else:
                pass
        else:
            pass
        value_64 = local_t2p_l522_60f1e343f3_21
        return value_64
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b = False
def fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b(state, local_t2p_l586_d888c7611e_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b"
    if not _by_value:
        local_t2p_l586_d888c7611e_0 = local_t2p_l586_d888c7611e_0._value if not local_t2p_l586_d888c7611e_0._state else local_t2p_l586_d888c7611e_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallScopeCompiler_76_5a92e6494b = True
    try:
        value_2 = local_t2p_l586_d888c7611e_0
        state.global_t2p_rt_core_ts_scopeCompiler_76515____ff5d822d32.value = value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4 = False
def fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, local_t2p_l646_9f9576e58c_0, local_t2p_l647_f7fab69391_1, local_t2p_l648_ad779565a6_2, local_t2p_l649_05842a0753_3, local_t2p_l650_18d74559bc_4, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4"
    if not _by_value:
        local_t2p_l646_9f9576e58c_0 = local_t2p_l646_9f9576e58c_0._value if not local_t2p_l646_9f9576e58c_0._state else local_t2p_l646_9f9576e58c_0.get()
        local_t2p_l647_f7fab69391_1 = local_t2p_l647_f7fab69391_1._value if not local_t2p_l647_f7fab69391_1._state else local_t2p_l647_f7fab69391_1.get()
        local_t2p_l648_ad779565a6_2 = local_t2p_l648_ad779565a6_2._value if not local_t2p_l648_ad779565a6_2._state else local_t2p_l648_ad779565a6_2.get()
        local_t2p_l649_05842a0753_3 = local_t2p_l649_05842a0753_3._value if not local_t2p_l649_05842a0753_3._state else local_t2p_l649_05842a0753_3.get()
        local_t2p_l650_18d74559bc_4 = local_t2p_l650_18d74559bc_4._value if not local_t2p_l650_18d74559bc_4._state else local_t2p_l650_18d74559bc_4.get()
    global _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4 = True
    try:
        value_6 = local_t2p_l650_18d74559bc_4
        value_7 = value_6 == ""
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source host function needs its original text", True)
            return value_8
        else:
            pass
        value_9 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        value_11 = local_t2p_l646_9f9576e58c_0
        value_12 = value_11
        value_13 = local_t2p_l648_ad779565a6_2
        value_14 = value_13
        value_15 = local_t2p_l649_05842a0753_3
        value_16 = value_15
        value_17 = local_t2p_l650_18d74559bc_4
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_12, value_14, value_16, value_18,))
        value_20 = fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_10, value_19, True)
        local_t2p_l651_34cfb1359f_20 = value_20
        value_22 = local_t2p_l651_34cfb1359f_20
        value_23 = local_t2p_l646_9f9576e58c_0
        value_24 = local_t2p_l647_f7fab69391_1
        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_22, value_23, value_24, True)
        value_26 = local_t2p_l651_34cfb1359f_20
        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5 = False
def fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, local_t2p_l656_cd98ff9fb5_0, local_t2p_l657_7d4f4a1a81_1, local_t2p_l658_63d3135f75_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5"
    if not _by_value:
        local_t2p_l656_cd98ff9fb5_0 = local_t2p_l656_cd98ff9fb5_0._value if not local_t2p_l656_cd98ff9fb5_0._state else local_t2p_l656_cd98ff9fb5_0.get()
        local_t2p_l657_7d4f4a1a81_1 = local_t2p_l657_7d4f4a1a81_1._value if not local_t2p_l657_7d4f4a1a81_1._state else local_t2p_l657_7d4f4a1a81_1.get()
        local_t2p_l658_63d3135f75_2 = local_t2p_l658_63d3135f75_2._value if not local_t2p_l658_63d3135f75_2._state else local_t2p_l658_63d3135f75_2.get()
    global _linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5 = True
    try:
        value_4 = local_t2p_l656_cd98ff9fb5_0
        value_5 = local_t2p_l657_7d4f4a1a81_1
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, value_5, True)
        value_7 = local_t2p_l658_63d3135f75_2
        value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceClassNew_85784____a248521bcf(state, value_4, value_6, value_7, True)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414 = False
def fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414(state, local_t2p_l663_97fcd78a94_0, local_t2p_l664_0e5f0726fa_1, local_t2p_l665_f03452befc_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414"
    if not _by_value:
        local_t2p_l663_97fcd78a94_0 = local_t2p_l663_97fcd78a94_0._value if not local_t2p_l663_97fcd78a94_0._state else local_t2p_l663_97fcd78a94_0.get()
        local_t2p_l664_0e5f0726fa_1 = local_t2p_l664_0e5f0726fa_1._value if not local_t2p_l664_0e5f0726fa_1._state else local_t2p_l664_0e5f0726fa_1.get()
        local_t2p_l665_f03452befc_2 = local_t2p_l665_f03452befc_2._value if not local_t2p_l665_f03452befc_2._state else local_t2p_l665_f03452befc_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86289___35d2f5c414 = True
    try:
        value_4 = local_t2p_l663_97fcd78a94_0
        value_5 = local_t2p_l664_0e5f0726fa_1
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, value_5, True)
        value_7 = local_t2p_l665_f03452befc_2
        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, value_4, value_6, value_7, True)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21 = False
def fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21(state, local_t2p_l732_e28acc78b3_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21"
    if not _by_value:
        local_t2p_l732_e28acc78b3_0 = local_t2p_l732_e28acc78b3_0._value if not local_t2p_l732_e28acc78b3_0._state else local_t2p_l732_e28acc78b3_0.get()
    global _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21 = True
    try:
        value_2 = local_t2p_l732_e28acc78b3_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l732_e28acc78b3_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l733_6213e045f8_9 = value_9
            value_11 = local_t2p_l733_6213e045f8_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 10
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l733_6213e045f8_9
                if value_15.tag != 10:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[3] if type(value_15._payload) is tuple else value_15._payload[3].get())
                value_17 = value_16 == ""
                value_14 = value_17
            if value_14:
                value_18 = local_t2p_l732_e28acc78b3_0
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_19, "prototype", True)
                local_t2p_l734_5594816b35_20 = value_20
                value_22 = local_t2p_l734_5594816b35_20
                value_23 = value_22 >= 0.0
                if value_23:
                    value_24 = local_t2p_l732_e28acc78b3_0
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l734_5594816b35_20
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
                    local_t2p_l735_f2e3b34d93_32 = value_32
                    value_34 = local_t2p_l735_f2e3b34d93_32
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                    value_37 = not (value_36)
                    value_38 = value_37
                    if value_37:
                        value_39 = local_t2p_l735_f2e3b34d93_32
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39._value if not value_39._state else value_39.get()
                        value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                        value_42 = not (value_41)
                        value_38 = value_42
                    value_43 = value_38
                    if value_38:
                        value_44 = local_t2p_l735_f2e3b34d93_32
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        value_47 = value_46.tag
                        value_48 = value_47 == 7
                        value_43 = value_48
                    if value_43:
                        value_49 = local_t2p_l735_f2e3b34d93_32
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                        return value_51
                    else:
                        pass
                else:
                    pass
            else:
                pass
        else:
            pass
        value_52 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_53,))
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78 = False
def fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78(state, local_t2p_l739_4aee615c49_0, local_t2p_l740_230f100a43_1, local_t2p_l741_e8080ec6eb_2, local_t2p_l742_10aee942ea_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78"
    if not _by_value:
        local_t2p_l739_4aee615c49_0 = local_t2p_l739_4aee615c49_0._value if not local_t2p_l739_4aee615c49_0._state else local_t2p_l739_4aee615c49_0.get()
        local_t2p_l740_230f100a43_1 = local_t2p_l740_230f100a43_1._value if not local_t2p_l740_230f100a43_1._state else local_t2p_l740_230f100a43_1.get()
        local_t2p_l741_e8080ec6eb_2 = local_t2p_l741_e8080ec6eb_2._value if not local_t2p_l741_e8080ec6eb_2._state else local_t2p_l741_e8080ec6eb_2.get()
        local_t2p_l742_10aee942ea_3 = local_t2p_l742_10aee942ea_3._value if not local_t2p_l742_10aee942ea_3._state else local_t2p_l742_10aee942ea_3.get()
    global _linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78 = True
    try:
        value_5 = local_t2p_l739_4aee615c49_0
        value_6 = local_t2p_l742_10aee942ea_3
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_5, value_6, True)
        local_t2p_l743_aba8945b7f_7 = value_7
        value_9 = local_t2p_l741_e8080ec6eb_2
        value_10 = local_t2p_l743_aba8945b7f_7
        value_11 = local_t2p_l740_230f100a43_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_12 = value_9.invoke(value_10, value_11)
        local_t2p_l744_2ee26dfba0_12 = value_12
        value_14 = local_t2p_l744_2ee26dfba0_12
        value_15 = value_14.tag
        value_16 = value_15 == 7
        if value_16:
            value_18 = local_t2p_l744_2ee26dfba0_12
            value_17 = value_18
        else:
            value_19 = local_t2p_l743_aba8945b7f_7
            value_17 = value_19
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd = False
def fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd(state, local_t2p_l859_766004e18a_0, local_t2p_l860_be2c5d7a16_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd"
    if not _by_value:
        local_t2p_l859_766004e18a_0 = local_t2p_l859_766004e18a_0._value if not local_t2p_l859_766004e18a_0._state else local_t2p_l859_766004e18a_0.get()
        local_t2p_l860_be2c5d7a16_1 = local_t2p_l860_be2c5d7a16_1._value if not local_t2p_l860_be2c5d7a16_1._state else local_t2p_l860_be2c5d7a16_1.get()
    global _linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd = True
    try:
        value_3 = local_t2p_l859_766004e18a_0
        value_4 = local_t2p_l860_be2c5d7a16_1
        value_5 = _Cell(value_4)
        value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, value_3, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694 = False
def fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694(state, local_t2p_l976_f1addb610b_0, local_t2p_l977_5ddcbbd744_1, local_t2p_l978_83591d0c96_2, local_t2p_l979_34bd622c05_3, local_t2p_l980_a8ab78fe8b_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694"
    if not _by_value:
        local_t2p_l976_f1addb610b_0 = local_t2p_l976_f1addb610b_0._value if not local_t2p_l976_f1addb610b_0._state else local_t2p_l976_f1addb610b_0.get()
        local_t2p_l977_5ddcbbd744_1 = local_t2p_l977_5ddcbbd744_1._value if not local_t2p_l977_5ddcbbd744_1._state else local_t2p_l977_5ddcbbd744_1.get()
        local_t2p_l978_83591d0c96_2 = local_t2p_l978_83591d0c96_2._value if not local_t2p_l978_83591d0c96_2._state else local_t2p_l978_83591d0c96_2.get()
        local_t2p_l979_34bd622c05_3 = local_t2p_l979_34bd622c05_3._value if not local_t2p_l979_34bd622c05_3._state else local_t2p_l979_34bd622c05_3.get()
        local_t2p_l980_a8ab78fe8b_4 = local_t2p_l980_a8ab78fe8b_4._value if not local_t2p_l980_a8ab78fe8b_4._state else local_t2p_l980_a8ab78fe8b_4.get()
    global _linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694 = True
    try:
        value_6 = local_t2p_l976_f1addb610b_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l978_83591d0c96_2
            value_11 = value_10.tag
            value_12 = value_11 != 7
            value_9 = value_12
        if value_9:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: computed method needs an object and callable", True)
            return None
        else:
            pass
        value_14 = local_t2p_l978_83591d0c96_2
        if value_14.tag != 7:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        value_16 = local_t2p_l977_5ddcbbd744_1
        value_17 = local_t2p_l979_34bd622c05_3
        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsNameComputedCallable_12_cb41fdaa16(state, value_15, value_16, value_17, True)
        value_19 = local_t2p_l979_34bd622c05_3
        value_20 = value_19 == "get"
        if value_20:
            value_21 = local_t2p_l976_f1addb610b_0
            if value_21.tag != 7:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = local_t2p_l977_5ddcbbd744_1
            value_24 = local_t2p_l978_83591d0c96_2
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_26 = local_t2p_l980_a8ab78fe8b_4
            value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_22, value_23, value_24, value_25, value_26, True)
        else:
            value_28 = local_t2p_l979_34bd622c05_3
            value_29 = value_28 == "set"
            if value_29:
                value_30 = local_t2p_l976_f1addb610b_0
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                value_32 = local_t2p_l977_5ddcbbd744_1
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_34 = local_t2p_l978_83591d0c96_2
                value_35 = local_t2p_l980_a8ab78fe8b_4
                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_31, value_32, value_33, value_34, value_35, True)
            else:
                value_37 = local_t2p_l976_f1addb610b_0
                if value_37.tag != 7:
                    raise PortableFault(1, None)
                value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
                value_39 = local_t2p_l977_5ddcbbd744_1
                value_40 = local_t2p_l978_83591d0c96_2
                value_41 = local_t2p_l980_a8ab78fe8b_4
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_38, value_39, value_40, value_41, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89 = False
def fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89(state, local_t2p_l995_e0740b51c7_0, local_t2p_l996_fe74c5e2ac_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89"
    if not _by_value:
        local_t2p_l996_fe74c5e2ac_1 = local_t2p_l996_fe74c5e2ac_1._value if not local_t2p_l996_fe74c5e2ac_1._state else local_t2p_l996_fe74c5e2ac_1.get()
    global _linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89, unit_51fda80c043a, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89 = True
    try:
        value_3 = local_t2p_l996_fe74c5e2ac_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l997_2b492acdb8_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l998_cf72a4614e_7 = _Cell(value_7)
        value_9 = local_t2p_l998_cf72a4614e_7
        value_10 = value_9
        local_t2p_l999_3cd42adecc_10 = value_10
        value_12 = local_t2p_l997_2b492acdb8_5
        value_13 = value_12.tag
        value_14 = value_13 == 7
        if value_14:
            value_15 = local_t2p_l997_2b492acdb8_5
            value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_15, True)
            local_t2p_l1000_690feb8b54_16 = value_16
            local_t2p_l1001_6a48753693_17 = 0.0
            while True:
                value_19 = local_t2p_l1001_6a48753693_17
                value_20 = local_t2p_l1000_690feb8b54_16
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_19 < value_24
                value_26 = value_25
                if not value_26:
                    break
                try:
                    value_27 = local_t2p_l1000_690feb8b54_16
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l1001_6a48753693_17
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
                    value_33 = value_32.tag
                    value_34 = value_33 == 6
                    if value_34:
                        value_35 = local_t2p_l999_3cd42adecc_10
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = local_t2p_l1000_690feb8b54_16
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = local_t2p_l1001_6a48753693_17
                        value_40 = value_39
                        if math.isnan(value_40):
                            value_40 = 0
                        elif math.isinf(value_40):
                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                        else:
                            value_40 = int(value_40)
                        value_41 = int(value_40) & ((1 << 64) - 1)
                        if value_41 < 0 or value_41 >= len(value_38.cells):
                            raise PortableFault(1, None)
                        value_42 = value_38.cells[value_41]
                        value_42 = value_42._value if not value_42._state else value_42.get()
                        value_43 = value_36.capacity
                        try:
                            value_36.cells.append(_Cell(value_42))
                            value_44 = len(value_36.cells)
                            value_36.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                            if value_36.capacity != value_43:
                                value_36.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_45 = local_t2p_l1001_6a48753693_17
                    value_46 = value_45 + 1.0
                    local_t2p_l1001_6a48753693_17 = value_46
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_47 = local_t2p_l999_3cd42adecc_10
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_47, True)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8 = False
def fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, local_t2p_l1042_a61ab5391d_0, local_t2p_l1043_5ebca06a31_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8"
    if not _by_value:
        local_t2p_l1042_a61ab5391d_0 = local_t2p_l1042_a61ab5391d_0._value if not local_t2p_l1042_a61ab5391d_0._state else local_t2p_l1042_a61ab5391d_0.get()
        local_t2p_l1043_5ebca06a31_1 = local_t2p_l1043_5ebca06a31_1._value if not local_t2p_l1043_5ebca06a31_1._state else local_t2p_l1043_5ebca06a31_1.get()
    global _linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8 = True
    try:
        value_3 = local_t2p_l1042_a61ab5391d_0
        value_4 = value_3.tag
        value_5 = value_4 == 3
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l1043_5ebca06a31_1
            value_8 = value_7.tag
            value_9 = value_8 == 3
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l1042_a61ab5391d_0
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = local_t2p_l1042_a61ab5391d_0
            if value_12.tag != 3:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = value_11 != value_13
            if value_14:
                value_15 = local_t2p_l1043_5ebca06a31_1
                if value_15.tag != 3:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                value_17 = local_t2p_l1043_5ebca06a31_1
                if value_17.tag != 3:
                    raise PortableFault(1, None)
                value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
                value_19 = value_16 != value_18
                return value_19
            else:
                pass
            value_20 = local_t2p_l1042_a61ab5391d_0
            if value_20.tag != 3:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = value_21 == 0.0
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l1043_5ebca06a31_1
                if value_24.tag != 3:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                value_26 = value_25 == 0.0
                value_23 = value_26
            if value_23:
                value_27 = local_t2p_l1042_a61ab5391d_0
                if value_27.tag != 3:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                if value_28 == 0.0:
                    value_29 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_28))
                else:
                    value_29 = 1.0 / value_28
                value_30 = local_t2p_l1043_5ebca06a31_1
                if value_30.tag != 3:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                if value_31 == 0.0:
                    value_32 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_31))
                else:
                    value_32 = 1.0 / value_31
                value_33 = value_29 == value_32
                return value_33
            else:
                pass
        else:
            pass
        value_34 = local_t2p_l1042_a61ab5391d_0
        value_35 = local_t2p_l1043_5ebca06a31_1
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_34, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72 = False
def fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, local_t2p_l1139_adc0719576_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72"
    if not _by_value:
        local_t2p_l1139_adc0719576_0 = local_t2p_l1139_adc0719576_0._value if not local_t2p_l1139_adc0719576_0._state else local_t2p_l1139_adc0719576_0.get()
    global _linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72, unit_524762336638
    if not _linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        _linked_fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72 = True
    try:
        value_2 = local_t2p_l1139_adc0719576_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1140_d1dba124eb_5 = _Cell(value_5)
        value_7 = local_t2p_l1140_d1dba124eb_5
        value_8 = value_7
        local_t2p_l1141_7fa8b14fcb_8 = value_8
        value_10 = local_t2p_l1141_7fa8b14fcb_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 > 0.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l1141_7fa8b14fcb_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = 0.0
            if math.isnan(value_19):
                value_19 = 0
            elif math.isinf(value_19):
                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
            else:
                value_19 = int(value_19)
            value_20 = int(value_19) & ((1 << 64) - 1)
            if value_20 < 0 or value_20 >= len(value_18.cells):
                raise PortableFault(1, None)
            value_21 = value_18.cells[value_20]
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = value_21 == 45.0
            value_16 = value_22
        local_t2p_l1142_1894439895_22 = value_16
        value_24 = local_t2p_l1142_1894439895_22
        if value_24:
            value_25 = 1.0
        else:
            value_25 = 0.0
        local_t2p_l1143_8eebfb4069_25 = value_25
        value_27 = _Vector([], 0)
        local_t2p_l1144_c87b11c899_27 = _Cell(value_27)
        value_29 = local_t2p_l1144_c87b11c899_27
        value_30 = value_29
        local_t2p_l1145_410750a4d8_30 = _Cell(value_30)
        value_32 = local_t2p_l1143_8eebfb4069_25
        local_t2p_l1146_cfff42b6f7_32 = value_32
        value_34 = local_t2p_l1141_7fa8b14fcb_8
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = len(value_35.cells)
        value_37 = int(value_36) & ((1 << 64) - 1)
        value_38 = float(value_37)
        value_39 = local_t2p_l1143_8eebfb4069_25
        value_40 = value_38 - value_39
        if 4.0 == 0.0:
            value_41 = float('nan')
        else:
            try:
                value_41 = math.fmod(value_40, 4.0)
            except ValueError:
                value_41 = float('nan')
        local_t2p_l1147_0f0441cc3f_41 = value_41
        local_t2p_l1148_47a2de92d5_42 = 0.0
        while True:
            value_44 = local_t2p_l1147_0f0441cc3f_41
            value_45 = value_44 > 0.0
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l1148_47a2de92d5_42
                value_48 = value_47 * 10.0
                value_49 = local_t2p_l1141_7fa8b14fcb_8
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l1146_cfff42b6f7_32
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
                value_55 = value_48 + value_54
                value_56 = value_55 - 48.0
                local_t2p_l1148_47a2de92d5_42 = value_56
                value_57 = local_t2p_l1146_cfff42b6f7_32
                value_58 = value_57 + 1.0
                local_t2p_l1146_cfff42b6f7_32 = value_58
                value_59 = local_t2p_l1147_0f0441cc3f_41
                value_60 = value_59 - 1.0
                local_t2p_l1147_0f0441cc3f_41 = value_60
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
        value_61 = local_t2p_l1146_cfff42b6f7_32
        value_62 = local_t2p_l1143_8eebfb4069_25
        value_63 = value_61 > value_62
        if value_63:
            value_64 = local_t2p_l1145_410750a4d8_30._value if not local_t2p_l1145_410750a4d8_30._state else local_t2p_l1145_410750a4d8_30.get()
            value_65 = local_t2p_l1148_47a2de92d5_42
            value_66 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_64, 1.0, value_65, True)
            local_t2p_l1145_410750a4d8_30._value = value_66
            local_t2p_l1145_410750a4d8_30._state = 0
        else:
            pass
        while True:
            value_67 = local_t2p_l1146_cfff42b6f7_32
            value_68 = local_t2p_l1141_7fa8b14fcb_8
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = len(value_69.cells)
            value_71 = int(value_70) & ((1 << 64) - 1)
            value_72 = float(value_71)
            value_73 = value_67 < value_72
            value_74 = value_73
            if not value_74:
                break
            try:
                value_75 = local_t2p_l1141_7fa8b14fcb_8
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l1146_cfff42b6f7_32
                value_78 = value_77
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_76.cells):
                    raise PortableFault(1, None)
                value_80 = value_76.cells[value_79]
                value_80 = value_80._value if not value_80._state else value_80.get()
                value_81 = value_80 - 48.0
                value_82 = value_81 * 1000.0
                value_83 = local_t2p_l1141_7fa8b14fcb_8
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = local_t2p_l1146_cfff42b6f7_32
                value_86 = value_85 + 1.0
                value_87 = value_86
                if math.isnan(value_87):
                    value_87 = 0
                elif math.isinf(value_87):
                    value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                else:
                    value_87 = int(value_87)
                value_88 = int(value_87) & ((1 << 64) - 1)
                if value_88 < 0 or value_88 >= len(value_84.cells):
                    raise PortableFault(1, None)
                value_89 = value_84.cells[value_88]
                value_89 = value_89._value if not value_89._state else value_89.get()
                value_90 = value_89 - 48.0
                value_91 = value_90 * 100.0
                value_92 = value_82 + value_91
                value_93 = local_t2p_l1141_7fa8b14fcb_8
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = local_t2p_l1146_cfff42b6f7_32
                value_96 = value_95 + 2.0
                value_97 = value_96
                if math.isnan(value_97):
                    value_97 = 0
                elif math.isinf(value_97):
                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                else:
                    value_97 = int(value_97)
                value_98 = int(value_97) & ((1 << 64) - 1)
                if value_98 < 0 or value_98 >= len(value_94.cells):
                    raise PortableFault(1, None)
                value_99 = value_94.cells[value_98]
                value_99 = value_99._value if not value_99._state else value_99.get()
                value_100 = value_99 - 48.0
                value_101 = value_100 * 10.0
                value_102 = value_92 + value_101
                value_103 = local_t2p_l1141_7fa8b14fcb_8
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = local_t2p_l1146_cfff42b6f7_32
                value_106 = value_105 + 3.0
                value_107 = value_106
                if math.isnan(value_107):
                    value_107 = 0
                elif math.isinf(value_107):
                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                else:
                    value_107 = int(value_107)
                value_108 = int(value_107) & ((1 << 64) - 1)
                if value_108 < 0 or value_108 >= len(value_104.cells):
                    raise PortableFault(1, None)
                value_109 = value_104.cells[value_108]
                value_109 = value_109._value if not value_109._state else value_109.get()
                value_110 = value_102 + value_109
                value_111 = value_110 - 48.0
                local_t2p_l1148_47a2de92d5_42 = value_111
                value_112 = local_t2p_l1145_410750a4d8_30._value if not local_t2p_l1145_410750a4d8_30._state else local_t2p_l1145_410750a4d8_30.get()
                value_113 = local_t2p_l1148_47a2de92d5_42
                value_114 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_112, 10000.0, value_113, True)
                local_t2p_l1145_410750a4d8_30._value = value_114
                local_t2p_l1145_410750a4d8_30._state = 0
                value_115 = local_t2p_l1146_cfff42b6f7_32
                value_116 = value_115 + 4.0
                local_t2p_l1146_cfff42b6f7_32 = value_116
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
        value_117 = local_t2p_l1142_1894439895_22
        value_118 = local_t2p_l1145_410750a4d8_30._value if not local_t2p_l1145_410750a4d8_30._state else local_t2p_l1145_410750a4d8_30.get()
        value_119 = unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(value_117, value_118)
        local_t2p_l1149_9821e3a5c3_119 = _Cell(value_119)
        value_121 = local_t2p_l1149_9821e3a5c3_119
        value_122 = value_121
        return value_122
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1 = False
def fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1(state, local_t2p_l1261_b8de300dd3_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1"
    if not _by_value:
        local_t2p_l1261_b8de300dd3_0 = local_t2p_l1261_b8de300dd3_0._value if not local_t2p_l1261_b8de300dd3_0._state else local_t2p_l1261_b8de300dd3_0.get()
    global _linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1 = True
    try:
        value_2 = local_t2p_l1261_b8de300dd3_0
        value_3 = state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = value_2 == value_3
        if value_4:
            value_5 = state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820
            value_5 = value_5._value if not value_5._state else value_5.get()
            return value_5
        else:
            pass
        value_6 = local_t2p_l1261_b8de300dd3_0
        value_7 = value_6.encode('utf-16-le')
        def value_8(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_9 = value_8(value_7)
        local_t2p_l1262_54f2257155_9 = _Cell(value_9)
        value_11 = local_t2p_l1262_54f2257155_9
        value_12 = value_11
        local_t2p_l1263_ded13b6c2a_12 = value_12
        value_14 = local_t2p_l1263_ded13b6c2a_12
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 >= 32.0
        value_20 = value_19
        if value_19:
            value_21 = local_t2p_l1263_ded13b6c2a_12
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_25 <= 131072.0
            value_20 = value_26
        if value_20:
            value_27 = local_t2p_l1261_b8de300dd3_0
            state.global_t2p_rt_core_ts_indexedText_162159____88cda5ca1b.value = value_27
            value_28 = local_t2p_l1263_ded13b6c2a_12
            state.global_t2p_rt_core_ts_indexedUnits_162180____4b96d94820.value = value_28
        else:
            pass
        value_29 = local_t2p_l1263_ded13b6c2a_12
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef = False
def fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, local_t2p_l1281_1d37910f04_0, local_t2p_l1282_a3c76ab328_1):
    "Generated function: fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef"
    global _linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: the RegExp source runtime has not been linked", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081 = False
def fn_t2p_rt_core_ts_stringSubstring_169873____f543297081(state, local_t2p_l1362_19ec6714a5_0, local_t2p_l1363_a1cdd80621_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringSubstring_169873____f543297081"
    if not _by_value:
        local_t2p_l1362_19ec6714a5_0 = local_t2p_l1362_19ec6714a5_0._value if not local_t2p_l1362_19ec6714a5_0._state else local_t2p_l1362_19ec6714a5_0.get()
        local_t2p_l1363_a1cdd80621_1 = local_t2p_l1363_a1cdd80621_1._value if not local_t2p_l1363_a1cdd80621_1._state else local_t2p_l1363_a1cdd80621_1.get()
    global _linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringSubstring_169873____f543297081 = True
    try:
        value_3 = local_t2p_l1362_19ec6714a5_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "substring", True)
        local_t2p_l1364_02d590daf2_4 = value_4
        value_6 = local_t2p_l1363_a1cdd80621_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        value_9 = local_t2p_l1364_02d590daf2_4
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_8, 0.0, value_13, True)
        local_t2p_l1365_b7974e2deb_14 = value_14
        value_16 = local_t2p_l1363_a1cdd80621_1
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        local_t2p_l1366_2ccc6e7158_17 = value_17
        value_19 = local_t2p_l1366_2ccc6e7158_17
        value_20 = value_19.tag
        value_21 = value_20 == 0
        if value_21:
            value_23 = local_t2p_l1364_02d590daf2_4
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_22 = value_27
        else:
            value_28 = local_t2p_l1366_2ccc6e7158_17
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_28, True)
            value_30 = local_t2p_l1364_02d590daf2_4
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_29, 0.0, value_34, True)
            value_22 = value_35
        local_t2p_l1367_ce48224e42_35 = value_22
        value_37 = local_t2p_l1365_b7974e2deb_14
        value_38 = local_t2p_l1367_ce48224e42_35
        value_39 = value_37 < value_38
        if value_39:
            value_41 = local_t2p_l1364_02d590daf2_4
            value_42 = local_t2p_l1365_b7974e2deb_14
            value_43 = local_t2p_l1367_ce48224e42_35
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_41, value_42, value_43, True)
            value_40 = value_44
        else:
            value_45 = local_t2p_l1364_02d590daf2_4
            value_46 = local_t2p_l1367_ce48224e42_35
            value_47 = local_t2p_l1365_b7974e2deb_14
            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_45, value_46, value_47, True)
            value_40 = value_48
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5 = False
def fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5(state, local_t2p_l1875_b917b22da8_0, local_t2p_l1876_600a8ef9d1_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5"
    if not _by_value:
        local_t2p_l1875_b917b22da8_0 = local_t2p_l1875_b917b22da8_0._value if not local_t2p_l1875_b917b22da8_0._state else local_t2p_l1875_b917b22da8_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l1875_b917b22da8_0
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5, True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_7], 1)
        local_t2p_l1877_7db9bedb31_8 = _Cell(value_8)
        value_10 = local_t2p_l1877_7db9bedb31_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_11, True)
        local_t2p_l1878_8fe7fe1461_12 = value_12
        value_14 = local_t2p_l1878_8fe7fe1461_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "length", True)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_15, True)
        local_t2p_l1879_d1454baf46_16 = value_16
        value_18 = local_t2p_l1879_d1454baf46_16
        value_19 = value_18 < 0.0
        if value_19:
            local_t2p_l1879_d1454baf46_16 = 0.0
        else:
            pass
        value_20 = local_t2p_l1879_d1454baf46_16
        value_21 = value_20 > 9007199254740991.0
        if value_21:
            local_t2p_l1879_d1454baf46_16 = 9007199254740991.0
        else:
            pass
        value_22 = local_t2p_l1879_d1454baf46_16
        value_23 = value_22 == 0.0
        if value_23:
            value_24 = local_t2p_l1878_8fe7fe1461_12
            value_25 = 0.0
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
            value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_24, "length", value_26, True)
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_28
        else:
            pass
        value_29 = local_t2p_l1878_8fe7fe1461_12
        value_30 = fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_29, 0.0, True)
        local_t2p_l1880_657ac10569_30 = value_30
        value_32 = local_t2p_l1878_8fe7fe1461_12
        value_33 = local_t2p_l1879_d1454baf46_16
        value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, value_32, value_33, 0.0, 1.0, 0.0, True)
        value_35 = local_t2p_l1878_8fe7fe1461_12
        value_36 = local_t2p_l1879_d1454baf46_16
        value_37 = value_36 - 1.0
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_35, "length", value_39, True)
        value_41 = local_t2p_l1880_657ac10569_30
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248 = False
def fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, local_t2p_l1934_a5aa7af499_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248"
    if not _by_value:
        local_t2p_l1934_a5aa7af499_0 = local_t2p_l1934_a5aa7af499_0._value if not local_t2p_l1934_a5aa7af499_0._state else local_t2p_l1934_a5aa7af499_0.get()
    global _linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248 = True
    try:
        value_2 = local_t2p_l1934_a5aa7af499_0
        if 2.0 == 0.0:
            value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 2.0))
        else:
            value_3 = value_2 / 2.0
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7 = False
def fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7(state, local_t2p_l2118_3a811a72ad_0, local_t2p_l2119_d25c22f72e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7"
    if not _by_value:
        local_t2p_l2118_3a811a72ad_0 = local_t2p_l2118_3a811a72ad_0._value if not local_t2p_l2118_3a811a72ad_0._state else local_t2p_l2118_3a811a72ad_0.get()
    global _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7 = True
    try:
        value_3 = local_t2p_l2118_3a811a72ad_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l2118_3a811a72ad_0
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_8 = local_t2p_l2118_3a811a72ad_0
            return value_8
        else:
            pass
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Object.prototype.valueOf primitive boxing is not translated yet", True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326 = False
def fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326(state, local_t2p_l2233_2bdeed0a57_0, local_t2p_l2234_5f94661316_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326"
    if not _by_value:
        local_t2p_l2234_5f94661316_1 = local_t2p_l2234_5f94661316_1._value if not local_t2p_l2234_5f94661316_1._state else local_t2p_l2234_5f94661316_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectExtensible_246833__7526e74326 = True
    try:
        value_3 = local_t2p_l2234_5f94661316_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2235_c0d4f60c97_4 = value_4
        value_6 = local_t2p_l2235_c0d4f60c97_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.isExtensible called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2235_c0d4f60c97_4
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d = False
def fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, local_t2p_l2236_4678a28fb0_0, local_t2p_l2237_6750f387a5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d"
    if not _by_value:
        local_t2p_l2236_4678a28fb0_0 = local_t2p_l2236_4678a28fb0_0._value if not local_t2p_l2236_4678a28fb0_0._state else local_t2p_l2236_4678a28fb0_0.get()
        local_t2p_l2237_6750f387a5_1 = local_t2p_l2237_6750f387a5_1._value if not local_t2p_l2237_6750f387a5_1._state else local_t2p_l2237_6750f387a5_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d = True
    try:
        value_3 = local_t2p_l2236_4678a28fb0_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l2236_4678a28fb0_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._copy_f170232bf178d6(value_9, False)
            local_t2p_l2238_9b79c57cb6_10 = value_10
            value_12 = local_t2p_l2238_9b79c57cb6_10
            value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
            value_14 = value_13 == 1
            if value_14:
                value_15 = local_t2p_l2238_9b79c57cb6_10
                if value_15.tag != 1:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                value_19 = not (value_18)
                if value_19:
                    value_20 = local_t2p_l2237_6750f387a5_1
                    value_21 = "Cannot perform '" + value_20
                    value_22 = value_21 + "' on a proxy that has been revoked"
                    value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_22, True)
                else:
                    pass
                value_24 = local_t2p_l2238_9b79c57cb6_10
                if value_24.tag != 1:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                return value_25
            else:
                pass
        else:
            pass
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing private Proxy state", True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(value_27, value_28, False, False, False)
        local_t2p_l2239_37526dad64_29 = _Cell(value_29)
        value_31 = local_t2p_l2239_37526dad64_29
        value_32 = value_31
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93 = False
def fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93(state, local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93"
    if not _by_value:
        local_t2p_l2243_4c84cda429_0 = local_t2p_l2243_4c84cda429_0._value if not local_t2p_l2243_4c84cda429_0._state else local_t2p_l2243_4c84cda429_0.get()
        local_t2p_l2244_fba5a58686_1 = local_t2p_l2244_fba5a58686_1._value if not local_t2p_l2244_fba5a58686_1._state else local_t2p_l2244_fba5a58686_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93 = True
    try:
        value_3 = local_t2p_l2243_4c84cda429_0
        value_4 = local_t2p_l2244_fba5a58686_1
        value_5 = fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_3, value_4, True)
        local_t2p_l2245_ae922251fc_5 = value_5
        value_7 = local_t2p_l2245_ae922251fc_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l2246_14a87b5388_9 = value_9
        value_11 = local_t2p_l2245_ae922251fc_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        local_t2p_l2247_5465214602_13 = value_13
        value_15 = local_t2p_l2247_5465214602_13
        value_16 = local_t2p_l2244_fba5a58686_1
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_15, value_16, True)
        value_18 = value_17.tag
        value_19 = value_18 != 0
        if value_19:
            value_20 = local_t2p_l2244_fba5a58686_1
            value_21 = "t2p: Proxy " + value_20
            value_22 = value_21 + " trap execution needs its native invariant profile"
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l2246_14a87b5388_9
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131 = False
def fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, local_t2p_l2305_2b7feb29ae_0, local_t2p_l2306_b959f12cc5_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131"
    if not _by_value:
        local_t2p_l2305_2b7feb29ae_0 = local_t2p_l2305_2b7feb29ae_0._value if not local_t2p_l2305_2b7feb29ae_0._state else local_t2p_l2305_2b7feb29ae_0.get()
        local_t2p_l2306_b959f12cc5_1 = local_t2p_l2306_b959f12cc5_1._value if not local_t2p_l2306_b959f12cc5_1._state else local_t2p_l2306_b959f12cc5_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131 = True
    try:
        value_3 = local_t2p_l2305_2b7feb29ae_0
        value_4 = fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_3, "getOwnPropertyDescriptor", True)
        local_t2p_l2307_84702502d9_4 = value_4
        value_6 = local_t2p_l2307_84702502d9_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        local_t2p_l2308_5d6e7580c6_8 = value_8
        value_10 = local_t2p_l2307_84702502d9_4
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        local_t2p_l2309_38f76ef0db_12 = value_12
        value_14 = local_t2p_l2309_38f76ef0db_12
        value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_14, "getOwnPropertyDescriptor", True)
        local_t2p_l2310_c8dde78b63_15 = value_15
        value_17 = local_t2p_l2310_c8dde78b63_15
        value_18 = value_17.tag
        value_19 = value_18 == 0
        if value_19:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l2308_5d6e7580c6_8
            value_23 = _Cell(value_22)
            value_24 = local_t2p_l2306_b959f12cc5_1
            value_25 = _Cell(value_24)
            value_26 = _Vector([value_23, value_25], 2)
            local_t2p_l2311_e24e86dba7_26 = _Cell(value_26)
            value_28 = local_t2p_l2311_e24e86dba7_26
            value_29 = value_28
            value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_21, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l2310_c8dde78b63_15
        value_32 = local_t2p_l2309_38f76ef0db_12
        value_33 = local_t2p_l2308_5d6e7580c6_8
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l2306_b959f12cc5_1
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_34, value_36], 2)
        local_t2p_l2312_39f143f72d_37 = _Cell(value_37)
        value_39 = local_t2p_l2312_39f143f72d_37
        value_40 = value_39
        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_31, value_32, value_40, True)
        local_t2p_l2313_f76e56e56b_41 = value_41
        local_t2p_l2314_7dab02c903_42 = "'getOwnPropertyDescriptor' on proxy: trap "
        value_44 = local_t2p_l2306_b959f12cc5_1
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_44, True)
        value_46 = "'" + value_45
        value_47 = value_46 + "'"
        local_t2p_l2315_05af16211f_47 = value_47
        value_49 = local_t2p_l2313_f76e56e56b_41
        value_50 = value_49.tag
        value_51 = value_50 != 7
        value_52 = value_51
        if value_51:
            value_53 = local_t2p_l2313_f76e56e56b_41
            value_54 = value_53.tag
            value_55 = value_54 != 0
            value_52 = value_55
        if value_52:
            value_56 = local_t2p_l2314_7dab02c903_42
            value_57 = value_56 + "returned neither object nor undefined for property "
            value_58 = local_t2p_l2315_05af16211f_47
            value_59 = value_57 + value_58
            value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_59, True)
            return value_60
        else:
            pass
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l2308_5d6e7580c6_8
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l2306_b959f12cc5_1
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_64, value_66], 2)
        local_t2p_l2316_c84f0e425d_67 = _Cell(value_67)
        value_69 = local_t2p_l2316_c84f0e425d_67
        value_70 = value_69
        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_62, value_70, True)
        local_t2p_l2317_ae34ba79f8_71 = value_71
        value_73 = local_t2p_l2313_f76e56e56b_41
        value_74 = value_73.tag
        value_75 = value_74 == 0
        if value_75:
            value_76 = local_t2p_l2317_ae34ba79f8_71
            value_77 = value_76.tag
            value_78 = value_77 == 0
            if value_78:
                value_79 = local_t2p_l2313_f76e56e56b_41
                return value_79
            else:
                pass
            value_80 = local_t2p_l2317_ae34ba79f8_71
            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "configurable", True)
            value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
            value_83 = not (value_82)
            if value_83:
                value_84 = local_t2p_l2314_7dab02c903_42
                value_85 = value_84 + "returned undefined for property "
                value_86 = local_t2p_l2315_05af16211f_47
                value_87 = value_85 + value_86
                value_88 = value_87 + " which is non-configurable in the proxy target"
                value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_88, True)
                return value_89
            else:
                pass
            value_90 = local_t2p_l2308_5d6e7580c6_8
            value_91 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_90, True)
            value_92 = not (value_91)
            if value_92:
                value_93 = local_t2p_l2314_7dab02c903_42
                value_94 = value_93 + "returned undefined for property "
                value_95 = local_t2p_l2315_05af16211f_47
                value_96 = value_94 + value_95
                value_97 = value_96 + " which exists in the non-extensible proxy target"
                value_98 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_97, True)
                return value_98
            else:
                pass
            value_99 = local_t2p_l2313_f76e56e56b_41
            return value_99
        else:
            pass
        value_100 = local_t2p_l2308_5d6e7580c6_8
        value_101 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_100, True)
        local_t2p_l2318_98d28950ba_101 = value_101
        value_103 = local_t2p_l2313_f76e56e56b_41
        value_104 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_103, True)
        local_t2p_l2319_1924a1e5c4_104 = value_104
        value_106 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2320_6cf7db83e5_106 = value_106
        value_108 = local_t2p_l2319_1924a1e5c4_104
        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_108, "get", True)
        value_110 = value_109
        if not value_109:
            value_111 = local_t2p_l2319_1924a1e5c4_104
            value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_111, "set", True)
            value_110 = value_112
        if value_110:
            value_113 = local_t2p_l2320_6cf7db83e5_106
            value_114 = local_t2p_l2319_1924a1e5c4_104
            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "get", True)
            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_113, "get", value_115, True)
            value_117 = local_t2p_l2320_6cf7db83e5_106
            value_118 = local_t2p_l2319_1924a1e5c4_104
            value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "set", True)
            value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_117, "set", value_119, True)
        else:
            value_121 = local_t2p_l2320_6cf7db83e5_106
            value_122 = local_t2p_l2319_1924a1e5c4_104
            value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, "value", True)
            value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "value", value_123, True)
            value_125 = local_t2p_l2320_6cf7db83e5_106
            value_126 = local_t2p_l2319_1924a1e5c4_104
            value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, "writable", True)
            value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127, True)
            value_129 = value_128
            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
            value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_125, "writable", value_130, True)
        value_132 = local_t2p_l2320_6cf7db83e5_106
        value_133 = local_t2p_l2319_1924a1e5c4_104
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "enumerable", True)
        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134, True)
        value_136 = value_135
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_132, "enumerable", value_137, True)
        value_139 = local_t2p_l2319_1924a1e5c4_104
        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "configurable", True)
        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140, True)
        local_t2p_l2321_3677a5889c_141 = value_141
        value_143 = local_t2p_l2320_6cf7db83e5_106
        value_144 = local_t2p_l2321_3677a5889c_141
        value_145 = value_144
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
        value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "configurable", value_146, True)
        value_148 = local_t2p_l2317_ae34ba79f8_71
        value_149 = local_t2p_l2320_6cf7db83e5_106
        value_150 = local_t2p_l2318_98d28950ba_101
        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, value_148, value_149, value_150, True)
        value_152 = not (value_151)
        if value_152:
            value_153 = local_t2p_l2314_7dab02c903_42
            value_154 = value_153 + "returned descriptor for property "
            value_155 = local_t2p_l2315_05af16211f_47
            value_156 = value_154 + value_155
            value_157 = value_156 + " that is incompatible with the existing property in the proxy target"
            value_158 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_157, True)
            return value_158
        else:
            pass
        value_159 = local_t2p_l2321_3677a5889c_141
        value_160 = not (value_159)
        if value_160:
            value_161 = local_t2p_l2317_ae34ba79f8_71
            value_162 = value_161.tag
            value_163 = value_162 == 0
            value_164 = value_163
            if not value_163:
                value_165 = local_t2p_l2317_ae34ba79f8_71
                value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "configurable", True)
                value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_166, True)
                value_164 = value_167
            if value_164:
                value_168 = local_t2p_l2314_7dab02c903_42
                value_169 = value_168 + "reported non-configurability for property "
                value_170 = local_t2p_l2315_05af16211f_47
                value_171 = value_169 + value_170
                value_172 = value_171 + " which is either non-existent or configurable in the proxy target"
                value_173 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_172, True)
                return value_173
            else:
                pass
            value_174 = local_t2p_l2320_6cf7db83e5_106
            value_175 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_174, "writable", True)
            value_176 = value_175
            if value_175:
                value_177 = local_t2p_l2320_6cf7db83e5_106
                value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_177, "writable", True)
                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_178, True)
                value_180 = not (value_179)
                value_176 = value_180
            value_181 = value_176
            if value_176:
                value_182 = local_t2p_l2317_ae34ba79f8_71
                value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_182, "writable", True)
                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183, True)
                value_181 = value_184
            if value_181:
                value_185 = local_t2p_l2314_7dab02c903_42
                value_186 = value_185 + "reported non-configurable and non-writable for property "
                value_187 = local_t2p_l2315_05af16211f_47
                value_188 = value_186 + value_187
                value_189 = value_188 + " which is non-configurable, writable in the proxy target"
                value_190 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_189, True)
                return value_190
            else:
                pass
        else:
            pass
        value_191 = local_t2p_l2320_6cf7db83e5_106
        return value_191
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01 = False
def fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "at", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc = False
def fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "indexOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388 = False
def fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275770____1675f4d388 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toLowerCase", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2 = False
def fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toLocaleLowerCase", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3 = False
def fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3(state, local_t2p_l2589_df2f43f6e6_0, local_t2p_l2590_bb4a26d32c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3"
    if not _by_value:
        local_t2p_l2589_df2f43f6e6_0 = local_t2p_l2589_df2f43f6e6_0._value if not local_t2p_l2589_df2f43f6e6_0._state else local_t2p_l2589_df2f43f6e6_0.get()
        local_t2p_l2590_bb4a26d32c_1 = local_t2p_l2590_bb4a26d32c_1._value if not local_t2p_l2590_bb4a26d32c_1._state else local_t2p_l2590_bb4a26d32c_1.get()
    global _linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3 = True
    try:
        value_3 = local_t2p_l2589_df2f43f6e6_0
        value_4 = local_t2p_l2590_bb4a26d32c_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, value_3, value_4, True, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6 = False
def fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6(state, local_t2p_l2630_9eb1e8ccca_0, local_t2p_l2631_8bbb6d3601_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6"
    if not _by_value:
        local_t2p_l2630_9eb1e8ccca_0 = local_t2p_l2630_9eb1e8ccca_0._value if not local_t2p_l2630_9eb1e8ccca_0._state else local_t2p_l2630_9eb1e8ccca_0.get()
        local_t2p_l2631_8bbb6d3601_1 = local_t2p_l2631_8bbb6d3601_1._value if not local_t2p_l2631_8bbb6d3601_1._state else local_t2p_l2631_8bbb6d3601_1.get()
    global _linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6 = True
    try:
        value_3 = local_t2p_l2630_9eb1e8ccca_0
        value_4 = local_t2p_l2631_8bbb6d3601_1
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a(state, value_3, value_4, True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71 = False
def fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71(state, local_t2p_l2632_1064e526d8_0, local_t2p_l2633_f1f79225a8_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71"
    global _linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Constructor WeakMap requires 'new'", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c = False
def fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c(state, local_t2p_l2689_4888c41ba6_0, local_t2p_l2690_7126d51fa9_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c"
    if not _by_value:
        local_t2p_l2689_4888c41ba6_0 = local_t2p_l2689_4888c41ba6_0._value if not local_t2p_l2689_4888c41ba6_0._state else local_t2p_l2689_4888c41ba6_0.get()
        local_t2p_l2690_7126d51fa9_1 = local_t2p_l2690_7126d51fa9_1._value if not local_t2p_l2690_7126d51fa9_1._state else local_t2p_l2690_7126d51fa9_1.get()
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameGet_30_a084d1062c = True
    try:
        value_3 = local_t2p_l2689_4888c41ba6_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        if value_5:
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_6
        else:
            pass
        value_7 = local_t2p_l2689_4888c41ba6_0
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, value_7, True)
        local_t2p_l2691_ee8c6adba1_8 = value_8
        value_10 = local_t2p_l2691_ee8c6adba1_8
        value_11 = local_t2p_l2690_7126d51fa9_1
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_10, value_11, True)
        local_t2p_l2692_e1e290e3f5_12 = value_12
        value_14 = local_t2p_l2692_e1e290e3f5_12
        value_15 = value_14 >= 0.0
        if value_15:
            value_17 = local_t2p_l2691_ee8c6adba1_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = local_t2p_l2692_e1e290e3f5_12
            value_22 = value_21
            if math.isnan(value_22):
                value_22 = 0
            elif math.isinf(value_22):
                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
            else:
                value_22 = int(value_22)
            value_23 = int(value_22) & ((1 << 64) - 1)
            if value_23 < 0 or value_23 >= len(value_20.cells):
                raise PortableFault(1, None)
            value_24 = value_20.cells[value_23]
            value_24 = value_24._value if not value_24._state else value_24.get()
            value_16 = value_24
        else:
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = value_25
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f = False
def fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f(state, local_t2p_l2722_c8511b3ffc_0, local_t2p_l2723_335b374f26_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f"
    if not _by_value:
        local_t2p_l2722_c8511b3ffc_0 = local_t2p_l2722_c8511b3ffc_0._value if not local_t2p_l2722_c8511b3ffc_0._state else local_t2p_l2722_c8511b3ffc_0.get()
    global _linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f = True
    try:
        value_3 = local_t2p_l2722_c8511b3ffc_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "keys", True)
        value_5 = local_t2p_l2722_c8511b3ffc_0
        value_6 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_5, "map-keys", value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545 = False
def fn_t2p_rt_core_ts_mapEntries_311626____858903f545(state, local_t2p_l2726_5408b73ac5_0, local_t2p_l2727_3707101972_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapEntries_311626____858903f545"
    if not _by_value:
        local_t2p_l2726_5408b73ac5_0 = local_t2p_l2726_5408b73ac5_0._value if not local_t2p_l2726_5408b73ac5_0._state else local_t2p_l2726_5408b73ac5_0.get()
    global _linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapEntries_311626____858903f545 = True
    try:
        value_3 = local_t2p_l2726_5408b73ac5_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "entries", True)
        value_5 = local_t2p_l2726_5408b73ac5_0
        value_6 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_5, "map-entries", value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c = False
def fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c(state, local_t2p_l2728_20eb83c28a_0, local_t2p_l2729_4acbf1fbfd_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c"
    if not _by_value:
        local_t2p_l2728_20eb83c28a_0 = local_t2p_l2728_20eb83c28a_0._value if not local_t2p_l2728_20eb83c28a_0._state else local_t2p_l2728_20eb83c28a_0.get()
        local_t2p_l2729_4acbf1fbfd_1 = local_t2p_l2729_4acbf1fbfd_1._value if not local_t2p_l2729_4acbf1fbfd_1._state else local_t2p_l2729_4acbf1fbfd_1.get()
    global _linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_setAdd_311787____e9cad9ce2c = True
    try:
        value_3 = local_t2p_l2729_4acbf1fbfd_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2730_ab07790db6_4 = value_4
        value_6 = local_t2p_l2728_20eb83c28a_0
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_6, "add", True)
        value_8 = local_t2p_l2730_ab07790db6_4
        value_9 = local_t2p_l2730_ab07790db6_4
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_7, value_8, value_9, True)
        value_11 = local_t2p_l2728_20eb83c28a_0
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da = False
def fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, local_t2p_l2910_a4bd44e68c_0, local_t2p_l2911_f55669b6bb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da"
    if not _by_value:
        local_t2p_l2910_a4bd44e68c_0 = local_t2p_l2910_a4bd44e68c_0._value if not local_t2p_l2910_a4bd44e68c_0._state else local_t2p_l2910_a4bd44e68c_0.get()
        local_t2p_l2911_f55669b6bb_1 = local_t2p_l2911_f55669b6bb_1._value if not local_t2p_l2911_f55669b6bb_1._state else local_t2p_l2911_f55669b6bb_1.get()
    global _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da = True
    try:
        value_3 = local_t2p_l2911_f55669b6bb_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l2912_b36d9dfdb2_5 = value_5
        value_7 = local_t2p_l2911_f55669b6bb_1
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        local_t2p_l2913_c9cf728e16_8 = value_8
        value_10 = local_t2p_l2913_c9cf728e16_8
        value_11 = value_10.tag
        value_12 = value_11 != 7
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l2913_c9cf728e16_8
            value_15 = value_14.tag
            value_16 = value_15 != 1
            value_13 = value_16
        if value_13:
            value_17 = local_t2p_l2913_c9cf728e16_8
            value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013(state, value_17, True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l2912_b36d9dfdb2_5
        value_20 = value_19.tag
        value_21 = value_20 != 7
        if value_21:
            value_22 = local_t2p_l2912_b36d9dfdb2_5
            return value_22
        else:
            pass
        value_23 = local_t2p_l2912_b36d9dfdb2_5
        if value_23.tag != 7:
            raise PortableFault(1, None)
        value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
        value_27 = _storage._read_tag_f170232bf178d6(value_26, None)
        value_28 = value_27 == 1
        if value_28:
            value_29 = local_t2p_l2910_a4bd44e68c_0
            value_30 = local_t2p_l2912_b36d9dfdb2_5
            value_31 = fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93(state, value_30, "setPrototypeOf", True)
            value_32 = _Cell(value_31)
            value_33 = local_t2p_l2913_c9cf728e16_8
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_32, value_34], 2)
            local_t2p_l2914_77a2e458a7_35 = _Cell(value_35)
            value_37 = local_t2p_l2914_77a2e458a7_35
            value_38 = value_37
            value_39 = fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, value_29, value_38, True)
            value_40 = local_t2p_l2912_b36d9dfdb2_5
            return value_40
        else:
            pass
        value_41 = local_t2p_l2912_b36d9dfdb2_5
        if value_41.tag != 7:
            raise PortableFault(1, None)
        value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_42, True)
        value_44 = local_t2p_l2913_c9cf728e16_8
        value_45 = fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_43, value_44, True)
        if value_45:
            value_46 = local_t2p_l2912_b36d9dfdb2_5
            return value_46
        else:
            pass
        value_47 = local_t2p_l2912_b36d9dfdb2_5
        if value_47.tag != 7:
            raise PortableFault(1, None)
        value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
        value_49 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = _reference_identity(value_48) == _reference_identity(value_49)
        if value_50:
            value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Immutable prototype object 'Object.prototype' cannot have their prototype set", True)
            return value_51
        else:
            pass
        value_52 = local_t2p_l2912_b36d9dfdb2_5
        if value_52.tag != 7:
            raise PortableFault(1, None)
        value_53 = (value_52._payload[0] if type(value_52._payload) is tuple else value_52._payload[0].get())
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
        value_56 = _storage._read_tag_f170232bf178d6(value_55, None)
        value_57 = value_56 == 35
        if value_57:
            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Immutable prototype object '#<Window>' cannot have their prototype set", True)
            return value_58
        else:
            pass
        value_59 = local_t2p_l2912_b36d9dfdb2_5
        if value_59.tag != 7:
            raise PortableFault(1, None)
        value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
        value_63 = _storage._read_tag_f170232bf178d6(value_62, None)
        value_64 = value_63 == 36
        if value_64:
            value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Immutable prototype object '#<EventTarget>' cannot have their prototype set", True)
            return value_65
        else:
            pass
        value_66 = local_t2p_l2912_b36d9dfdb2_5
        if value_66.tag != 7:
            raise PortableFault(1, None)
        value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[9].get() if value_68._addressed & (1 << 9) else value_68._fields[9])
        value_70 = not (value_69)
        if value_70:
            value_71 = local_t2p_l2912_b36d9dfdb2_5
            if value_71.tag != 7:
                raise PortableFault(1, None)
            value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
            value_75 = _storage._read_tag_f170232bf178d6(value_74, None)
            value_76 = value_75 == 30
            if value_76:
                value_77 = "[object Module] is not extensible"
            else:
                value_77 = "#<Object> is not extensible"
            value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_77, True)
            return value_78
        else:
            pass
        value_79 = local_t2p_l2913_c9cf728e16_8
        local_t2p_l2915_36d60b393e_79 = _Cell(value_79)
        while True:
            value_81 = local_t2p_l2915_36d60b393e_79._value if not local_t2p_l2915_36d60b393e_79._state else local_t2p_l2915_36d60b393e_79.get()
            value_82 = value_81.tag
            value_83 = value_82 == 7
            value_84 = value_83
            if not value_84:
                break
            try:
                value_85 = local_t2p_l2915_36d60b393e_79._value if not local_t2p_l2915_36d60b393e_79._state else local_t2p_l2915_36d60b393e_79.get()
                value_86 = local_t2p_l2912_b36d9dfdb2_5
                value_87 = fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_85, value_86, True)
                if value_87:
                    value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cyclic __proto__ value", True)
                    return value_88
                else:
                    pass
                value_89 = local_t2p_l2915_36d60b393e_79._value if not local_t2p_l2915_36d60b393e_79._state else local_t2p_l2915_36d60b393e_79.get()
                if value_89.tag != 7:
                    raise PortableFault(1, None)
                value_90 = (value_89._payload[0] if type(value_89._payload) is tuple else value_89._payload[0].get())
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = (value_91._fields[6].get() if value_91._addressed & (1 << 6) else value_91._fields[6])
                value_93 = _storage._read_tag_f170232bf178d6(value_92, None)
                value_94 = value_93 == 1
                if value_94:
                    raise _Break()
                else:
                    pass
                value_95 = local_t2p_l2915_36d60b393e_79._value if not local_t2p_l2915_36d60b393e_79._state else local_t2p_l2915_36d60b393e_79.get()
                if value_95.tag != 7:
                    raise PortableFault(1, None)
                value_96 = (value_95._payload[0] if type(value_95._payload) is tuple else value_95._payload[0].get())
                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_96, True)
                local_t2p_l2915_36d60b393e_79._value = value_97
                local_t2p_l2915_36d60b393e_79._state = 0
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
        value_98 = None
        try:
            value_100 = local_t2p_l2912_b36d9dfdb2_5
            if value_100.tag != 7:
                raise PortableFault(1, None)
            value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_99 = value_102
        except PortableFault as value_103:
            value_98 = value_103
            value_99 = None
        value_104 = local_t2p_l2913_c9cf728e16_8
        if value_98 is not None:
            raise value_98
        value_99._cell(0).value = value_104
        value_105 = local_t2p_l2912_b36d9dfdb2_5
        return value_105
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037 = False
def fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037(state, local_t2p_l3052_cdbf3e323d_0, local_t2p_l3053_64d5eaa8b0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037"
    if not _by_value:
        local_t2p_l3053_64d5eaa8b0_1 = local_t2p_l3053_64d5eaa8b0_1._value if not local_t2p_l3053_64d5eaa8b0_1._state else local_t2p_l3053_64d5eaa8b0_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__b0877e5037 = True
    try:
        value_3 = local_t2p_l3053_64d5eaa8b0_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3054_2469e94537_4 = value_4
        value_6 = local_t2p_l3054_2469e94537_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.preventExtensions called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l3054_2469e94537_4
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942 = False
def fn_t2p_rt_core_ts_objectEntries_352031____576c946942(state, local_t2p_l3062_fcd4418959_0, local_t2p_l3063_448bf3ad9f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectEntries_352031____576c946942"
    if not _by_value:
        local_t2p_l3063_448bf3ad9f_1 = local_t2p_l3063_448bf3ad9f_1._value if not local_t2p_l3063_448bf3ad9f_1._state else local_t2p_l3063_448bf3ad9f_1.get()
    global _linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectEntries_352031____576c946942 = True
    try:
        value_3 = local_t2p_l3063_448bf3ad9f_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_4, True)
        local_t2p_l3064_873c5c774d_5 = value_5
        value_7 = local_t2p_l3064_873c5c774d_5
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c(state, value_7, True)
        local_t2p_l3065_4cc9e4b2f3_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l3066_e09aba16e3_10 = _Cell(value_10)
        value_12 = local_t2p_l3066_e09aba16e3_10
        value_13 = value_12
        local_t2p_l3067_6697fd0620_13 = value_13
        local_t2p_l3068_29f7341b4e_14 = 0.0
        while True:
            value_16 = local_t2p_l3068_29f7341b4e_14
            value_17 = local_t2p_l3065_4cc9e4b2f3_8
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
                value_24 = local_t2p_l3064_873c5c774d_5
                value_25 = local_t2p_l3065_4cc9e4b2f3_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l3068_29f7341b4e_14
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
                    value_32 = local_t2p_l3067_6697fd0620_13
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l3065_4cc9e4b2f3_8
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l3068_29f7341b4e_14
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_35.cells):
                        raise PortableFault(1, None)
                    value_39 = value_35.cells[value_38]
                    value_39 = value_39._value if not value_39._state else value_39.get()
                    value_40 = value_39
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                    value_42 = _Cell(value_41)
                    value_43 = local_t2p_l3064_873c5c774d_5
                    value_44 = local_t2p_l3065_4cc9e4b2f3_8
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l3068_29f7341b4e_14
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
                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, value_49, True)
                    value_51 = _Cell(value_50)
                    value_52 = _Vector([value_42, value_51], 2)
                    local_t2p_l3069_82e2dd8596_52 = _Cell(value_52)
                    value_54 = local_t2p_l3069_82e2dd8596_52
                    value_55 = value_54
                    value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_55, True)
                    value_57 = value_33.capacity
                    try:
                        value_33.cells.append(_Cell(value_56))
                        value_58 = len(value_33.cells)
                        value_33.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                        if value_33.capacity != value_57:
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
                value_59 = local_t2p_l3068_29f7341b4e_14
                value_60 = value_59 + 1.0
                local_t2p_l3068_29f7341b4e_14 = value_60
            except _Continue:
                continue
            except _Break:
                break
        value_61 = local_t2p_l3067_6697fd0620_13
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_61, True)
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2 = False
def fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state):
    "Generated function: fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2"
    global _linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayCall_366445____177b1e1049), (state, ))
            value_5 = value_4()
            def value_6():
                def invoke(argument0, argument1):
                    return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_6()
                return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d), (state, ))
            value_7 = value_6()
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "Array", 1.0, value_5, value_7, True)
            local_t2p_l3197_f2851362a1_8 = value_8
            value_10 = local_t2p_l3197_f2851362a1_8
            value_11 = value_10.tag
            value_12 = value_11 == 7
            if value_12:
                value_13 = local_t2p_l3197_f2851362a1_8
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                def value_15():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_15()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayIsArray_360095____f023620bbe), (state, ))
                value_16 = value_15()
                value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_14, "isArray", value_16, True)
                value_18 = local_t2p_l3197_f2851362a1_8
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                def value_20():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_20()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFrom_360226____b3833edfac), (state, ))
                value_21 = value_20()
                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_19, "from", value_21, True)
                value_23 = local_t2p_l3197_f2851362a1_8
                if value_23.tag != 7:
                    raise PortableFault(1, None)
                value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
                value_25 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
                value_25 = value_25._value if not value_25._state else value_25.get()
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_24, "prototype", value_27, False, False, False, True)
            else:
                pass
            value_29 = local_t2p_l3197_f2851362a1_8
            value_30 = value_29.tag
            value_31 = value_30 == 7
            if value_31:
                value_32 = local_t2p_l3197_f2851362a1_8
                if value_32.tag != 7:
                    raise PortableFault(1, None)
                value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_33, "Array", True)
            else:
                pass
            value_35 = local_t2p_l3197_f2851362a1_8
            state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2.value = value_35
            value_36 = local_t2p_l3197_f2851362a1_8
            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_36, True)
        else:
            pass
        value_38 = state.global_t2p_rt_core_ts_arrayGlobalCache_15063____bbb3b137b2
        value_38 = value_38._value if not value_38._state else value_38.get()
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212 = False
def fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212"
    global _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212, unit_232313f05355, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_393690____566cd8b212 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "isNaN", 1.0, value_5, True)
            state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_isNaNCache_15440____69f13ca0de
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367 = False
def fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, local_t2p_l3470_fcc3c1e2c8_0, local_t2p_l3471_cc85743ba9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367"
    if not _by_value:
        local_t2p_l3470_fcc3c1e2c8_0 = local_t2p_l3470_fcc3c1e2c8_0._value if not local_t2p_l3470_fcc3c1e2c8_0._state else local_t2p_l3470_fcc3c1e2c8_0.get()
        local_t2p_l3471_cc85743ba9_1 = local_t2p_l3471_cc85743ba9_1._value if not local_t2p_l3471_cc85743ba9_1._state else local_t2p_l3471_cc85743ba9_1.get()
    global _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367 = True
    try:
        value_3 = local_t2p_l3471_cc85743ba9_1
        value_4 = value_3.tag
        value_5 = value_4 == 0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l3471_cc85743ba9_1
            value_8 = value_7.tag
            value_9 = value_8 == 1
            value_6 = value_9
        if value_6:
            return None
        else:
            pass
        value_10 = local_t2p_l3470_fcc3c1e2c8_0
        value_11 = local_t2p_l3471_cc85743ba9_1
        value_12 = _Vector([], 0)
        local_t2p_l3472_a9e5dc2c64_12 = _Cell(value_12)
        value_14 = local_t2p_l3472_a9e5dc2c64_12
        value_15 = value_14
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, value_10, value_11, value_15, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15 = False
def fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15 = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3 = False
def fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "at", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d = False
def fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d(state):
    "Generated function: fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d"
    global _linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorClassCache_14561___i_8b15c5139d = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_moduleFunctionValues_7135_0bd4664ade(state):
    "Generated function: fn_t2p_rt_core_ts_moduleFunctionValues_7135_0bd4664ade"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_1 = _Cell(value_1)
        value_3 = local_t2p_l9_48b1474cb7_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_errorStacks_106021___init_15e967c118(state):
    "Generated function: fn_t2p_rt_core_ts_errorStacks_106021___init_15e967c118"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_sortMinGallop_215422___in_dce5bf8ada(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortMinGallop_215422___in_dce5bf8ada"
    _leaf_result = None
    _leaf_result = 7.0
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13 = False
def fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_272612____52a37f41b4(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3 = False
def fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3 = True
    try:
        value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_272890____4e2b11ef34(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315 = False
def fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315 = True
    try:
        value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a = False
def fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a = True
    try:
        value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273119____4f0f81706c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1 = False
def fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1 = True
    try:
        value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273617____b7bb0baebe(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48 = False
def fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48 = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_274505____06659a737e(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11 = False
def fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11 = True
    try:
        value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275069____f04ebcf775(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47 = False
def fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47 = True
    try:
        value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9 = False
def fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_weakRefTargets_294036___i_947c571e14(state):
    "Generated function: fn_t2p_rt_core_ts_weakRefTargets_294036___i_947c571e14"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7 = False
def fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7(state):
    "Generated function: fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7"
    global _linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_realmExit_404749___initia_38df2d9ed7 = True
    try:
        def value_1():
            def invoke():
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state)
            def clone():
                return value_1()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de), (state, ))
        value_2 = value_1()
        return value_2
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712 = False
def fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712 = True
    try:
        value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_408467____0a86c5e0bb(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d = False
def fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_408919_done___ini_dea62e4c6d = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
