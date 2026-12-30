# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961 = False
def fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961(state):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961"
    global _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961 = True
    _leaf_result = None
    value_1 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3 = False
def fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, local_t2p_l81_ac80d6242e_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
    global _linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3 = True
    try:
        value_2 = local_t2p_l81_ac80d6242e_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
        value_5 = _storage._read_tag_f170232bf178d6(value_4, None)
        value_6 = value_5 == 1
        if value_6:
            value_7 = local_t2p_l81_ac80d6242e_0
            value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
            value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_proxyPrototype_260648____45aa05a98a(state, value_8, True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l81_ac80d6242e_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = value_12 != ""
        if value_13:
            value_14 = local_t2p_l81_ac80d6242e_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            value_17 = value_16 + " prototype identity is unproved"
            value_18 = "t2p: " + value_17
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l81_ac80d6242e_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517 = False
def fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517(state, local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1, local_t2p_l213_82c75efeee_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517"
    if not _by_value:
        local_t2p_l211_804722c2e7_0 = local_t2p_l211_804722c2e7_0._value if not local_t2p_l211_804722c2e7_0._state else local_t2p_l211_804722c2e7_0.get()
        local_t2p_l212_c44a312e45_1 = local_t2p_l212_c44a312e45_1._value if not local_t2p_l212_c44a312e45_1._state else local_t2p_l212_c44a312e45_1.get()
        local_t2p_l213_82c75efeee_2 = local_t2p_l213_82c75efeee_2._value if not local_t2p_l213_82c75efeee_2._state else local_t2p_l213_82c75efeee_2.get()
    global _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517 = True
    try:
        value_4 = local_t2p_l211_804722c2e7_0
        value_5 = local_t2p_l212_c44a312e45_1
        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, value_4, value_5, True)
        local_t2p_l214_0cab2ba1c0_6 = value_6
        value_8 = local_t2p_l211_804722c2e7_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l215_d22d0faa12_11 = value_11
        value_13 = local_t2p_l214_0cab2ba1c0_6
        value_14 = value_13 >= 0.0
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l215_d22d0faa12_11
            value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
            value_18 = value_17 == 31
            value_15 = value_18
        if value_15:
            value_19 = local_t2p_l215_d22d0faa12_11
            if value_19.tag != 31:
                raise PortableFault(1, None)
            value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = local_t2p_l214_0cab2ba1c0_6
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
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
            value_28 = local_t2p_l213_82c75efeee_2
            if value_27 is None:
                raise PortableFault(1, None)
            value_29 = value_27.invoke(value_28)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd = False
def fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4, local_t2p_l225_a8efe57cb0_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
        local_t2p_l221_d6c300ab65_1 = local_t2p_l221_d6c300ab65_1._value if not local_t2p_l221_d6c300ab65_1._state else local_t2p_l221_d6c300ab65_1.get()
        local_t2p_l222_6f0d581dde_2 = local_t2p_l222_6f0d581dde_2._value if not local_t2p_l222_6f0d581dde_2._state else local_t2p_l222_6f0d581dde_2.get()
        local_t2p_l223_5ab93ccfa9_3 = local_t2p_l223_5ab93ccfa9_3._value if not local_t2p_l223_5ab93ccfa9_3._state else local_t2p_l223_5ab93ccfa9_3.get()
        local_t2p_l224_cf6aece5de_4 = local_t2p_l224_cf6aece5de_4._value if not local_t2p_l224_cf6aece5de_4._state else local_t2p_l224_cf6aece5de_4.get()
        local_t2p_l225_a8efe57cb0_5 = local_t2p_l225_a8efe57cb0_5._value if not local_t2p_l225_a8efe57cb0_5._state else local_t2p_l225_a8efe57cb0_5.get()
    global _linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd = True
    try:
        value_7 = local_t2p_l220_e44eb8cb0e_0
        value_8 = local_t2p_l221_d6c300ab65_1
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = local_t2p_l222_6f0d581dde_2
        value_12 = local_t2p_l223_5ab93ccfa9_3
        value_13 = local_t2p_l224_cf6aece5de_4
        value_14 = local_t2p_l225_a8efe57cb0_5
        value_15 = fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_7, value_10, value_11, value_12, value_13, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c = False
def fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, local_t2p_l233_e0ea624ee3_2, local_t2p_l234_99f8724dff_3, local_t2p_l235_26c22d455c_4, local_t2p_l236_fe30b3e5b5_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c"
    if not _by_value:
        local_t2p_l231_a364d5672e_0 = local_t2p_l231_a364d5672e_0._value if not local_t2p_l231_a364d5672e_0._state else local_t2p_l231_a364d5672e_0.get()
        local_t2p_l232_30d45adcf1_1 = local_t2p_l232_30d45adcf1_1._value if not local_t2p_l232_30d45adcf1_1._state else local_t2p_l232_30d45adcf1_1.get()
        local_t2p_l233_e0ea624ee3_2 = local_t2p_l233_e0ea624ee3_2._value if not local_t2p_l233_e0ea624ee3_2._state else local_t2p_l233_e0ea624ee3_2.get()
        local_t2p_l234_99f8724dff_3 = local_t2p_l234_99f8724dff_3._value if not local_t2p_l234_99f8724dff_3._state else local_t2p_l234_99f8724dff_3.get()
        local_t2p_l235_26c22d455c_4 = local_t2p_l235_26c22d455c_4._value if not local_t2p_l235_26c22d455c_4._state else local_t2p_l235_26c22d455c_4.get()
        local_t2p_l236_fe30b3e5b5_5 = local_t2p_l236_fe30b3e5b5_5._value if not local_t2p_l236_fe30b3e5b5_5._state else local_t2p_l236_fe30b3e5b5_5.get()
    global _linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c = True
    try:
        value_7 = local_t2p_l231_a364d5672e_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
        value_11 = value_10 == 36
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l232_30d45adcf1_1
            value_14 = value_13.tag
            value_15 = value_14 == 4
            value_12 = value_15
        if value_12:
            value_16 = local_t2p_l232_30d45adcf1_1
            if value_16.tag != 4:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = "Failed to set a named property '" + value_17
            value_19 = value_18 + "' on 'WindowProperties': Named property setter is not supported."
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
            return None
        else:
            pass
        value_21 = local_t2p_l231_a364d5672e_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
        value_24 = _storage._copy_f170232bf178d6(value_23, False)
        local_t2p_l237_c486ecb3d7_24 = value_24
        value_26 = local_t2p_l237_c486ecb3d7_24
        value_27 = _storage._read_tag_f170232bf178d6(value_26, None)
        value_28 = value_27 == 16
        if value_28:
            value_29 = local_t2p_l237_c486ecb3d7_24
            if value_29.tag != 16:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[4] if type(value_29._payload) is tuple else value_29._payload[4].get())
            value_31 = local_t2p_l232_30d45adcf1_1
            value_32 = local_t2p_l233_e0ea624ee3_2
            value_33 = local_t2p_l234_99f8724dff_3
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l235_26c22d455c_4
                value_34 = value_35
            value_36 = value_34
            if value_34:
                value_37 = local_t2p_l236_fe30b3e5b5_5
                value_36 = value_37
            if value_30 is None:
                raise PortableFault(1, None)
            value_38 = value_30.invoke(value_31, value_32, value_36, False)
            return None
        else:
            pass
        value_39 = local_t2p_l237_c486ecb3d7_24
        value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
        value_41 = value_40 == 3
        value_42 = value_41
        if value_41:
            value_43 = local_t2p_l232_30d45adcf1_1
            value_44 = value_43.tag
            value_45 = value_44 == 4
            value_42 = value_45
        value_46 = value_42
        if value_42:
            value_47 = local_t2p_l232_30d45adcf1_1
            if value_47.tag != 4:
                raise PortableFault(1, None)
            value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_48, True)
            value_50 = value_49 >= 0.0
            value_46 = value_50
        if value_46:
            value_51 = local_t2p_l234_99f8724dff_3
            value_52 = not (value_51)
            value_53 = value_52
            if not value_52:
                value_54 = local_t2p_l235_26c22d455c_4
                value_55 = not (value_54)
                value_53 = value_55
            value_56 = value_53
            if not value_53:
                value_57 = local_t2p_l236_fe30b3e5b5_5
                value_58 = not (value_57)
                value_56 = value_58
            if value_56:
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: defining array exotic descriptors is not translated yet", True)
                return None
            else:
                pass
            value_60 = local_t2p_l231_a364d5672e_0
            value_61 = local_t2p_l232_30d45adcf1_1
            if value_61.tag != 4:
                raise PortableFault(1, None)
            value_62 = (value_61._payload[0] if type(value_61._payload) is tuple else value_61._payload[0].get())
            value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_62, True)
            value_64 = local_t2p_l233_e0ea624ee3_2
            value_65 = fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514(state, value_60, value_63, value_64, True)
            return None
        else:
            pass
        value_66 = local_t2p_l237_c486ecb3d7_24
        value_67 = _storage._read_tag_f170232bf178d6(value_66, None)
        value_68 = value_67 == 30
        value_69 = value_68
        if value_68:
            value_70 = local_t2p_l232_30d45adcf1_1
            value_71 = value_70.tag
            value_72 = value_71 == 4
            value_69 = value_72
        if value_69:
            value_73 = local_t2p_l237_c486ecb3d7_24
            if value_73.tag != 30:
                raise PortableFault(1, None)
            value_74 = (value_73._payload[1] if type(value_73._payload) is tuple else value_73._payload[1].get())
            value_75 = local_t2p_l232_30d45adcf1_1
            if value_75.tag != 4:
                raise PortableFault(1, None)
            value_76 = (value_75._payload[0] if type(value_75._payload) is tuple else value_75._payload[0].get())
            value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_74, value_76, True)
            local_t2p_l238_82cc8a8f4f_77 = value_77
            value_79 = local_t2p_l238_82cc8a8f4f_77
            value_80 = value_79 < 0.0
            if value_80:
                value_81 = local_t2p_l232_30d45adcf1_1
                value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_81, True)
                value_83 = value_82 + ""
                value_84 = "Cannot redefine property: " + value_83
                value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_84, True)
                return None
            else:
                pass
            value_86 = local_t2p_l237_c486ecb3d7_24
            if value_86.tag != 30:
                raise PortableFault(1, None)
            value_87 = (value_86._payload[0] if type(value_86._payload) is tuple else value_86._payload[0].get())
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = local_t2p_l238_82cc8a8f4f_77
            value_90 = value_89
            if math.isnan(value_90):
                value_90 = 0
            elif math.isinf(value_90):
                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
            else:
                value_90 = int(value_90)
            value_91 = int(value_90) & ((1 << 64) - 1)
            if value_91 < 0 or value_91 >= len(value_88.cells):
                raise PortableFault(1, None)
            value_92 = value_88.cells[value_91]
            value_92 = value_92._value if not value_92._state else value_92.get()
            value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_92, True, True)
            local_t2p_l239_4a1fc9c484_93 = value_93
            value_95 = local_t2p_l234_99f8724dff_3
            value_96 = not (value_95)
            value_97 = value_96
            if not value_96:
                value_98 = local_t2p_l235_26c22d455c_4
                value_99 = not (value_98)
                value_97 = value_99
            value_100 = value_97
            if not value_97:
                value_101 = local_t2p_l236_fe30b3e5b5_5
                value_100 = value_101
            value_102 = value_100
            if not value_100:
                value_103 = local_t2p_l233_e0ea624ee3_2
                value_104 = local_t2p_l239_4a1fc9c484_93
                value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_103, value_104, True)
                value_106 = not (value_105)
                value_102 = value_106
            if value_102:
                value_107 = local_t2p_l232_30d45adcf1_1
                value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_107, True)
                value_109 = value_108 + ""
                value_110 = "Cannot redefine property: " + value_109
                value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_110, True)
            else:
                pass
            return None
        else:
            pass
        value_112 = local_t2p_l231_a364d5672e_0
        value_113 = local_t2p_l232_30d45adcf1_1
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_112, value_113, True)
        local_t2p_l240_b2de68daa3_114 = value_114
        value_116 = local_t2p_l240_b2de68daa3_114
        value_117 = value_116 < 0.0
        value_118 = value_117
        if value_117:
            value_119 = local_t2p_l231_a364d5672e_0
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_121 = (value_120._fields[9].get() if value_120._addressed & (1 << 9) else value_120._fields[9])
            value_122 = not (value_121)
            value_118 = value_122
        if value_118:
            value_123 = local_t2p_l232_30d45adcf1_1
            value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_123, True)
            value_125 = value_124 + ", object is not extensible"
            value_126 = "Cannot add property " + value_125
            value_127 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_126, True)
            return None
        else:
            pass
        value_128 = local_t2p_l232_30d45adcf1_1
        value_129 = local_t2p_l233_e0ea624ee3_2
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_132 = local_t2p_l234_99f8724dff_3
        value_133 = local_t2p_l235_26c22d455c_4
        value_134 = local_t2p_l236_fe30b3e5b5_5
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_128, value_129, value_130, value_131, False, value_132, value_133, value_134, "")
        local_t2p_l241_ea025e53d8_135 = _Cell(value_135)
        value_137 = local_t2p_l241_ea025e53d8_135
        value_138 = value_137
        local_t2p_l242_b6edf2537f_138 = value_138
        value_140 = local_t2p_l240_b2de68daa3_114
        value_141 = value_140 >= 0.0
        if value_141:
            value_142 = None
            try:
                value_144 = local_t2p_l231_a364d5672e_0
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144._value if not value_144._state else value_144.get()
                value_146 = (value_145._fields[3].get() if value_145._addressed & (1 << 3) else value_145._fields[3])
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146._value if not value_146._state else value_146.get()
                value_143 = value_147
            except PortableFault as value_148:
                value_142 = value_148
                value_143 = None
            value_149 = local_t2p_l240_b2de68daa3_114
            value_150 = value_149
            if math.isnan(value_150):
                value_150 = 0
            elif math.isinf(value_150):
                value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
            else:
                value_150 = int(value_150)
            value_151 = int(value_150) & ((1 << 64) - 1)
            value_152 = local_t2p_l242_b6edf2537f_138
            if value_142 is not None:
                raise value_142
            if value_151 < 0 or value_151 >= len(value_143.cells):
                raise PortableFault(1, None)
            value_143.cells[value_151].value = value_152
        else:
            value_153 = local_t2p_l231_a364d5672e_0
            if value_153 is None:
                raise PortableFault(1, None)
            value_154 = value_153._value if not value_153._state else value_153.get()
            value_155 = (value_154._fields[3].get() if value_154._addressed & (1 << 3) else value_154._fields[3])
            if value_155 is None:
                raise PortableFault(1, None)
            value_156 = value_155._value if not value_155._state else value_155.get()
            value_157 = local_t2p_l242_b6edf2537f_138
            value_158 = value_156.capacity
            try:
                value_156.cells.append(_Cell(value_157))
                value_159 = len(value_156.cells)
                value_156.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                if value_156.capacity != value_158:
                    value_156.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c = False
def fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c"
    if not _by_value:
        local_t2p_l294_45012bf809_0 = local_t2p_l294_45012bf809_0._value if not local_t2p_l294_45012bf809_0._state else local_t2p_l294_45012bf809_0.get()
        local_t2p_l295_2000fa4f39_1 = local_t2p_l295_2000fa4f39_1._value if not local_t2p_l295_2000fa4f39_1._state else local_t2p_l295_2000fa4f39_1.get()
    global _linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c = True
    try:
        value_3 = local_t2p_l294_45012bf809_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l294_45012bf809_0
            value_7 = local_t2p_l295_2000fa4f39_1
            value_8 = value_7
            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
            value_10 = local_t2p_l294_45012bf809_0
            value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_6, value_9, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l294_45012bf809_0
        value_13 = local_t2p_l295_2000fa4f39_1
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587 = False
def fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587"
    if not _by_value:
        local_t2p_l348_5ae7dcd2e8_0 = local_t2p_l348_5ae7dcd2e8_0._value if not local_t2p_l348_5ae7dcd2e8_0._state else local_t2p_l348_5ae7dcd2e8_0.get()
        local_t2p_l349_5e2d6d5316_1 = local_t2p_l349_5e2d6d5316_1._value if not local_t2p_l349_5e2d6d5316_1._state else local_t2p_l349_5e2d6d5316_1.get()
    global _linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587 = True
    try:
        value_3 = local_t2p_l349_5e2d6d5316_1
        value_4 = value_3.tag
        value_5 = value_4 != 4
        if value_5:
            value_6 = -(2.0)
            return value_6
        else:
            pass
        value_7 = local_t2p_l349_5e2d6d5316_1
        if value_7.tag != 4:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_8, True)
        local_t2p_l350_8dda48208b_9 = value_9
        value_11 = local_t2p_l350_8dda48208b_9
        value_12 = value_11 >= 0.0
        if value_12:
            value_13 = local_t2p_l350_8dda48208b_9
            value_14 = local_t2p_l348_5ae7dcd2e8_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
            value_17 = value_13 < value_16
            if value_17:
                value_19 = local_t2p_l350_8dda48208b_9
                value_18 = value_19
            else:
                value_20 = -(1.0)
                value_18 = value_20
            return value_18
        else:
            pass
        value_21 = local_t2p_l349_5e2d6d5316_1
        if value_21.tag != 4:
            raise PortableFault(1, None)
        value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
        value_23 = value_22.encode('utf-16-le')
        def value_24(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_25 = value_24(value_23)
        local_t2p_l351_b2d5fd1391_25 = _Cell(value_25)
        value_27 = local_t2p_l351_b2d5fd1391_25
        value_28 = value_27
        local_t2p_l352_a99d0414e6_28 = value_28
        value_30 = local_t2p_l352_a99d0414e6_28
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = len(value_31.cells)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = float(value_33)
        value_35 = value_34 == 0.0
        if value_35:
            value_36 = 0.0
        else:
            value_37 = local_t2p_l352_a99d0414e6_28
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = 0.0
            if math.isnan(value_39):
                value_39 = 0
            elif math.isinf(value_39):
                value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
            else:
                value_39 = int(value_39)
            value_40 = int(value_39) & ((1 << 64) - 1)
            if value_40 < 0 or value_40 >= len(value_38.cells):
                raise PortableFault(1, None)
            value_41 = value_38.cells[value_40]
            value_41 = value_41._value if not value_41._state else value_41.get()
            value_36 = value_41
        local_t2p_l353_e7ab0aad91_41 = value_36
        value_43 = local_t2p_l353_e7ab0aad91_41
        value_44 = value_43 < 48.0
        value_45 = value_44
        if not value_44:
            value_46 = local_t2p_l353_e7ab0aad91_41
            value_47 = value_46 > 57.0
            value_45 = value_47
        value_48 = value_45
        if value_45:
            value_49 = local_t2p_l353_e7ab0aad91_41
            value_50 = value_49 != 45.0
            value_48 = value_50
        value_51 = value_48
        if value_48:
            value_52 = local_t2p_l353_e7ab0aad91_41
            value_53 = value_52 != 73.0
            value_51 = value_53
        value_54 = value_51
        if value_51:
            value_55 = local_t2p_l353_e7ab0aad91_41
            value_56 = value_55 != 78.0
            value_54 = value_56
        if value_54:
            value_57 = -(2.0)
            return value_57
        else:
            pass
        value_58 = local_t2p_l349_5e2d6d5316_1
        if value_58.tag != 4:
            raise PortableFault(1, None)
        value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
        value_60 = value_59 == "-0"
        value_61 = value_60
        if not value_60:
            value_62 = local_t2p_l349_5e2d6d5316_1
            value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_62, True)
            value_64 = value_63
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
            value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_65, True)
            value_67 = local_t2p_l349_5e2d6d5316_1
            if value_67.tag != 4:
                raise PortableFault(1, None)
            value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
            value_69 = value_66 == value_68
            value_61 = value_69
        if value_61:
            value_71 = -(1.0)
            value_70 = value_71
        else:
            value_72 = -(2.0)
            value_70 = value_72
        return value_70
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514 = False
def fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514(state, local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1, local_t2p_l409_9f61996219_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514"
    if not _by_value:
        local_t2p_l407_abe4c55afc_0 = local_t2p_l407_abe4c55afc_0._value if not local_t2p_l407_abe4c55afc_0._state else local_t2p_l407_abe4c55afc_0.get()
        local_t2p_l408_0278637f05_1 = local_t2p_l408_0278637f05_1._value if not local_t2p_l408_0278637f05_1._state else local_t2p_l408_0278637f05_1.get()
        local_t2p_l409_9f61996219_2 = local_t2p_l409_9f61996219_2._value if not local_t2p_l409_9f61996219_2._state else local_t2p_l409_9f61996219_2.get()
    global _linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514, unit_232313f05355, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514 = True
    try:
        value_4 = local_t2p_l407_abe4c55afc_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = _storage._copy_f170232bf178d6(value_6, False)
        local_t2p_l410_988862de5b_7 = value_7
        value_9 = local_t2p_l410_988862de5b_7
        value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
        value_11 = value_10 != 3
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing array storage", True)
            return None
        else:
            pass
        value_13 = local_t2p_l408_0278637f05_1
        value_14 = local_t2p_l410_988862de5b_7
        if value_14.tag != 3:
            raise PortableFault(1, None)
        value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_13 < value_19
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l410_988862de5b_7
            if value_22.tag != 3:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[1] if type(value_22._payload) is tuple else value_22._payload[1].get())
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = local_t2p_l408_0278637f05_1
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
            value_21 = value_28
        local_t2p_l411_d1da75cbbd_28 = value_21
        value_30 = local_t2p_l407_abe4c55afc_0
        value_31 = local_t2p_l408_0278637f05_1
        local_t2p_l412_d6f2a82f83_31 = value_31
        value_33 = local_t2p_l412_d6f2a82f83_31
        value_34 = value_33 == 0.0
        if value_34:
            value_35 = "0"
        else:
            value_36 = local_t2p_l412_d6f2a82f83_31
            value_37 = _t2p_float_text(value_36, 64, "Decimal")
            value_35 = value_37
        value_38 = value_35
        value_39 = "" + value_38
        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_30, value_39, True)
        local_t2p_l413_db0194291d_40 = value_40
        value_42 = local_t2p_l411_d1da75cbbd_28
        value_43 = value_42
        if value_42:
            value_44 = local_t2p_l410_988862de5b_7
            if value_44.tag != 3:
                raise PortableFault(1, None)
            value_45 = (value_44._payload[2] if type(value_44._payload) is tuple else value_44._payload[2].get())
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
            value_43 = value_47
        value_48 = value_43
        if not value_43:
            value_49 = local_t2p_l413_db0194291d_40
            value_50 = value_49 >= 0.0
            value_51 = value_50
            if value_50:
                value_52 = local_t2p_l407_abe4c55afc_0
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = local_t2p_l413_db0194291d_40
                value_57 = value_56
                if math.isnan(value_57):
                    value_57 = 0
                elif math.isinf(value_57):
                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                else:
                    value_57 = int(value_57)
                value_58 = int(value_57) & ((1 << 64) - 1)
                if value_58 < 0 or value_58 >= len(value_55.cells):
                    raise PortableFault(1, None)
                value_59 = value_55.cells[value_58]
                value_59 = value_59._value if not value_59._state else value_59.get()
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                value_62 = not (value_61)
                value_51 = value_62
            value_48 = value_51
        if value_48:
            value_63 = local_t2p_l408_0278637f05_1
            local_t2p_l414_2e85eb511f_63 = value_63
            value_65 = local_t2p_l414_2e85eb511f_63
            value_66 = value_65 == 0.0
            if value_66:
                value_67 = "0"
            else:
                value_68 = local_t2p_l414_2e85eb511f_63
                value_69 = _t2p_float_text(value_68, 64, "Decimal")
                value_67 = value_69
            value_70 = value_67
            value_71 = value_70 + ""
            value_72 = "Cannot redefine property: " + value_71
            value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_72, True)
            return None
        else:
            pass
        value_74 = local_t2p_l408_0278637f05_1
        value_75 = local_t2p_l410_988862de5b_7
        if value_75.tag != 3:
            raise PortableFault(1, None)
        value_76 = (value_75._payload[2] if type(value_75._payload) is tuple else value_75._payload[2].get())
        if value_76 is None:
            raise PortableFault(1, None)
        value_77 = value_76._value if not value_76._state else value_76.get()
        value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
        value_79 = value_74 >= value_78
        value_80 = value_79
        if value_79:
            value_81 = local_t2p_l410_988862de5b_7
            if value_81.tag != 3:
                raise PortableFault(1, None)
            value_82 = (value_81._payload[2] if type(value_81._payload) is tuple else value_81._payload[2].get())
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
            value_85 = not (value_84)
            value_80 = value_85
        if value_80:
            value_86 = local_t2p_l408_0278637f05_1
            local_t2p_l415_301f0c8f2d_86 = value_86
            value_88 = local_t2p_l415_301f0c8f2d_86
            value_89 = value_88 == 0.0
            if value_89:
                value_90 = "0"
            else:
                value_91 = local_t2p_l415_301f0c8f2d_86
                value_92 = _t2p_float_text(value_91, 64, "Decimal")
                value_90 = value_92
            value_93 = value_90
            value_94 = value_93 + ", object is not extensible"
            value_95 = "Cannot define property " + value_94
            value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_95, True)
            return None
        else:
            pass
        value_97 = local_t2p_l411_d1da75cbbd_28
        value_98 = not (value_97)
        value_99 = value_98
        if value_98:
            value_100 = local_t2p_l413_db0194291d_40
            value_101 = value_100 < 0.0
            value_99 = value_101
        value_102 = value_99
        if value_99:
            value_103 = local_t2p_l407_abe4c55afc_0
            if value_103 is None:
                raise PortableFault(1, None)
            value_104 = value_103._value if not value_103._state else value_103.get()
            value_105 = (value_104._fields[9].get() if value_104._addressed & (1 << 9) else value_104._fields[9])
            value_106 = not (value_105)
            value_102 = value_106
        if value_102:
            value_107 = local_t2p_l408_0278637f05_1
            local_t2p_l416_80449e707c_107 = value_107
            value_109 = local_t2p_l416_80449e707c_107
            value_110 = value_109 == 0.0
            if value_110:
                value_111 = "0"
            else:
                value_112 = local_t2p_l416_80449e707c_107
                value_113 = _t2p_float_text(value_112, 64, "Decimal")
                value_111 = value_113
            value_114 = value_111
            value_115 = value_114 + ", object is not extensible"
            value_116 = "Cannot define property " + value_115
            value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_116, True)
            return None
        else:
            pass
        value_118 = local_t2p_l413_db0194291d_40
        value_119 = value_118 >= 0.0
        if value_119:
            value_120 = None
            try:
                value_122 = local_t2p_l407_abe4c55afc_0
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122._value if not value_122._state else value_122.get()
                value_124 = (value_123._fields[3].get() if value_123._addressed & (1 << 3) else value_123._fields[3])
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_121 = value_125
            except PortableFault as value_126:
                value_120 = value_126
                value_121 = None
            value_127 = local_t2p_l413_db0194291d_40
            value_128 = value_127
            if math.isnan(value_128):
                value_128 = 0
            elif math.isinf(value_128):
                value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
            else:
                value_128 = int(value_128)
            value_129 = int(value_128) & ((1 << 64) - 1)
            value_130 = local_t2p_l408_0278637f05_1
            local_t2p_l417_d86c330bbb_130 = value_130
            value_132 = local_t2p_l417_d86c330bbb_130
            value_133 = value_132 == 0.0
            if value_133:
                value_134 = "0"
            else:
                value_135 = local_t2p_l417_d86c330bbb_130
                value_136 = _t2p_float_text(value_135, 64, "Decimal")
                value_134 = value_136
            value_137 = value_134
            value_138 = "" + value_137
            value_139 = value_138
            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
            value_141 = local_t2p_l409_9f61996219_2
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_140, value_141, value_142, value_143, False, True, True, True, "")
            local_t2p_l418_86f5d81ddc_144 = _Cell(value_144)
            value_146 = local_t2p_l418_86f5d81ddc_144
            value_147 = value_146
            if value_120 is not None:
                raise value_120
            if value_129 < 0 or value_129 >= len(value_121.cells):
                raise PortableFault(1, None)
            value_121.cells[value_129].value = value_147
        else:
            value_148 = local_t2p_l408_0278637f05_1
            value_149 = local_t2p_l410_988862de5b_7
            if value_149.tag != 3:
                raise PortableFault(1, None)
            value_150 = (value_149._payload[0] if type(value_149._payload) is tuple else value_149._payload[0].get())
            if value_150 is None:
                raise PortableFault(1, None)
            value_151 = value_150._value if not value_150._state else value_150.get()
            value_152 = len(value_151.cells)
            value_153 = int(value_152) & ((1 << 64) - 1)
            value_154 = float(value_153)
            value_155 = value_148 < value_154
            if value_155:
                value_156 = None
                try:
                    value_158 = local_t2p_l410_988862de5b_7
                    if value_158.tag != 3:
                        raise PortableFault(1, None)
                    value_159 = (value_158._payload[0] if type(value_158._payload) is tuple else value_158._payload[0].get())
                    if value_159 is None:
                        raise PortableFault(1, None)
                    value_160 = value_159._value if not value_159._state else value_159.get()
                    value_157 = value_160
                except PortableFault as value_161:
                    value_156 = value_161
                    value_157 = None
                value_162 = local_t2p_l408_0278637f05_1
                value_163 = value_162
                if math.isnan(value_163):
                    value_163 = 0
                elif math.isinf(value_163):
                    value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                else:
                    value_163 = int(value_163)
                value_164 = int(value_163) & ((1 << 64) - 1)
                value_165 = local_t2p_l409_9f61996219_2
                if value_156 is not None:
                    raise value_156
                if value_164 < 0 or value_164 >= len(value_157.cells):
                    raise PortableFault(1, None)
                value_157.cells[value_164].value = value_165
                value_166 = None
                try:
                    value_168 = local_t2p_l410_988862de5b_7
                    if value_168.tag != 3:
                        raise PortableFault(1, None)
                    value_169 = (value_168._payload[1] if type(value_168._payload) is tuple else value_168._payload[1].get())
                    if value_169 is None:
                        raise PortableFault(1, None)
                    value_170 = value_169._value if not value_169._state else value_169.get()
                    value_167 = value_170
                except PortableFault as value_171:
                    value_166 = value_171
                    value_167 = None
                value_172 = local_t2p_l408_0278637f05_1
                value_173 = value_172
                if math.isnan(value_173):
                    value_173 = 0
                elif math.isinf(value_173):
                    value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                else:
                    value_173 = int(value_173)
                value_174 = int(value_173) & ((1 << 64) - 1)
                if value_166 is not None:
                    raise value_166
                if value_174 < 0 or value_174 >= len(value_167.cells):
                    raise PortableFault(1, None)
                value_167.cells[value_174].value = True
            else:
                value_175 = local_t2p_l408_0278637f05_1
                value_176 = local_t2p_l410_988862de5b_7
                if value_176.tag != 3:
                    raise PortableFault(1, None)
                value_177 = (value_176._payload[0] if type(value_176._payload) is tuple else value_176._payload[0].get())
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177._value if not value_177._state else value_177.get()
                value_179 = len(value_178.cells)
                value_180 = int(value_179) & ((1 << 64) - 1)
                value_181 = float(value_180)
                value_182 = value_175 == value_181
                if value_182:
                    value_183 = local_t2p_l410_988862de5b_7
                    if value_183.tag != 3:
                        raise PortableFault(1, None)
                    value_184 = (value_183._payload[0] if type(value_183._payload) is tuple else value_183._payload[0].get())
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184._value if not value_184._state else value_184.get()
                    value_186 = local_t2p_l409_9f61996219_2
                    value_187 = value_185.capacity
                    try:
                        value_185.cells.append(_Cell(value_186))
                        value_188 = len(value_185.cells)
                        value_185.capacity = value_187 if value_188 <= value_187 else max(value_188, max(1, value_187 * 2))
                        if value_185.capacity != value_187:
                            value_185.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_189 = local_t2p_l410_988862de5b_7
                    if value_189.tag != 3:
                        raise PortableFault(1, None)
                    value_190 = (value_189._payload[1] if type(value_189._payload) is tuple else value_189._payload[1].get())
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = value_191.capacity
                    try:
                        value_191.cells.append(_Cell(True))
                        value_193 = len(value_191.cells)
                        value_191.capacity = value_192 if value_193 <= value_192 else max(value_193, max(1, value_192 * 2))
                        if value_191.capacity != value_192:
                            value_191.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_194 = local_t2p_l407_abe4c55afc_0
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = (value_195._fields[3].get() if value_195._addressed & (1 << 3) else value_195._fields[3])
                    if value_196 is None:
                        raise PortableFault(1, None)
                    value_197 = value_196._value if not value_196._state else value_196.get()
                    value_198 = local_t2p_l408_0278637f05_1
                    local_t2p_l419_2e543eb58d_198 = value_198
                    value_200 = local_t2p_l419_2e543eb58d_198
                    value_201 = value_200 == 0.0
                    if value_201:
                        value_202 = "0"
                    else:
                        value_203 = local_t2p_l419_2e543eb58d_198
                        value_204 = _t2p_float_text(value_203, 64, "Decimal")
                        value_202 = value_204
                    value_205 = value_202
                    value_206 = "" + value_205
                    value_207 = value_206
                    value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                    value_209 = local_t2p_l409_9f61996219_2
                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_208, value_209, value_210, value_211, False, True, True, True, "")
                    local_t2p_l420_2323411c5e_212 = _Cell(value_212)
                    value_214 = local_t2p_l420_2323411c5e_212
                    value_215 = value_214
                    value_216 = value_197.capacity
                    try:
                        value_197.cells.append(_Cell(value_215))
                        value_217 = len(value_197.cells)
                        value_197.capacity = value_216 if value_217 <= value_216 else max(value_217, max(1, value_216 * 2))
                        if value_197.capacity != value_216:
                            value_197.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
        value_218 = local_t2p_l408_0278637f05_1
        value_219 = local_t2p_l410_988862de5b_7
        if value_219.tag != 3:
            raise PortableFault(1, None)
        value_220 = (value_219._payload[2] if type(value_219._payload) is tuple else value_219._payload[2].get())
        if value_220 is None:
            raise PortableFault(1, None)
        value_221 = value_220._value if not value_220._state else value_220.get()
        value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
        value_223 = value_218 > value_222
        if value_223:
            value_224 = None
            try:
                value_226 = local_t2p_l410_988862de5b_7
                if value_226.tag != 3:
                    raise PortableFault(1, None)
                value_227 = (value_226._payload[2] if type(value_226._payload) is tuple else value_226._payload[2].get())
                if value_227 is None:
                    raise PortableFault(1, None)
                value_228 = value_227._value if not value_227._state else value_227.get()
                value_225 = value_228
            except PortableFault as value_229:
                value_224 = value_229
                value_225 = None
            if value_224 is not None:
                raise value_224
            value_225._cell(1).value = False
        else:
            pass
        value_230 = local_t2p_l408_0278637f05_1
        value_231 = local_t2p_l410_988862de5b_7
        if value_231.tag != 3:
            raise PortableFault(1, None)
        value_232 = (value_231._payload[2] if type(value_231._payload) is tuple else value_231._payload[2].get())
        if value_232 is None:
            raise PortableFault(1, None)
        value_233 = value_232._value if not value_232._state else value_232.get()
        value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
        value_235 = value_230 >= value_234
        if value_235:
            value_236 = None
            try:
                value_238 = local_t2p_l410_988862de5b_7
                if value_238.tag != 3:
                    raise PortableFault(1, None)
                value_239 = (value_238._payload[2] if type(value_238._payload) is tuple else value_238._payload[2].get())
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239._value if not value_239._state else value_239.get()
                value_237 = value_240
            except PortableFault as value_241:
                value_236 = value_241
                value_237 = None
            value_242 = local_t2p_l408_0278637f05_1
            value_243 = value_242 + 1.0
            if value_236 is not None:
                raise value_236
            value_237._cell(0).value = value_243
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1 = False
def fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, local_t2p_l671_de96e09137_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1"
    if not _by_value:
        local_t2p_l671_de96e09137_0 = local_t2p_l671_de96e09137_0._value if not local_t2p_l671_de96e09137_0._state else local_t2p_l671_de96e09137_0.get()
    global _linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1 = True
    try:
        value_2 = local_t2p_l671_de96e09137_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        value_5 = value_4
        if not value_4:
            value_6 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c
            value_6 = value_6._value if not value_6._state else value_6.get()
            value_7 = local_t2p_l671_de96e09137_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if not isinstance(value_6, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
            value_9 = id(value_8) in value_6.entries
            value_10 = not (value_9)
            value_5 = value_10
        if value_5:
            return None
        else:
            pass
        value_11 = local_t2p_l671_de96e09137_0
        if value_11.tag != 7:
            raise PortableFault(1, None)
        value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
        value_15 = _storage._copy_f170232bf178d6(value_14, False)
        local_t2p_l672_cebd02ed0f_15 = value_15
        value_17 = local_t2p_l672_cebd02ed0f_15
        value_18 = _storage._read_tag_f170232bf178d6(value_17, None)
        value_19 = value_18 == 11
        if value_19:
            value_20 = local_t2p_l672_cebd02ed0f_15
            if value_20.tag != 11:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[2] if type(value_20._payload) is tuple else value_20._payload[2].get())
            value_22 = value_21.tag
            value_23 = value_22 == 7
            if value_23:
                value_25 = local_t2p_l672_cebd02ed0f_15
                if value_25.tag != 11:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[2] if type(value_25._payload) is tuple else value_25._payload[2].get())
                value_24 = value_26
            else:
                value_27 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_27, True)
                value_24 = value_28
            local_t2p_l673_c96414d41c_28 = value_24
            value_30 = local_t2p_l671_de96e09137_0
            if value_30.tag != 7:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_31, True)
            value_33 = local_t2p_l673_c96414d41c_28
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_32, value_33, True)
            value_35 = not (value_34)
            if value_35:
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: changed source superclass needs its dynamic constructor selection protocol", True)
            else:
                pass
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95 = False
def fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95(state, local_t2p_l674_d1ce2788bf_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95"
    if not _by_value:
        local_t2p_l674_d1ce2788bf_0 = local_t2p_l674_d1ce2788bf_0._value if not local_t2p_l674_d1ce2788bf_0._state else local_t2p_l674_d1ce2788bf_0.get()
    global _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95, unit_232313f05355, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95 = True
    try:
        value_2 = local_t2p_l674_d1ce2788bf_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l674_d1ce2788bf_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
            value_11 = value_10 != 1
            value_5 = value_11
        if value_5:
            value_12 = local_t2p_l674_d1ce2788bf_0
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_13, "prototype", True)
            local_t2p_l675_4094721b58_14 = value_14
            value_16 = local_t2p_l675_4094721b58_14
            value_17 = value_16 >= 0.0
            if value_17:
                value_18 = local_t2p_l674_d1ce2788bf_0
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l675_4094721b58_14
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
                local_t2p_l676_0cbaeab165_26 = value_26
                value_28 = local_t2p_l676_0cbaeab165_26
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                value_31 = not (value_30)
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l676_0cbaeab165_26
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[7].get() if value_34._addressed & (1 << 7) else value_34._fields[7])
                    value_36 = not (value_35)
                    value_32 = value_36
                value_37 = value_32
                if value_32:
                    value_38 = local_t2p_l676_0cbaeab165_26
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                    value_41 = not (value_40)
                    value_37 = value_41
                value_42 = value_37
                if value_37:
                    value_43 = local_t2p_l676_0cbaeab165_26
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = (value_44._fields[8].get() if value_44._addressed & (1 << 8) else value_44._fields[8])
                    value_46 = value_45 == ""
                    value_42 = value_46
                value_47 = value_42
                if value_42:
                    value_48 = local_t2p_l676_0cbaeab165_26
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                    value_51 = value_50.tag
                    value_52 = value_51 == 7
                    value_47 = value_52
                if value_47:
                    return None
                else:
                    pass
            else:
                pass
        else:
            pass
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: derived construction needs an immutable own newTarget prototype until delayed allocation is admitted", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7 = False
def fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7(state, local_t2p_l837_b176fe1916_0, local_t2p_l838_d87e7a1018_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7"
    if not _by_value:
        local_t2p_l837_b176fe1916_0 = local_t2p_l837_b176fe1916_0._value if not local_t2p_l837_b176fe1916_0._state else local_t2p_l837_b176fe1916_0.get()
        local_t2p_l838_d87e7a1018_1 = local_t2p_l838_d87e7a1018_1._value if not local_t2p_l838_d87e7a1018_1._state else local_t2p_l838_d87e7a1018_1.get()
    global _linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7 = True
    try:
        value_3 = local_t2p_l837_b176fe1916_0
        value_4 = local_t2p_l838_d87e7a1018_1
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = _Vector([], 0)
        local_t2p_l839_a396722b54_6 = _Cell(value_6)
        value_8 = local_t2p_l839_a396722b54_6
        value_9 = value_8
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_installStackSlot_108324___297dc06d33(state, value_3, False, value_4, value_5, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb = False
def fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, local_t2p_l851_e0ba5d4a20_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb"
    if not _by_value:
        local_t2p_l851_e0ba5d4a20_0 = local_t2p_l851_e0ba5d4a20_0._value if not local_t2p_l851_e0ba5d4a20_0._state else local_t2p_l851_e0ba5d4a20_0.get()
    global _linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb, unit_4d89f1d7a209, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb = True
    try:
        value_2 = local_t2p_l851_e0ba5d4a20_0
        def value_3():
            def invoke(argument0, argument1):
                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1), (state, ))
        value_4 = value_3()
        value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, value_2, value_4, value_5, True)
        local_t2p_l852_424eb2d74c_6 = value_6
        value_8 = local_t2p_l852_424eb2d74c_6
        value_9 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "prototype", True)
        local_t2p_l853_a16b08583d_9 = value_9
        value_11 = local_t2p_l853_a16b08583d_9
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = local_t2p_l853_a16b08583d_9
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = local_t2p_l851_e0ba5d4a20_0
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, "name", value_18, False, True, True, True)
            value_20 = local_t2p_l853_a16b08583d_9
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = ""
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
            value_24 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, "message", value_23, False, True, True, True)
        else:
            pass
        value_25 = local_t2p_l852_424eb2d74c_6
        value_26 = value_25.tag
        value_27 = value_26 == 7
        if value_27:
            value_28 = local_t2p_l852_424eb2d74c_6
            if value_28.tag != 7:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            value_30 = local_t2p_l851_e0ba5d4a20_0
            value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_29, value_30, True)
        else:
            pass
        value_32 = local_t2p_l852_424eb2d74c_6
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07 = False
def fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07(state, local_t2p_l854_15d1a88b43_0, local_t2p_l855_9448e4b991_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07"
    if not _by_value:
        local_t2p_l854_15d1a88b43_0 = local_t2p_l854_15d1a88b43_0._value if not local_t2p_l854_15d1a88b43_0._state else local_t2p_l854_15d1a88b43_0.get()
        local_t2p_l855_9448e4b991_1 = local_t2p_l855_9448e4b991_1._value if not local_t2p_l855_9448e4b991_1._state else local_t2p_l855_9448e4b991_1.get()
    global _linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07 = True
    try:
        value_3 = local_t2p_l854_15d1a88b43_0
        value_4 = local_t2p_l855_9448e4b991_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 2.0, True)
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_6], 1)
        local_t2p_l856_5b0935ece8_7 = _Cell(value_7)
        value_9 = local_t2p_l856_5b0935ece8_7
        value_10 = value_9
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, value_3, value_10, True)
        value_12 = local_t2p_l854_15d1a88b43_0
        value_13 = value_12.tag
        value_14 = value_13 == 7
        if value_14:
            value_15 = local_t2p_l854_15d1a88b43_0
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = local_t2p_l855_9448e4b991_1
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
            value_19 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_16, "error", value_18, False, True, True, True)
            value_20 = local_t2p_l854_15d1a88b43_0
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = local_t2p_l855_9448e4b991_1
            value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 1.0, True)
            value_24 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, "suppressed", value_23, False, True, True, True)
        else:
            pass
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de = False
def fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, local_t2p_l887_cde8f3ad78_0, local_t2p_l888_2e85d73c00_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de"
    global _linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de = True
    try:
        while True:
            value_3 = True
            if not value_3:
                break
            try:
                value_4 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_5 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_4, value_5, True)
                if value_6:
                    return True
                else:
                    pass
                value_7 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_8 = value_7.tag
                value_9 = value_8 == 1
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_10 = value_13
                if value_10:
                    value_14 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_15 = value_14.tag
                    value_16 = value_15 == 1
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                        value_19 = value_18.tag
                        value_20 = value_19 == 0
                        value_17 = value_20
                    return value_17
                else:
                    pass
                value_21 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                value_22 = value_21.tag
                value_23 = value_22 == 1
                value_24 = value_23
                if not value_23:
                    value_25 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_26 = value_25.tag
                    value_27 = value_26 == 0
                    value_24 = value_27
                if value_24:
                    return False
                else:
                    pass
                value_28 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_29 = value_28.tag
                value_30 = value_29 == 2
                if value_30:
                    value_31 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    if value_31.tag != 2:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                    if value_32:
                        value_33 = 1.0
                    else:
                        value_33 = 0.0
                    value_34 = value_33
                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                    local_t2p_l887_cde8f3ad78_0._value = value_35
                    local_t2p_l887_cde8f3ad78_0._state = 0
                    raise _Continue()
                else:
                    pass
                value_36 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                value_37 = value_36.tag
                value_38 = value_37 == 2
                if value_38:
                    value_39 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    if value_39.tag != 2:
                        raise PortableFault(1, None)
                    value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                    if value_40:
                        value_41 = 1.0
                    else:
                        value_41 = 0.0
                    value_42 = value_41
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                    local_t2p_l888_2e85d73c00_1._value = value_43
                    local_t2p_l888_2e85d73c00_1._state = 0
                    raise _Continue()
                else:
                    pass
                value_44 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_45 = value_44.tag
                value_46 = value_45 == 3
                value_47 = value_46
                if value_46:
                    value_48 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_49 = value_48.tag
                    value_50 = value_49 == 4
                    value_47 = value_50
                if value_47:
                    value_51 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_51, True)
                    value_53 = value_52
                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                    local_t2p_l888_2e85d73c00_1._value = value_54
                    local_t2p_l888_2e85d73c00_1._state = 0
                    raise _Continue()
                else:
                    pass
                value_55 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_56 = value_55.tag
                value_57 = value_56 == 4
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_60 = value_59.tag
                    value_61 = value_60 == 3
                    value_58 = value_61
                if value_58:
                    value_62 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_62, True)
                    value_64 = value_63
                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                    local_t2p_l887_cde8f3ad78_0._value = value_65
                    local_t2p_l887_cde8f3ad78_0._state = 0
                    raise _Continue()
                else:
                    pass
                value_66 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_67 = value_66.tag
                value_68 = value_67 == 8
                value_69 = value_68
                if not value_68:
                    value_70 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_71 = value_70.tag
                    value_72 = value_71 == 8
                    value_69 = value_72
                if value_69:
                    value_73 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    value_74 = value_73.tag
                    value_75 = value_74 == 7
                    value_76 = value_75
                    if not value_75:
                        value_77 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                        value_78 = value_77.tag
                        value_79 = value_78 == 7
                        value_76 = value_79
                    if value_76:
                        value_80 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                        value_81 = value_80.tag
                        value_82 = value_81 == 7
                        if value_82:
                            value_83 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                            value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_83, "default", True)
                            local_t2p_l887_cde8f3ad78_0._value = value_84
                            local_t2p_l887_cde8f3ad78_0._state = 0
                        else:
                            value_85 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                            value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_85, "default", True)
                            local_t2p_l888_2e85d73c00_1._value = value_86
                            local_t2p_l888_2e85d73c00_1._state = 0
                        raise _Continue()
                    else:
                        pass
                    value_87 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    value_88 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_89 = unit_232313f05355.fn_t2p_rt_core_ts_bigintCompareValues_14377_4e266209cf(state, value_87, value_88, True)
                    value_90 = value_89 == 0.0
                    return value_90
                else:
                    pass
                value_91 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                value_92 = value_91.tag
                value_93 = value_92 == 7
                value_94 = value_93
                if value_93:
                    value_95 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_96 = value_95.tag
                    value_97 = value_96 != 7
                    value_94 = value_97
                if value_94:
                    value_98 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_98, "default", True)
                    local_t2p_l887_cde8f3ad78_0._value = value_99
                    local_t2p_l887_cde8f3ad78_0._state = 0
                    raise _Continue()
                else:
                    pass
                value_100 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                value_101 = value_100.tag
                value_102 = value_101 == 7
                value_103 = value_102
                if value_102:
                    value_104 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
                    value_105 = value_104.tag
                    value_106 = value_105 != 7
                    value_103 = value_106
                if value_103:
                    value_107 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
                    value_108 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_107, "default", True)
                    local_t2p_l888_2e85d73c00_1._value = value_108
                    local_t2p_l888_2e85d73c00_1._state = 0
                    raise _Continue()
                else:
                    pass
                return False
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

_linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27 = False
def fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27(state, local_t2p_l962_0bd80b9ec5_0, local_t2p_l963_56f6105e34_1, local_t2p_l964_7a71a6f838_2, local_t2p_l965_1be1a4cd78_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27"
    if not _by_value:
        local_t2p_l962_0bd80b9ec5_0 = local_t2p_l962_0bd80b9ec5_0._value if not local_t2p_l962_0bd80b9ec5_0._state else local_t2p_l962_0bd80b9ec5_0.get()
        local_t2p_l963_56f6105e34_1 = local_t2p_l963_56f6105e34_1._value if not local_t2p_l963_56f6105e34_1._state else local_t2p_l963_56f6105e34_1.get()
        local_t2p_l964_7a71a6f838_2 = local_t2p_l964_7a71a6f838_2._value if not local_t2p_l964_7a71a6f838_2._state else local_t2p_l964_7a71a6f838_2.get()
        local_t2p_l965_1be1a4cd78_3 = local_t2p_l965_1be1a4cd78_3._value if not local_t2p_l965_1be1a4cd78_3._state else local_t2p_l965_1be1a4cd78_3.get()
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_12_3129c41c27 = True
    try:
        value_5 = local_t2p_l962_0bd80b9ec5_0
        value_6 = local_t2p_l963_56f6105e34_1
        value_7 = local_t2p_l964_7a71a6f838_2
        value_8 = local_t2p_l965_1be1a4cd78_3
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694(state, value_5, value_6, value_7, value_8, True, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, local_t2p_l1020_1030a3f7bd_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb"
    if not _by_value:
        local_t2p_l1020_1030a3f7bd_0 = local_t2p_l1020_1030a3f7bd_0._value if not local_t2p_l1020_1030a3f7bd_0._state else local_t2p_l1020_1030a3f7bd_0.get()
    try:
        value_2 = local_t2p_l1020_1030a3f7bd_0
        value_3 = value_2.tag
        local_t2p_l1021_4bcb4f8976_3 = value_3
        value_5 = local_t2p_l1021_4bcb4f8976_3
        value_6 = value_5 == 0
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l1021_4bcb4f8976_3
            value_9 = value_8 == 1
            value_7 = value_9
        if value_7:
            return False
        else:
            value_10 = local_t2p_l1021_4bcb4f8976_3
            value_11 = value_10 == 2
            if value_11:
                value_12 = local_t2p_l1020_1030a3f7bd_0
                if value_12.tag != 2:
                    raise PortableFault(1, None)
                value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
                return value_13
            else:
                value_14 = local_t2p_l1021_4bcb4f8976_3
                value_15 = value_14 == 3
                if value_15:
                    value_16 = local_t2p_l1020_1030a3f7bd_0
                    if value_16.tag != 3:
                        raise PortableFault(1, None)
                    value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                    value_18 = value_17 != 0.0
                    value_19 = value_18
                    if value_18:
                        value_20 = local_t2p_l1020_1030a3f7bd_0
                        if value_20.tag != 3:
                            raise PortableFault(1, None)
                        value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                        value_22 = local_t2p_l1020_1030a3f7bd_0
                        if value_22.tag != 3:
                            raise PortableFault(1, None)
                        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                        value_24 = value_21 == value_23
                        value_19 = value_24
                    return value_19
                else:
                    value_25 = local_t2p_l1021_4bcb4f8976_3
                    value_26 = value_25 == 5
                    if value_26:
                        return True
                    else:
                        value_27 = local_t2p_l1021_4bcb4f8976_3
                        value_28 = value_27 == 4
                        if value_28:
                            value_29 = local_t2p_l1020_1030a3f7bd_0
                            if value_29.tag != 4:
                                raise PortableFault(1, None)
                            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
                            value_31 = value_30 != ""
                            return value_31
                        else:
                            value_32 = local_t2p_l1021_4bcb4f8976_3
                            value_33 = value_32 == 8
                            if value_33:
                                def value_34():
                                    nonlocal local_t2p_l1020_1030a3f7bd_0, local_t2p_l1021_4bcb4f8976_3
                                    value_35 = local_t2p_l1020_1030a3f7bd_0
                                    if value_35.tag != 8:
                                        raise PortableFault(1, None)
                                    value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
                                    value_37 = value_36 != "0"
                                    return (value_37,)
                                _forwarded = value_34()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                def value_38():
                                    nonlocal local_t2p_l1020_1030a3f7bd_0, local_t2p_l1021_4bcb4f8976_3
                                    value_39 = local_t2p_l1021_4bcb4f8976_3
                                    value_40 = value_39 == 6
                                    value_41 = value_40
                                    if not value_40:
                                        value_42 = local_t2p_l1021_4bcb4f8976_3
                                        value_43 = value_42 == 7
                                        value_41 = value_43
                                    if value_41:
                                        return (True,)
                                    else:
                                        pass
                                _forwarded = value_38()
                                if _forwarded is not None:
                                    return _forwarded[0]
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf = False
def fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf(state, local_t2p_l1093_c475a4fb51_0, local_t2p_l1094_94c0690383_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf"
    if not _by_value:
        local_t2p_l1093_c475a4fb51_0 = local_t2p_l1093_c475a4fb51_0._value if not local_t2p_l1093_c475a4fb51_0._state else local_t2p_l1093_c475a4fb51_0.get()
        local_t2p_l1094_94c0690383_1 = local_t2p_l1094_94c0690383_1._value if not local_t2p_l1094_94c0690383_1._state else local_t2p_l1094_94c0690383_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintCompareNumber_14278_556765a4bf = True
    try:
        value_3 = local_t2p_l1094_94c0690383_1
        value_4 = local_t2p_l1094_94c0690383_1
        value_5 = value_3 != value_4
        if value_5:
            if 0.0 == 0.0:
                value_6 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_6 = 0.0 / 0.0
            return value_6
        else:
            pass
        value_7 = local_t2p_l1094_94c0690383_1
        if 0.0 == 0.0:
            value_8 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_8 = 1.0 / 0.0
        value_9 = value_7 == value_8
        if value_9:
            value_10 = -(1.0)
            return value_10
        else:
            pass
        value_11 = local_t2p_l1094_94c0690383_1
        value_12 = -(1.0)
        if 0.0 == 0.0:
            value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
        else:
            value_13 = value_12 / 0.0
        value_14 = value_11 == value_13
        if value_14:
            return 1.0
        else:
            pass
        value_15 = local_t2p_l1094_94c0690383_1
        if 1.0 == 0.0:
            value_16 = float('nan')
        else:
            try:
                value_16 = math.fmod(value_15, 1.0)
            except ValueError:
                value_16 = float('nan')
        local_t2p_l1095_baf5403672_16 = value_16
        value_18 = local_t2p_l1095_baf5403672_16
        value_19 = value_18 < 0.0
        if value_19:
            value_21 = local_t2p_l1094_94c0690383_1
            value_22 = local_t2p_l1095_baf5403672_16
            value_23 = value_21 - value_22
            value_24 = value_23 - 1.0
            value_20 = value_24
        else:
            value_25 = local_t2p_l1094_94c0690383_1
            value_26 = local_t2p_l1095_baf5403672_16
            value_27 = value_25 - value_26
            value_20 = value_27
        local_t2p_l1096_5d05e007d6_27 = value_20
        value_29 = local_t2p_l1096_5d05e007d6_27
        value_30 = value_29 > 9007199254740992.0
        value_31 = value_30
        if not value_30:
            value_32 = local_t2p_l1096_5d05e007d6_27
            value_33 = -(9007199254740992.0)
            value_34 = value_32 < value_33
            value_31 = value_34
        if value_31:
            value_35 = local_t2p_l1093_c475a4fb51_0
            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, value_35, True)
            local_t2p_l1097_e0f447ecb2_36 = value_36
            value_38 = local_t2p_l1097_e0f447ecb2_36
            value_39 = local_t2p_l1094_94c0690383_1
            value_40 = value_38 < value_39
            if value_40:
                value_41 = -(1.0)
                return value_41
            else:
                pass
            value_42 = local_t2p_l1097_e0f447ecb2_36
            value_43 = local_t2p_l1094_94c0690383_1
            value_44 = value_42 > value_43
            if value_44:
                return 1.0
            else:
                pass
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: comparing a BigInt with the number it rounds to beyond 2^53 is not translated yet", True)
            return 0.0
        else:
            pass
        value_46 = local_t2p_l1093_c475a4fb51_0
        value_47 = local_t2p_l1096_5d05e007d6_27
        value_48 = value_47 == 0.0
        if value_48:
            value_49 = 0.0
        else:
            value_50 = local_t2p_l1096_5d05e007d6_27
            value_49 = value_50
        value_51 = value_49
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_52, True)
        value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0(state, value_46, value_53, True)
        local_t2p_l1098_5d247c8d0c_54 = value_54
        value_56 = local_t2p_l1098_5d247c8d0c_54
        value_57 = value_56 != 0.0
        if value_57:
            value_58 = local_t2p_l1098_5d247c8d0c_54
            return value_58
        else:
            pass
        value_59 = local_t2p_l1095_baf5403672_16
        value_60 = value_59 == 0.0
        if value_60:
            value_61 = 0.0
        else:
            value_62 = -(1.0)
            value_61 = value_62
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082 = False
def fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082(state, local_t2p_l1169_09211bbcc4_0, local_t2p_l1170_35fe6f9258_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082"
    if not _by_value:
        local_t2p_l1169_09211bbcc4_0 = local_t2p_l1169_09211bbcc4_0._value if not local_t2p_l1169_09211bbcc4_0._state else local_t2p_l1169_09211bbcc4_0.get()
        local_t2p_l1170_35fe6f9258_1 = local_t2p_l1170_35fe6f9258_1._value if not local_t2p_l1170_35fe6f9258_1._state else local_t2p_l1170_35fe6f9258_1.get()
    global _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082, unit_524762336638, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_bigintLeftByAbsolute_1514_80adcc0082 = True
    try:
        value_3 = local_t2p_l1170_35fe6f9258_1
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, value_3, True)
        local_t2p_l1171_ea6239606a_4 = value_4
        value_6 = local_t2p_l1171_ea6239606a_4
        value_7 = value_6 < 0.0
        if value_7:
            value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
            return value_8
        else:
            pass
        value_9 = local_t2p_l1169_09211bbcc4_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, value_11, True)
        value_13 = local_t2p_l1171_ea6239606a_4
        value_14 = value_12 + value_13
        local_t2p_l1172_1d2f792765_14 = value_14
        value_16 = local_t2p_l1172_1d2f792765_14
        value_17 = value_16 + 63.0
        value_18 = local_t2p_l1172_1d2f792765_14
        value_19 = value_18 + 63.0
        if 64.0 == 0.0:
            value_20 = float('nan')
        else:
            try:
                value_20 = math.fmod(value_19, 64.0)
            except ValueError:
                value_20 = float('nan')
        value_21 = value_17 - value_20
        if 64.0 == 0.0:
            value_22 = float('nan') if value_21 == 0.0 or math.isnan(value_21) else math.copysign(float('inf'), value_21 * math.copysign(1.0, 64.0))
        else:
            value_22 = value_21 / 64.0
        value_23 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = value_22 > value_23
        if value_24:
            value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
            return value_25
        else:
            pass
        value_26 = local_t2p_l1169_09211bbcc4_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
        value_29 = local_t2p_l1169_09211bbcc4_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        value_32 = local_t2p_l1171_ea6239606a_4
        value_33 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_31, value_32, True)
        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_28, value_33, True)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_str_162896____156a474e89 = False
def fn_t2p_rt_core_ts_str_162896____156a474e89(state, local_t2p_l1269_3d3f5a42c0_0, local_t2p_l1270_8ea8a6f395_1, local_t2p_l1271_b9456dd8da_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_str_162896____156a474e89"
    if not _by_value:
        local_t2p_l1269_3d3f5a42c0_0 = local_t2p_l1269_3d3f5a42c0_0._value if not local_t2p_l1269_3d3f5a42c0_0._state else local_t2p_l1269_3d3f5a42c0_0.get()
        local_t2p_l1270_8ea8a6f395_1 = local_t2p_l1270_8ea8a6f395_1._value if not local_t2p_l1270_8ea8a6f395_1._state else local_t2p_l1270_8ea8a6f395_1.get()
        local_t2p_l1271_b9456dd8da_2 = local_t2p_l1271_b9456dd8da_2._value if not local_t2p_l1271_b9456dd8da_2._state else local_t2p_l1271_b9456dd8da_2.get()
    global _linked_fn_t2p_rt_core_ts_str_162896____156a474e89, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_str_162896____156a474e89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_str_162896____156a474e89 = True
    try:
        value_4 = local_t2p_l1270_8ea8a6f395_1
        local_t2p_l1272_9f2f24446b_4 = value_4
        while True:
            value_6 = local_t2p_l1272_9f2f24446b_4
            value_7 = local_t2p_l1271_b9456dd8da_2
            value_8 = value_6 < value_7
            value_9 = value_8
            if not value_9:
                break
            try:
                value_10 = local_t2p_l1269_3d3f5a42c0_0
                value_11 = local_t2p_l1272_9f2f24446b_4
                value_12 = local_t2p_l1271_b9456dd8da_2
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, value_10, value_11, value_12, True)
                if value_13:
                    value_14 = local_t2p_l1269_3d3f5a42c0_0
                    value_15 = local_t2p_l1270_8ea8a6f395_1
                    value_16 = local_t2p_l1271_b9456dd8da_2
                    value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa(state, value_14, value_15, value_16, True)
                    value_18 = value_17
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(5, (value_18,))
                    return value_19
                else:
                    pass
                value_20 = local_t2p_l1269_3d3f5a42c0_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l1272_9f2f24446b_4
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
                value_26 = value_25 >= 55296.0
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l1269_3d3f5a42c0_0
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l1272_9f2f24446b_4
                    value_31 = value_30
                    if math.isnan(value_31):
                        value_31 = 0
                    elif math.isinf(value_31):
                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                    else:
                        value_31 = int(value_31)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    if value_32 < 0 or value_32 >= len(value_29.cells):
                        raise PortableFault(1, None)
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    value_34 = value_33 <= 56319.0
                    value_27 = value_34
                if value_27:
                    value_35 = local_t2p_l1272_9f2f24446b_4
                    value_36 = value_35 + 1.0
                    local_t2p_l1272_9f2f24446b_4 = value_36
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l1272_9f2f24446b_4
                value_38 = value_37 + 1.0
                local_t2p_l1272_9f2f24446b_4 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = local_t2p_l1269_3d3f5a42c0_0
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = local_t2p_l1270_8ea8a6f395_1
        value_42 = value_41
        if math.isnan(value_42):
            value_42 = 0
        elif math.isinf(value_42):
            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
        else:
            value_42 = int(value_42)
        value_43 = int(value_42) & ((1 << 64) - 1)
        value_44 = local_t2p_l1271_b9456dd8da_2
        value_45 = value_44
        if math.isnan(value_45):
            value_45 = 0
        elif math.isinf(value_45):
            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
        else:
            value_45 = int(value_45)
        value_46 = int(value_45) & ((1 << 64) - 1)
        if value_43 < 0 or value_46 < value_43 or value_46 > len(value_40.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_47 = bytearray()
        for value_48 in range(value_43, value_46):
            value_49 = value_40.cells[value_48]
            value_49 = value_49._value if not value_49._state else value_49.get()
            if not (0 <= value_49 <= 65535) or int(value_49) != value_49:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_50 = int(value_49)
            value_47.append(value_50 & 255)
            value_47.append(value_50 >> 8)
        try:
            value_51 = value_47.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20 = False
def fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1, local_t2p_l1378_074fdf6454_2, local_t2p_l1379_4a04cc4616_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20"
    if not _by_value:
        local_t2p_l1376_1843ceeb01_0 = local_t2p_l1376_1843ceeb01_0._value if not local_t2p_l1376_1843ceeb01_0._state else local_t2p_l1376_1843ceeb01_0.get()
        local_t2p_l1377_36a11e78b3_1 = local_t2p_l1377_36a11e78b3_1._value if not local_t2p_l1377_36a11e78b3_1._state else local_t2p_l1377_36a11e78b3_1.get()
        local_t2p_l1378_074fdf6454_2 = local_t2p_l1378_074fdf6454_2._value if not local_t2p_l1378_074fdf6454_2._state else local_t2p_l1378_074fdf6454_2.get()
        local_t2p_l1379_4a04cc4616_3 = local_t2p_l1379_4a04cc4616_3._value if not local_t2p_l1379_4a04cc4616_3._state else local_t2p_l1379_4a04cc4616_3.get()
    global _linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20 = True
    try:
        value_5 = local_t2p_l1376_1843ceeb01_0
        value_6 = local_t2p_l1377_36a11e78b3_1
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6, True)
        local_t2p_l1380_0cf11bbdad_7 = value_7
        local_t2p_l1381_01a430b33d_8 = 0.0
        value_10 = local_t2p_l1380_0cf11bbdad_7
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        local_t2p_l1382_39d7107cdb_14 = value_14
        value_16 = local_t2p_l1378_074fdf6454_2
        if value_16:
            while True:
                value_17 = local_t2p_l1381_01a430b33d_8
                value_18 = local_t2p_l1382_39d7107cdb_14
                value_19 = value_17 < value_18
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l1380_0cf11bbdad_7
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = local_t2p_l1381_01a430b33d_8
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
                    value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_26, True)
                    value_20 = value_27
                value_28 = value_20
                if not value_28:
                    break
                try:
                    value_29 = local_t2p_l1381_01a430b33d_8
                    value_30 = value_29 + 1.0
                    local_t2p_l1381_01a430b33d_8 = value_30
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
        else:
            pass
        value_31 = local_t2p_l1379_4a04cc4616_3
        if value_31:
            while True:
                value_32 = local_t2p_l1382_39d7107cdb_14
                value_33 = local_t2p_l1381_01a430b33d_8
                value_34 = value_32 > value_33
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l1380_0cf11bbdad_7
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = local_t2p_l1382_39d7107cdb_14
                    value_39 = value_38 - 1.0
                    value_40 = value_39
                    if math.isnan(value_40):
                        value_40 = 0
                    elif math.isinf(value_40):
                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                    else:
                        value_40 = int(value_40)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    if value_41 < 0 or value_41 >= len(value_37.cells):
                        raise PortableFault(1, None)
                    value_42 = value_37.cells[value_41]
                    value_42 = value_42._value if not value_42._state else value_42.get()
                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_42, True)
                    value_35 = value_43
                value_44 = value_35
                if not value_44:
                    break
                try:
                    value_45 = local_t2p_l1382_39d7107cdb_14
                    value_46 = value_45 - 1.0
                    local_t2p_l1382_39d7107cdb_14 = value_46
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
        else:
            pass
        value_47 = local_t2p_l1380_0cf11bbdad_7
        value_48 = local_t2p_l1381_01a430b33d_8
        value_49 = local_t2p_l1382_39d7107cdb_14
        value_50 = fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_47, value_48, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d = False
def fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d(state, local_t2p_l1595_1da9b876fe_0, local_t2p_l1596_c4e2ed7e59_1, local_t2p_l1597_81ec187a82_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d"
    if not _by_value:
        local_t2p_l1595_1da9b876fe_0 = local_t2p_l1595_1da9b876fe_0._value if not local_t2p_l1595_1da9b876fe_0._state else local_t2p_l1595_1da9b876fe_0.get()
        local_t2p_l1596_c4e2ed7e59_1 = local_t2p_l1596_c4e2ed7e59_1._value if not local_t2p_l1596_c4e2ed7e59_1._state else local_t2p_l1596_c4e2ed7e59_1.get()
        local_t2p_l1597_81ec187a82_2 = local_t2p_l1597_81ec187a82_2._value if not local_t2p_l1597_81ec187a82_2._state else local_t2p_l1597_81ec187a82_2.get()
    global _linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d = True
    try:
        value_4 = state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27
        value_4 = value_4._value if not value_4._state else value_4.get()
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, "Cased", True)
            state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27.value = value_10
            value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, "Case_Ignorable", True)
            state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc.value = value_11
        else:
            pass
        value_12 = local_t2p_l1596_c4e2ed7e59_1
        value_13 = local_t2p_l1597_81ec187a82_2
        value_14 = value_12 + value_13
        local_t2p_l1598_3960fbc2a8_14 = value_14
        while True:
            value_16 = local_t2p_l1598_3960fbc2a8_14
            value_17 = value_16 >= 0.0
            value_18 = value_17
            if value_17:
                value_19 = local_t2p_l1598_3960fbc2a8_14
                value_20 = local_t2p_l1595_1da9b876fe_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_19 < value_24
                value_18 = value_25
            value_26 = value_18
            if not value_26:
                break
            try:
                value_27 = state.global_t2p_rt_core_ts_ignorableRanges_189416____0a468fbcbc
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = local_t2p_l1595_1da9b876fe_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l1598_3960fbc2a8_14
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943(state, value_27, value_33, True)
                value_35 = not (value_34)
                if value_35:
                    value_36 = state.global_t2p_rt_core_ts_casedRanges_189385____4bc2f5ae27
                    value_36 = value_36._value if not value_36._state else value_36.get()
                    value_37 = local_t2p_l1595_1da9b876fe_0
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = local_t2p_l1598_3960fbc2a8_14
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
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943(state, value_36, value_42, True)
                    return value_43
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l1598_3960fbc2a8_14
                value_45 = local_t2p_l1597_81ec187a82_2
                value_46 = value_44 + value_45
                local_t2p_l1598_3960fbc2a8_14 = value_46
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde = False
def fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, local_t2p_l1606_9baef8b129_0, local_t2p_l1607_c66fa577de_1, local_t2p_l1608_e83a8139ff_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde"
    if not _by_value:
        local_t2p_l1606_9baef8b129_0 = local_t2p_l1606_9baef8b129_0._value if not local_t2p_l1606_9baef8b129_0._state else local_t2p_l1606_9baef8b129_0.get()
        local_t2p_l1607_c66fa577de_1 = local_t2p_l1607_c66fa577de_1._value if not local_t2p_l1607_c66fa577de_1._state else local_t2p_l1607_c66fa577de_1.get()
        local_t2p_l1608_e83a8139ff_2 = local_t2p_l1608_e83a8139ff_2._value if not local_t2p_l1608_e83a8139ff_2._state else local_t2p_l1608_e83a8139ff_2.get()
    global _linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde = True
    try:
        value_4 = local_t2p_l1606_9baef8b129_0
        value_5 = local_t2p_l1607_c66fa577de_1
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_4, value_5, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_codePoints_188173____f64c827379(state, value_6, True)
        local_t2p_l1609_1393d963e2_7 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l1610_c5bb484954_9 = _Cell(value_9)
        value_11 = local_t2p_l1610_c5bb484954_9
        value_12 = value_11
        local_t2p_l1611_a7bad2e2da_12 = value_12
        local_t2p_l1612_1332455529_13 = 0.0
        while True:
            value_15 = local_t2p_l1612_1332455529_13
            value_16 = local_t2p_l1609_1393d963e2_7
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
                value_23 = local_t2p_l1609_1393d963e2_7
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l1612_1332455529_13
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
                local_t2p_l1613_74a1aac59d_28 = value_28
                value_30 = local_t2p_l1613_74a1aac59d_28
                value_31 = value_30 < 128.0
                if value_31:
                    value_32 = local_t2p_l1611_a7bad2e2da_12
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l1608_e83a8139ff_2
                    if value_34:
                        value_36 = local_t2p_l1613_74a1aac59d_28
                        value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_upperOf_185113____faad94308d(state, value_36, True)
                        value_35 = value_37
                    else:
                        value_38 = local_t2p_l1613_74a1aac59d_28
                        value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_lowerOf_186610____462a37894e(state, value_38, True)
                        value_35 = value_39
                    value_40 = value_33.capacity
                    try:
                        value_33.cells.append(_Cell(value_35))
                        value_41 = len(value_33.cells)
                        value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                        if value_33.capacity != value_40:
                            value_33.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_42 = local_t2p_l1608_e83a8139ff_2
                    value_43 = not (value_42)
                    value_44 = value_43
                    if value_43:
                        value_45 = local_t2p_l1613_74a1aac59d_28
                        value_46 = value_45 == 931.0
                        value_44 = value_46
                    if value_44:
                        value_47 = local_t2p_l1609_1393d963e2_7
                        value_48 = local_t2p_l1612_1332455529_13
                        value_49 = -(1.0)
                        value_50 = fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d(state, value_47, value_48, value_49, True)
                        value_51 = value_50
                        if value_50:
                            value_52 = local_t2p_l1609_1393d963e2_7
                            value_53 = local_t2p_l1612_1332455529_13
                            value_54 = fn_t2p_rt_core_ts_casedNeighbor_190388____5083b7ba4d(state, value_52, value_53, 1.0, True)
                            value_55 = not (value_54)
                            value_51 = value_55
                        local_t2p_l1614_dc3e676bc8_55 = value_51
                        value_57 = local_t2p_l1611_a7bad2e2da_12
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57._value if not value_57._state else value_57.get()
                        value_59 = local_t2p_l1614_dc3e676bc8_55
                        if value_59:
                            value_60 = 962.0
                        else:
                            value_60 = 963.0
                        value_61 = value_58.capacity
                        try:
                            value_58.cells.append(_Cell(value_60))
                            value_62 = len(value_58.cells)
                            value_58.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                            if value_58.capacity != value_61:
                                value_58.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_63 = local_t2p_l1611_a7bad2e2da_12
                        value_64 = local_t2p_l1608_e83a8139ff_2
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_caseRows_189457____517e127cda(state, value_64, True)
                        value_66 = local_t2p_l1613_74a1aac59d_28
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_appendCase_190806____003dc5512e(state, value_63, value_65, value_66, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_68 = local_t2p_l1612_1332455529_13
                value_69 = value_68 + 1.0
                local_t2p_l1612_1332455529_13 = value_69
            except _Continue:
                continue
            except _Break:
                break
        value_70 = local_t2p_l1611_a7bad2e2da_12
        value_71 = local_t2p_l1611_a7bad2e2da_12
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71._value if not value_71._state else value_71.get()
        value_73 = len(value_72.cells)
        value_74 = int(value_73) & ((1 << 64) - 1)
        value_75 = float(value_74)
        value_76 = fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_70, 0.0, value_75, True)
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501 = False
def fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501(state, local_t2p_l1637_e0c92e45a2_0, local_t2p_l1638_d4f7f28a68_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501"
    if not _by_value:
        local_t2p_l1638_d4f7f28a68_1 = local_t2p_l1638_d4f7f28a68_1._value if not local_t2p_l1638_d4f7f28a68_1._state else local_t2p_l1638_d4f7f28a68_1.get()
    global _linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l1639_87f990c5d2_3 = _Cell(value_3)
        value_5 = local_t2p_l1639_87f990c5d2_3
        value_6 = value_5
        local_t2p_l1640_8725a5edfe_6 = value_6
        local_t2p_l1641_809b853bb8_7 = 0.0
        while True:
            value_9 = local_t2p_l1641_809b853bb8_7
            value_10 = local_t2p_l1638_d4f7f28a68_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_9 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l1638_d4f7f28a68_1
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l1641_809b853bb8_7
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_22, True)
                local_t2p_l1642_fac0e2f49c_23 = value_23
                value_25 = local_t2p_l1642_fac0e2f49c_23
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, value_25, True)
                value_27 = not (value_26)
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l1642_fac0e2f49c_23
                    value_30 = value_29 < 0.0
                    value_28 = value_30
                value_31 = value_28
                if not value_28:
                    value_32 = local_t2p_l1642_fac0e2f49c_23
                    value_33 = value_32 > 1114111.0
                    value_31 = value_33
                if value_31:
                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                    value_35 = local_t2p_l1642_fac0e2f49c_23
                    local_t2p_l1643_d4ad2a95d2_35 = value_35
                    value_37 = local_t2p_l1643_d4ad2a95d2_35
                    value_38 = value_37 == 0.0
                    if value_38:
                        value_39 = "0"
                    else:
                        value_40 = local_t2p_l1643_d4ad2a95d2_35
                        value_41 = _t2p_float_text(value_40, 64, "Decimal")
                        value_39 = value_41
                    value_42 = value_39
                    value_43 = value_42 + ""
                    value_44 = "Invalid code point " + value_43
                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_34, value_44, True)
                    value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_45, True)
                    return value_46
                else:
                    pass
                value_47 = local_t2p_l1640_8725a5edfe_6
                value_48 = local_t2p_l1642_fac0e2f49c_23
                value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, value_47, value_48, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l1641_809b853bb8_7
                value_51 = value_50 + 1.0
                local_t2p_l1641_809b853bb8_7 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l1640_8725a5edfe_6
        value_53 = local_t2p_l1640_8725a5edfe_6
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = len(value_54.cells)
        value_56 = int(value_55) & ((1 << 64) - 1)
        value_57 = float(value_56)
        value_58 = fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_52, 0.0, value_57, True)
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918 = False
def fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918(state, local_t2p_l1671_6371ac42f6_0, local_t2p_l1672_81284dc594_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918"
    if not _by_value:
        local_t2p_l1671_6371ac42f6_0 = local_t2p_l1671_6371ac42f6_0._value if not local_t2p_l1671_6371ac42f6_0._state else local_t2p_l1671_6371ac42f6_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayPop_196214____61eaa0e918 = True
    try:
        value_3 = local_t2p_l1671_6371ac42f6_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1673_422f307572_4 = value_4
        value_6 = local_t2p_l1673_422f307572_4
        value_7 = value_6 == 0.0
        if value_7:
            value_8 = local_t2p_l1671_6371ac42f6_0
            value_9 = 0.0
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_8, "length", value_10, True)
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_12
        else:
            pass
        local_t2p_l1674_9f13339adc_12 = False
        value_14 = local_t2p_l1671_6371ac42f6_0
        value_15 = value_14.tag
        value_16 = value_15 == 7
        value_17 = value_16
        if value_16:
            value_18 = local_t2p_l1671_6371ac42f6_0
            if value_18.tag != 7:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
            value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
            value_23 = value_22 == 3
            value_17 = value_23
        if value_17:
            value_24 = local_t2p_l1671_6371ac42f6_0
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
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            local_t2p_l1674_9f13339adc_12 = value_30
        else:
            pass
        value_31 = local_t2p_l1671_6371ac42f6_0
        value_32 = local_t2p_l1673_422f307572_4
        value_33 = value_32 - 1.0
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_31, value_33, True)
        local_t2p_l1675_fb8b5f4f14_34 = value_34
        value_36 = local_t2p_l1671_6371ac42f6_0
        value_37 = local_t2p_l1673_422f307572_4
        value_38 = value_37 - 1.0
        local_t2p_l1676_cd24b91367_38 = value_38
        value_40 = local_t2p_l1676_cd24b91367_38
        value_41 = value_40 == 0.0
        if value_41:
            value_42 = "0"
        else:
            value_43 = local_t2p_l1676_cd24b91367_38
            value_44 = _t2p_float_text(value_43, 64, "Decimal")
            value_42 = value_44
        value_45 = value_42
        value_46 = "" + value_45
        value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDelete_396741____4688717993(state, value_36, value_46, True)
        value_48 = local_t2p_l1671_6371ac42f6_0
        value_49 = local_t2p_l1673_422f307572_4
        value_50 = value_49 - 1.0
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_48, "length", value_52, True)
        value_54 = local_t2p_l1671_6371ac42f6_0
        value_55 = value_54.tag
        value_56 = value_55 == 7
        value_57 = value_56
        if value_56:
            value_58 = local_t2p_l1671_6371ac42f6_0
            if value_58.tag != 7:
                raise PortableFault(1, None)
            value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
            value_62 = _storage._read_tag_f170232bf178d6(value_61, None)
            value_63 = value_62 == 3
            value_57 = value_63
        value_64 = value_57
        if value_57:
            value_65 = local_t2p_l1674_9f13339adc_12
            value_64 = value_65
        if value_64:
            value_66 = None
            try:
                value_68 = local_t2p_l1671_6371ac42f6_0
                if value_68.tag != 7:
                    raise PortableFault(1, None)
                value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[6].get() if value_70._addressed & (1 << 6) else value_70._fields[6])
                if value_71.tag != 3:
                    raise PortableFault(1, None)
                value_72 = (value_71._payload[2] if type(value_71._payload) is tuple else value_71._payload[2].get())
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_67 = value_73
            except PortableFault as value_74:
                value_66 = value_74
                value_67 = None
            if value_66 is not None:
                raise value_66
            value_67._cell(1).value = True
        else:
            pass
        value_75 = local_t2p_l1675_fb8b5f4f14_34
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd = False
def fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd(state, local_t2p_l1734_7752b93034_0, local_t2p_l1735_548abfbf50_1, local_t2p_l1736_d5257b47c1_2, local_t2p_l1737_c8d83a8490_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd"
    if not _by_value:
        local_t2p_l1734_7752b93034_0 = local_t2p_l1734_7752b93034_0._value if not local_t2p_l1734_7752b93034_0._state else local_t2p_l1734_7752b93034_0.get()
        local_t2p_l1735_548abfbf50_1 = local_t2p_l1735_548abfbf50_1._value if not local_t2p_l1735_548abfbf50_1._state else local_t2p_l1735_548abfbf50_1.get()
        local_t2p_l1736_d5257b47c1_2 = local_t2p_l1736_d5257b47c1_2._value if not local_t2p_l1736_d5257b47c1_2._state else local_t2p_l1736_d5257b47c1_2.get()
        local_t2p_l1737_c8d83a8490_3 = local_t2p_l1737_c8d83a8490_3._value if not local_t2p_l1737_c8d83a8490_3._state else local_t2p_l1737_c8d83a8490_3.get()
    global _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd = True
    try:
        value_5 = local_t2p_l1735_548abfbf50_1
        value_6 = value_5 >= 9007199254740991.0
        if value_6:
            value_7 = local_t2p_l1737_c8d83a8490_3
            local_t2p_l1738_b927b68822_7 = value_7
            value_9 = local_t2p_l1738_b927b68822_7
            value_10 = value_9 == 0.0
            if value_10:
                value_11 = "0"
            else:
                value_12 = local_t2p_l1738_b927b68822_7
                value_13 = _t2p_float_text(value_12, 64, "Decimal")
                value_11 = value_13
            value_14 = value_11
            value_15 = "Flattening " + value_14
            value_16 = local_t2p_l1735_548abfbf50_1
            local_t2p_l1739_18e2cbe73b_16 = value_16
            value_18 = local_t2p_l1739_18e2cbe73b_16
            value_19 = value_18 == 0.0
            if value_19:
                value_20 = "0"
            else:
                value_21 = local_t2p_l1739_18e2cbe73b_16
                value_22 = _t2p_float_text(value_21, 64, "Decimal")
                value_20 = value_22
            value_23 = value_20
            value_24 = value_23 + " is disallowed, as the total surpasses 2**53-1"
            value_25 = " elements on an array-like of length " + value_24
            value_26 = value_15 + value_25
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26, True)
            value_28 = local_t2p_l1735_548abfbf50_1
            return value_28
        else:
            pass
        value_29 = local_t2p_l1734_7752b93034_0
        value_30 = local_t2p_l1735_548abfbf50_1
        local_t2p_l1740_c799d710c8_30 = value_30
        value_32 = local_t2p_l1740_c799d710c8_30
        value_33 = value_32 == 0.0
        if value_33:
            value_34 = "0"
        else:
            value_35 = local_t2p_l1740_c799d710c8_30
            value_36 = _t2p_float_text(value_35, 64, "Decimal")
            value_34 = value_36
        value_37 = value_34
        value_38 = "" + value_37
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = local_t2p_l1736_d5257b47c1_2
        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_29, value_40, value_41, True)
        value_43 = local_t2p_l1735_548abfbf50_1
        value_44 = value_43 + 1.0
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213 = False
def fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213(state, local_t2p_l1901_1e9e4abafe_0, local_t2p_l1902_d8903ce474_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213"
    if not _by_value:
        local_t2p_l1901_1e9e4abafe_0 = local_t2p_l1901_1e9e4abafe_0._value if not local_t2p_l1901_1e9e4abafe_0._state else local_t2p_l1901_1e9e4abafe_0.get()
        local_t2p_l1902_d8903ce474_1 = local_t2p_l1902_d8903ce474_1._value if not local_t2p_l1902_d8903ce474_1._state else local_t2p_l1902_d8903ce474_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213 = True
    try:
        value_3 = local_t2p_l1901_1e9e4abafe_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l1901_1e9e4abafe_0
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: concat primitive boxing needs its source object protocol", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l1901_1e9e4abafe_0
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_9, 0.0, True)
        local_t2p_l1903_468bfb5cb5_10 = value_10
        local_t2p_l1904_b6d0284e8d_11 = 0.0
        value_13 = -(1.0)
        local_t2p_l1905_5545156cf8_13 = value_13
        while True:
            value_15 = local_t2p_l1905_5545156cf8_13
            value_16 = local_t2p_l1902_d8903ce474_1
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
                value_23 = local_t2p_l1905_5545156cf8_13
                value_24 = value_23 < 0.0
                if value_24:
                    value_26 = local_t2p_l1901_1e9e4abafe_0
                    value_25 = value_26
                else:
                    value_27 = local_t2p_l1902_d8903ce474_1
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l1905_5545156cf8_13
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
                    value_25 = value_32
                local_t2p_l1906_a90da381cf_32 = value_25
                local_t2p_l1907_0528553063_33 = False
                value_35 = local_t2p_l1906_a90da381cf_32
                value_36 = value_35.tag
                value_37 = value_36 == 7
                if value_37:
                    value_38 = local_t2p_l1906_a90da381cf_32
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "isConcatSpreadable", True)
                    value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
                    local_t2p_l1908_5cafaa0419_40 = value_40
                    value_42 = local_t2p_l1908_5cafaa0419_40
                    value_43 = value_42.tag
                    value_44 = value_43 == 0
                    if value_44:
                        value_46 = local_t2p_l1906_a90da381cf_32
                        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_46, True)
                        value_45 = value_47
                    else:
                        value_48 = local_t2p_l1908_5cafaa0419_40
                        value_49 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
                        value_45 = value_49
                    local_t2p_l1907_0528553063_33 = value_45
                else:
                    pass
                value_50 = local_t2p_l1907_0528553063_33
                if value_50:
                    value_51 = local_t2p_l1906_a90da381cf_32
                    value_52 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "length", True)
                    value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_52, True)
                    local_t2p_l1909_ee6cc7fb0c_53 = value_53
                    value_55 = local_t2p_l1909_ee6cc7fb0c_53
                    value_56 = value_55 < 0.0
                    if value_56:
                        local_t2p_l1909_ee6cc7fb0c_53 = 0.0
                    else:
                        pass
                    value_57 = local_t2p_l1909_ee6cc7fb0c_53
                    value_58 = local_t2p_l1904_b6d0284e8d_11
                    value_59 = 9007199254740991.0 - value_58
                    value_60 = value_57 > value_59
                    if value_60:
                        value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid array length", True)
                        return value_61
                    else:
                        pass
                    local_t2p_l1910_b534dde5ce_61 = 0.0
                    while True:
                        value_63 = local_t2p_l1910_b534dde5ce_61
                        value_64 = local_t2p_l1909_ee6cc7fb0c_53
                        value_65 = value_63 < value_64
                        value_66 = value_65
                        if not value_66:
                            break
                        try:
                            value_67 = local_t2p_l1906_a90da381cf_32
                            value_68 = value_67.tag
                            value_69 = value_68 == 7
                            if value_69:
                                value_71 = local_t2p_l1906_a90da381cf_32
                                if value_71.tag != 7:
                                    raise PortableFault(1, None)
                                value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
                                if value_72 is None:
                                    raise PortableFault(1, None)
                                value_73 = value_72._value if not value_72._state else value_72.get()
                                value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
                                value_75 = _storage._copy_f170232bf178d6(value_74, False)
                                value_70 = value_75
                            else:
                                value_76 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                                value_76 = value_76._value if not value_76._state else value_76.get()
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76._value if not value_76._state else value_76.get()
                                value_78 = (value_77._fields[6].get() if value_77._addressed & (1 << 6) else value_77._fields[6])
                                value_79 = _storage._copy_f170232bf178d6(value_78, False)
                                value_70 = value_79
                            local_t2p_l1911_b649cd1f4c_79 = value_70
                            value_81 = local_t2p_l1911_b649cd1f4c_79
                            value_82 = _storage._read_tag_f170232bf178d6(value_81, None)
                            value_83 = value_82 == 3
                            value_84 = value_83
                            if value_83:
                                value_85 = local_t2p_l1910_b534dde5ce_61
                                value_86 = local_t2p_l1911_b649cd1f4c_79
                                if value_86.tag != 3:
                                    raise PortableFault(1, None)
                                value_87 = (value_86._payload[0] if type(value_86._payload) is tuple else value_86._payload[0].get())
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87._value if not value_87._state else value_87.get()
                                value_89 = len(value_88.cells)
                                value_90 = int(value_89) & ((1 << 64) - 1)
                                value_91 = float(value_90)
                                value_92 = value_85 < value_91
                                value_84 = value_92
                            value_93 = value_84
                            if value_84:
                                value_94 = local_t2p_l1911_b649cd1f4c_79
                                if value_94.tag != 3:
                                    raise PortableFault(1, None)
                                value_95 = (value_94._payload[1] if type(value_94._payload) is tuple else value_94._payload[1].get())
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95._value if not value_95._state else value_95.get()
                                value_97 = local_t2p_l1910_b534dde5ce_61
                                value_98 = value_97
                                if math.isnan(value_98):
                                    value_98 = 0
                                elif math.isinf(value_98):
                                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                else:
                                    value_98 = int(value_98)
                                value_99 = int(value_98) & ((1 << 64) - 1)
                                if value_99 < 0 or value_99 >= len(value_96.cells):
                                    raise PortableFault(1, None)
                                value_100 = value_96.cells[value_99]
                                value_100 = value_100._value if not value_100._state else value_100.get()
                                value_93 = value_100
                            if value_93:
                                def value_101():
                                    nonlocal local_t2p_l1901_1e9e4abafe_0, local_t2p_l1902_d8903ce474_1, local_t2p_l1904_b6d0284e8d_11, local_t2p_l1905_5545156cf8_13, local_t2p_l1907_0528553063_33, local_t2p_l1909_ee6cc7fb0c_53, local_t2p_l1910_b534dde5ce_61
                                    value_102 = local_t2p_l1903_468bfb5cb5_10
                                    value_103 = local_t2p_l1904_b6d0284e8d_11
                                    local_t2p_l1912_3acad03da0_103 = value_103
                                    value_105 = local_t2p_l1912_3acad03da0_103
                                    value_106 = value_105 == 0.0
                                    if value_106:
                                        value_107 = "0"
                                    else:
                                        value_108 = local_t2p_l1912_3acad03da0_103
                                        value_109 = _t2p_float_text(value_108, 64, "Decimal")
                                        value_107 = value_109
                                    value_110 = value_107
                                    value_111 = "" + value_110
                                    value_112 = value_111
                                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                    value_114 = local_t2p_l1911_b649cd1f4c_79
                                    if value_114.tag != 3:
                                        raise PortableFault(1, None)
                                    value_115 = (value_114._payload[0] if type(value_114._payload) is tuple else value_114._payload[0].get())
                                    if value_115 is None:
                                        raise PortableFault(1, None)
                                    value_116 = value_115._value if not value_115._state else value_115.get()
                                    value_117 = local_t2p_l1910_b534dde5ce_61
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
                                    value_121 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_102, value_113, value_120, True)
                                value_101()
                            else:
                                def value_122():
                                    nonlocal local_t2p_l1901_1e9e4abafe_0, local_t2p_l1902_d8903ce474_1, local_t2p_l1904_b6d0284e8d_11, local_t2p_l1905_5545156cf8_13, local_t2p_l1907_0528553063_33, local_t2p_l1909_ee6cc7fb0c_53, local_t2p_l1910_b534dde5ce_61
                                    value_123 = local_t2p_l1910_b534dde5ce_61
                                    local_t2p_l1913_c6d270a1f2_123 = value_123
                                    value_125 = local_t2p_l1913_c6d270a1f2_123
                                    value_126 = value_125 == 0.0
                                    if value_126:
                                        value_127 = "0"
                                    else:
                                        value_128 = local_t2p_l1913_c6d270a1f2_123
                                        value_129 = _t2p_float_text(value_128, 64, "Decimal")
                                        value_127 = value_129
                                    value_130 = value_127
                                    value_131 = "" + value_130
                                    value_132 = value_131
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                    local_t2p_l1914_35bf4bfbae_133 = value_133
                                    value_135 = local_t2p_l1906_a90da381cf_32
                                    value_136 = local_t2p_l1914_35bf4bfbae_133
                                    value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_135, value_136, True)
                                    if value_137:
                                        value_138 = local_t2p_l1903_468bfb5cb5_10
                                        value_139 = local_t2p_l1904_b6d0284e8d_11
                                        local_t2p_l1915_3f4f0d543f_139 = value_139
                                        value_141 = local_t2p_l1915_3f4f0d543f_139
                                        value_142 = value_141 == 0.0
                                        if value_142:
                                            value_143 = "0"
                                        else:
                                            value_144 = local_t2p_l1915_3f4f0d543f_139
                                            value_145 = _t2p_float_text(value_144, 64, "Decimal")
                                            value_143 = value_145
                                        value_146 = value_143
                                        value_147 = "" + value_146
                                        value_148 = value_147
                                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                        value_150 = local_t2p_l1906_a90da381cf_32
                                        value_151 = local_t2p_l1914_35bf4bfbae_133
                                        value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_150, value_151, True)
                                        value_153 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_138, value_149, value_152, True)
                                    else:
                                        value_154 = local_t2p_l1903_468bfb5cb5_10
                                        value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_154, True)
                                value_122()
                            value_156 = local_t2p_l1904_b6d0284e8d_11
                            value_157 = value_156 + 1.0
                            local_t2p_l1904_b6d0284e8d_11 = value_157
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_158 = local_t2p_l1910_b534dde5ce_61
                            value_159 = value_158 + 1.0
                            local_t2p_l1910_b534dde5ce_61 = value_159
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    value_160 = local_t2p_l1903_468bfb5cb5_10
                    value_161 = local_t2p_l1904_b6d0284e8d_11
                    local_t2p_l1916_6e9684e532_161 = value_161
                    value_163 = local_t2p_l1916_6e9684e532_161
                    value_164 = value_163 == 0.0
                    if value_164:
                        value_165 = "0"
                    else:
                        value_166 = local_t2p_l1916_6e9684e532_161
                        value_167 = _t2p_float_text(value_166, 64, "Decimal")
                        value_165 = value_167
                    value_168 = value_165
                    value_169 = "" + value_168
                    value_170 = value_169
                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                    value_172 = local_t2p_l1906_a90da381cf_32
                    value_173 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_160, value_171, value_172, True)
                    value_174 = local_t2p_l1904_b6d0284e8d_11
                    value_175 = value_174 + 1.0
                    local_t2p_l1904_b6d0284e8d_11 = value_175
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_176 = local_t2p_l1905_5545156cf8_13
                value_177 = value_176 + 1.0
                local_t2p_l1905_5545156cf8_13 = value_177
            except _Continue:
                continue
            except _Break:
                break
        value_178 = local_t2p_l1903_468bfb5cb5_10
        value_179 = local_t2p_l1904_b6d0284e8d_11
        value_180 = value_179
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_180,))
        value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_178, "length", value_181, True)
        value_183 = local_t2p_l1903_468bfb5cb5_10
        return value_183
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911 = False
def fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, local_t2p_l2188_503b36c4b5_0, local_t2p_l2189_c95ce782d4_1, local_t2p_l2190_68946f6079_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911"
    if not _by_value:
        local_t2p_l2188_503b36c4b5_0 = local_t2p_l2188_503b36c4b5_0._value if not local_t2p_l2188_503b36c4b5_0._state else local_t2p_l2188_503b36c4b5_0.get()
        local_t2p_l2189_c95ce782d4_1 = local_t2p_l2189_c95ce782d4_1._value if not local_t2p_l2189_c95ce782d4_1._state else local_t2p_l2189_c95ce782d4_1.get()
        local_t2p_l2190_68946f6079_2 = local_t2p_l2190_68946f6079_2._value if not local_t2p_l2190_68946f6079_2._state else local_t2p_l2190_68946f6079_2.get()
    global _linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911 = True
    try:
        value_4 = local_t2p_l2188_503b36c4b5_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return False
        else:
            pass
        value_7 = local_t2p_l2188_503b36c4b5_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
        value_12 = value_11 == 1
        if value_12:
            value_13 = local_t2p_l2188_503b36c4b5_0
            value_14 = local_t2p_l2189_c95ce782d4_1
            value_15 = local_t2p_l2190_68946f6079_2
            value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604(state, value_13, value_14, value_15, True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l2188_503b36c4b5_0
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, value_17, True)
        value_19 = not (value_18)
        if value_19:
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Reflect descriptor writes on this exotic object need their native profile", True)
            return False
        else:
            pass
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l2188_503b36c4b5_0
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l2189_c95ce782d4_1
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l2191_fdd3f9dae6_27 = _Cell(value_27)
        value_29 = local_t2p_l2191_fdd3f9dae6_27
        value_30 = value_29
        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_22, value_30, True)
        local_t2p_l2192_5d1ef80db9_31 = value_31
        value_33 = local_t2p_l2192_5d1ef80db9_31
        value_34 = local_t2p_l2190_68946f6079_2
        value_35 = local_t2p_l2188_503b36c4b5_0
        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_35, True)
        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, value_33, value_34, value_36, True)
        value_38 = not (value_37)
        if value_38:
            return False
        else:
            pass
        value_39 = local_t2p_l2188_503b36c4b5_0
        value_40 = local_t2p_l2189_c95ce782d4_1
        value_41 = local_t2p_l2190_68946f6079_2
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_39, value_40, value_41, True)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874 = False
def fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, local_t2p_l2197_874d0bf6f4_0, local_t2p_l2198_0cc618c779_1, local_t2p_l2199_cf8cf7ed6a_2, local_t2p_l2200_6ccf5f0f22_3, local_t2p_l2201_f1a41e2beb_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874"
    if not _by_value:
        local_t2p_l2197_874d0bf6f4_0 = local_t2p_l2197_874d0bf6f4_0._value if not local_t2p_l2197_874d0bf6f4_0._state else local_t2p_l2197_874d0bf6f4_0.get()
        local_t2p_l2198_0cc618c779_1 = local_t2p_l2198_0cc618c779_1._value if not local_t2p_l2198_0cc618c779_1._state else local_t2p_l2198_0cc618c779_1.get()
        local_t2p_l2199_cf8cf7ed6a_2 = local_t2p_l2199_cf8cf7ed6a_2._value if not local_t2p_l2199_cf8cf7ed6a_2._state else local_t2p_l2199_cf8cf7ed6a_2.get()
        local_t2p_l2200_6ccf5f0f22_3 = local_t2p_l2200_6ccf5f0f22_3._value if not local_t2p_l2200_6ccf5f0f22_3._state else local_t2p_l2200_6ccf5f0f22_3.get()
        local_t2p_l2201_f1a41e2beb_4 = local_t2p_l2201_f1a41e2beb_4._value if not local_t2p_l2201_f1a41e2beb_4._state else local_t2p_l2201_f1a41e2beb_4.get()
    global _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874 = True
    try:
        value_6 = local_t2p_l2197_874d0bf6f4_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            return False
        else:
            pass
        value_9 = local_t2p_l2197_874d0bf6f4_0
        if value_9.tag != 7:
            raise PortableFault(1, None)
        value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
        value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
        value_14 = value_13 == 1
        if value_14:
            value_15 = local_t2p_l2197_874d0bf6f4_0
            value_16 = local_t2p_l2198_0cc618c779_1
            value_17 = local_t2p_l2199_cf8cf7ed6a_2
            value_18 = local_t2p_l2200_6ccf5f0f22_3
            value_19 = local_t2p_l2201_f1a41e2beb_4
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_15, value_16, value_17, value_18, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l2197_874d0bf6f4_0
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, value_21, True)
        value_23 = not (value_22)
        if value_23:
            value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Reflect.set on this exotic target needs its native profile", True)
            return False
        else:
            pass
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l2197_874d0bf6f4_0
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l2198_0cc618c779_1
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_28, value_30], 2)
        local_t2p_l2202_b1dbdc3107_31 = _Cell(value_31)
        value_33 = local_t2p_l2202_b1dbdc3107_31
        value_34 = value_33
        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_26, value_34, True)
        local_t2p_l2203_03124d8564_35 = value_35
        value_37 = local_t2p_l2203_03124d8564_35
        value_38 = value_37.tag
        value_39 = value_38 == 0
        if value_39:
            value_40 = local_t2p_l2197_874d0bf6f4_0
            if value_40.tag != 7:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            value_42 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_41, True)
            local_t2p_l2204_b1cee2ea92_42 = value_42
            value_44 = local_t2p_l2204_b1cee2ea92_42
            value_45 = value_44.tag
            value_46 = value_45 == 7
            if value_46:
                value_47 = local_t2p_l2204_b1cee2ea92_42
                value_48 = local_t2p_l2198_0cc618c779_1
                value_49 = local_t2p_l2199_cf8cf7ed6a_2
                value_50 = local_t2p_l2200_6ccf5f0f22_3
                value_51 = local_t2p_l2201_f1a41e2beb_4
                value_52 = fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, value_47, value_48, value_49, value_50, value_51, True)
                return value_52
            else:
                pass
        else:
            value_53 = local_t2p_l2203_03124d8564_35
            value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_53, "set", True)
            value_55 = value_54
            if not value_54:
                value_56 = local_t2p_l2203_03124d8564_35
                value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_56, "get", True)
                value_55 = value_57
            if value_55:
                value_58 = local_t2p_l2203_03124d8564_35
                value_59 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "set", True)
                local_t2p_l2205_6b8e7f2aa9_59 = value_59
                value_61 = local_t2p_l2205_6b8e7f2aa9_59
                value_62 = value_61.tag
                value_63 = value_62 == 0
                if value_63:
                    value_64 = local_t2p_l2201_f1a41e2beb_4
                    if value_64:
                        value_65 = local_t2p_l2198_0cc618c779_1
                        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_65, True)
                        value_67 = "Cannot set property " + value_66
                        value_68 = value_67 + " of "
                        value_69 = local_t2p_l2200_6ccf5f0f22_3
                        value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_69, True)
                        value_71 = value_68 + value_70
                        value_72 = value_71 + " which has only a getter"
                        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_72, True)
                    else:
                        pass
                    return False
                else:
                    pass
                value_74 = local_t2p_l2205_6b8e7f2aa9_59
                value_75 = local_t2p_l2200_6ccf5f0f22_3
                value_76 = local_t2p_l2199_cf8cf7ed6a_2
                value_77 = _Cell(value_76)
                value_78 = _Vector([value_77], 1)
                local_t2p_l2206_50b2a06aa9_78 = _Cell(value_78)
                value_80 = local_t2p_l2206_50b2a06aa9_78
                value_81 = value_80
                value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_74, value_75, value_81, True)
                return True
            else:
                value_83 = local_t2p_l2203_03124d8564_35
                value_84 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "writable", True)
                value_85 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
                value_86 = not (value_85)
                if value_86:
                    value_87 = local_t2p_l2201_f1a41e2beb_4
                    if value_87:
                        value_88 = local_t2p_l2200_6ccf5f0f22_3
                        value_89 = local_t2p_l2198_0cc618c779_1
                        value_90 = unit_de618a50001c.fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, value_88, value_89, True)
                    else:
                        pass
                    return False
                else:
                    pass
        value_91 = local_t2p_l2200_6ccf5f0f22_3
        value_92 = value_91.tag
        value_93 = value_92 != 7
        if value_93:
            return False
        else:
            pass
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l2200_6ccf5f0f22_3
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l2198_0cc618c779_1
        value_99 = _Cell(value_98)
        value_100 = _Vector([value_97, value_99], 2)
        local_t2p_l2207_7e6b794f58_100 = _Cell(value_100)
        value_102 = local_t2p_l2207_7e6b794f58_100
        value_103 = value_102
        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_95, value_103, True)
        local_t2p_l2208_2e513eded3_104 = value_104
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_106, value_107, True)
        value_109 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_108, True)
        local_t2p_l2209_153e489c1a_109 = value_109
        value_111 = local_t2p_l2208_2e513eded3_104
        value_112 = value_111.tag
        value_113 = value_112 != 0
        if value_113:
            value_114 = local_t2p_l2208_2e513eded3_104
            value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_114, "get", True)
            value_116 = value_115
            if not value_115:
                value_117 = local_t2p_l2208_2e513eded3_104
                value_118 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_117, "set", True)
                value_116 = value_118
            value_119 = value_116
            if not value_116:
                value_120 = local_t2p_l2208_2e513eded3_104
                value_121 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_120, "writable", True)
                value_122 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
                value_123 = not (value_122)
                value_119 = value_123
            if value_119:
                value_124 = local_t2p_l2201_f1a41e2beb_4
                if value_124:
                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: strict Proxy receiver descriptor rejection needs its native diagnostic profile", True)
                else:
                    pass
                return False
            else:
                pass
        else:
            value_126 = local_t2p_l2209_153e489c1a_109
            value_127 = True
            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_127,))
            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_126, "writable", value_128, True)
            value_130 = local_t2p_l2209_153e489c1a_109
            value_131 = True
            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_131,))
            value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_130, "enumerable", value_132, True)
            value_134 = local_t2p_l2209_153e489c1a_109
            value_135 = True
            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
            value_137 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_134, "configurable", value_136, True)
        value_138 = local_t2p_l2209_153e489c1a_109
        value_139 = local_t2p_l2199_cf8cf7ed6a_2
        value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_138, "value", value_139, True)
        value_141 = local_t2p_l2201_f1a41e2beb_4
        if value_141:
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_143 = _Cell(value_142)
            value_144 = local_t2p_l2200_6ccf5f0f22_3
            value_145 = _Cell(value_144)
            value_146 = local_t2p_l2198_0cc618c779_1
            value_147 = _Cell(value_146)
            value_148 = local_t2p_l2209_153e489c1a_109
            value_149 = _Cell(value_148)
            value_150 = _Vector([value_145, value_147, value_149], 3)
            local_t2p_l2210_b4a30a906c_150 = _Cell(value_150)
            value_152 = local_t2p_l2210_b4a30a906c_150
            value_153 = value_152
            value_154 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, value_143, value_153, True)
            return True
        else:
            pass
        value_155 = local_t2p_l2200_6ccf5f0f22_3
        value_156 = local_t2p_l2198_0cc618c779_1
        value_157 = local_t2p_l2209_153e489c1a_109
        value_158 = fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, value_155, value_156, value_157, True)
        return value_158
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2 = False
def fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2(state, local_t2p_l2373_178bcb7a1e_0, local_t2p_l2374_81b193bfd9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2"
    if not _by_value:
        local_t2p_l2373_178bcb7a1e_0 = local_t2p_l2373_178bcb7a1e_0._value if not local_t2p_l2373_178bcb7a1e_0._state else local_t2p_l2373_178bcb7a1e_0.get()
        local_t2p_l2374_81b193bfd9_1 = local_t2p_l2374_81b193bfd9_1._value if not local_t2p_l2374_81b193bfd9_1._state else local_t2p_l2374_81b193bfd9_1.get()
    global _linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2 = True
    try:
        value_3 = local_t2p_l2373_178bcb7a1e_0
        value_4 = local_t2p_l2374_81b193bfd9_1
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_3, value_4, True)
        value_6 = value_5 < 0.0
        if value_6:
            value_7 = local_t2p_l2374_81b193bfd9_1
            value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_7, True)
            value_9 = "'ownKeys' on proxy: trap result did not include '" + value_8
            value_10 = value_9 + "'"
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8 = False
def fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8(state, local_t2p_l2390_aae3da418d_0, local_t2p_l2391_aae9182ef0_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8"
    if not _by_value:
        local_t2p_l2390_aae3da418d_0 = local_t2p_l2390_aae3da418d_0._value if not local_t2p_l2390_aae3da418d_0._state else local_t2p_l2390_aae3da418d_0.get()
        local_t2p_l2391_aae9182ef0_1 = local_t2p_l2391_aae9182ef0_1._value if not local_t2p_l2391_aae9182ef0_1._state else local_t2p_l2391_aae9182ef0_1.get()
    global _linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l2390_aae3da418d_0
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyFallback_248162____df0db35a93(state, value_5, "setPrototypeOf", True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l2391_aae9182ef0_1
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_7, value_9], 2)
        local_t2p_l2392_573713d5e5_10 = _Cell(value_10)
        value_12 = local_t2p_l2392_573713d5e5_10
        value_13 = value_12
        value_14 = fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb(state, value_4, value_13, True)
        value_15 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a = False
def fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a(state, local_t2p_l2408_d4fd08d81c_0, local_t2p_l2409_3809eed3a7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a"
    if not _by_value:
        local_t2p_l2409_3809eed3a7_1 = local_t2p_l2409_3809eed3a7_1._value if not local_t2p_l2409_3809eed3a7_1._state else local_t2p_l2409_3809eed3a7_1.get()
    global _linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a, unit_232313f05355, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a = True
    try:
        value_3 = local_t2p_l2409_3809eed3a7_1
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4(state, value_3, True)
        local_t2p_l2410_073e2042a6_4 = value_4
        value_6 = local_t2p_l2410_073e2042a6_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ProxyRevocation_263775____71ff71e294(value_6)
        local_t2p_l2411_6b69dab564_7 = _Cell(value_7)
        value_9 = local_t2p_l2411_6b69dab564_7
        value_10 = value_9
        local_t2p_l2412_688feffcb4_10 = value_10
        value_12 = local_t2p_l2412_688feffcb4_10
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1, argument2):
                return unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_t2p_static_fn_263986____0aec4e1318), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 0.0, value_17, True)
        local_t2p_l2413_9752f6d49a_18 = value_18
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2414_3b0b36a685_20 = value_20
        value_22 = local_t2p_l2414_3b0b36a685_20
        value_23 = local_t2p_l2410_073e2042a6_4
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "proxy", value_23, True)
        value_25 = local_t2p_l2414_3b0b36a685_20
        value_26 = local_t2p_l2413_9752f6d49a_18
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "revoke", value_26, True)
        value_28 = local_t2p_l2414_3b0b36a685_20
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2 = False
def fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2(state, local_t2p_l2415_94af04defd_0, local_t2p_l2416_b193d931da_1):
    "Generated function: fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2"
    global _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Constructor Proxy requires 'new'", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768 = False
def fn_t2p_rt_core_ts_t2p_top_271328____15eb628768(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271328____15eb628768"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271328____15eb628768 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectValueOfBuiltin_2331_15107af4c7), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "valueOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0 = False
def fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0, unit_232313f05355, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272180____aff95481b0 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toString", 0.0, value_3, True)
        value_5 = fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "toString", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54 = False
def fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272931____a1a7af1e54 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayFilter_200840____0db95e6633), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "filter", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa = False
def fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273711____97eebbc5fa = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "reduce", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6 = False
def fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "trimEnd", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21 = False
def fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275422____b9351daa21 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringSearch_179238____55a718a262(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringSearch_179238____55a718a262, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringSearch_179238____55a718a262), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "search", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b = False
def fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, local_t2p_l2447_a7ea26a893_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b"
    if not _by_value:
        local_t2p_l2447_a7ea26a893_0 = local_t2p_l2447_a7ea26a893_0._value if not local_t2p_l2447_a7ea26a893_0._state else local_t2p_l2447_a7ea26a893_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b = True
    try:
        value_2 = local_t2p_l2447_a7ea26a893_0
        value_3 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_2, True)
        value_4 = local_t2p_l2447_a7ea26a893_0
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = local_t2p_l2447_a7ea26a893_0
            return value_7
        else:
            pass
        value_8 = local_t2p_l2447_a7ea26a893_0
        value_9 = value_8.tag
        value_10 = value_9 == 6
        if value_10:
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l2447_a7ea26a893_0
            value_14 = _Cell(value_13)
            value_15 = _Vector([value_14], 1)
            local_t2p_l2448_150f760444_15 = _Cell(value_15)
            value_17 = local_t2p_l2448_150f760444_15
            value_18 = value_17
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_12, value_18, True)
            return value_19
        else:
            pass
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: generic array iterator primitive boxing needs its source object protocol", True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2 = False
def fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2(state, local_t2p_l2455_fb9c441385_0, local_t2p_l2456_4cc45a7726_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2"
    if not _by_value:
        local_t2p_l2455_fb9c441385_0 = local_t2p_l2455_fb9c441385_0._value if not local_t2p_l2455_fb9c441385_0._state else local_t2p_l2455_fb9c441385_0.get()
    global _linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIterator_278332____74cee05de2 = True
    try:
        value_3 = local_t2p_l2455_fb9c441385_0
        value_4 = value_3.tag
        value_5 = value_4 == 5
        if value_5:
            value_6 = local_t2p_l2455_fb9c441385_0
            value_7 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_6, "string", value_7, True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l2455_fb9c441385_0
        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_9, "[Symbol.iterator]", True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_1409278f90
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_12, "string", value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17 = False
def fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state):
    "Generated function: fn_t2p_rt_core_ts_newEntries_303749____42251fbd17"
    global _linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newEntries_303749____42251fbd17 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l2640_114ba95d4a_1 = _Cell(value_1)
        value_3 = local_t2p_l2640_114ba95d4a_1
        value_4 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l2641_2af6a898cf_5 = _Cell(value_5)
        value_7 = local_t2p_l2641_2af6a898cf_5
        value_8 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l2642_8807389f7f_9 = _Cell(value_9)
        value_11 = local_t2p_l2642_8807389f7f_9
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd._empty_0
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Entries_14122____a15426aa6a(value_4, value_8, value_12, 0.0, value_13)
        local_t2p_l2643_b630276fe1_14 = _Cell(value_14)
        value_16 = local_t2p_l2643_b630276fe1_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984 = False
def fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, local_t2p_l2866_fc3f3a72d8_0, local_t2p_l2867_8f9bdcf0d5_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984"
    if not _by_value:
        local_t2p_l2866_fc3f3a72d8_0 = local_t2p_l2866_fc3f3a72d8_0._value if not local_t2p_l2866_fc3f3a72d8_0._state else local_t2p_l2866_fc3f3a72d8_0.get()
        local_t2p_l2867_8f9bdcf0d5_1 = local_t2p_l2867_8f9bdcf0d5_1._value if not local_t2p_l2867_8f9bdcf0d5_1._state else local_t2p_l2867_8f9bdcf0d5_1.get()
    global _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984 = True
    try:
        value_3 = local_t2p_l2866_fc3f3a72d8_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        local_t2p_l2868_b317765c19_4 = value_4
        value_6 = local_t2p_l2868_b317765c19_4
        value_7 = value_6.tag
        value_8 = value_7 == 4
        if value_8:
            value_9 = local_t2p_l2867_8f9bdcf0d5_1
            value_10 = value_9.tag
            value_11 = value_10 == 4
            if value_11:
                value_13 = local_t2p_l2867_8f9bdcf0d5_1
                if value_13.tag != 4:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_14, True)
                value_12 = value_15
            else:
                value_16 = -(1.0)
                value_12 = value_16
            local_t2p_l2869_ddd0305f97_16 = value_12
            value_18 = local_t2p_l2867_8f9bdcf0d5_1
            value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_18, "length", True)
            value_20 = value_19
            if not value_19:
                value_21 = local_t2p_l2869_ddd0305f97_16
                value_22 = value_21 >= 0.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l2869_ddd0305f97_16
                    value_25 = local_t2p_l2868_b317765c19_4
                    if value_25.tag != 4:
                        raise PortableFault(1, None)
                    value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                    value_27 = len(value_26.encode('utf-16-le')) // 2
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_24 < value_29
                    value_23 = value_30
                value_20 = value_23
            return value_20
        else:
            pass
        value_31 = local_t2p_l2868_b317765c19_4
        value_32 = value_31.tag
        value_33 = value_32 != 7
        if value_33:
            return False
        else:
            pass
        value_34 = local_t2p_l2868_b317765c19_4
        if value_34.tag != 7:
            raise PortableFault(1, None)
        value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
        value_38 = _storage._copy_f170232bf178d6(value_37, False)
        local_t2p_l2870_2aee5315ee_38 = value_38
        value_40 = local_t2p_l2870_2aee5315ee_38
        value_41 = _storage._read_tag_f170232bf178d6(value_40, None)
        value_42 = value_41 == 1
        if value_42:
            value_43 = local_t2p_l2868_b317765c19_4
            value_44 = local_t2p_l2867_8f9bdcf0d5_1
            value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_43, value_44, True)
            value_46 = value_45.tag
            value_47 = value_46 != 0
            return value_47
        else:
            pass
        value_48 = local_t2p_l2870_2aee5315ee_38
        value_49 = _storage._read_tag_f170232bf178d6(value_48, None)
        value_50 = value_49 == 30
        value_51 = value_50
        if value_50:
            value_52 = local_t2p_l2867_8f9bdcf0d5_1
            value_53 = value_52.tag
            value_54 = value_53 == 4
            value_51 = value_54
        if value_51:
            value_55 = local_t2p_l2870_2aee5315ee_38
            if value_55.tag != 30:
                raise PortableFault(1, None)
            value_56 = (value_55._payload[1] if type(value_55._payload) is tuple else value_55._payload[1].get())
            value_57 = local_t2p_l2867_8f9bdcf0d5_1
            if value_57.tag != 4:
                raise PortableFault(1, None)
            value_58 = (value_57._payload[0] if type(value_57._payload) is tuple else value_57._payload[0].get())
            value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_56, value_58, True)
            local_t2p_l2871_691a6d4acb_59 = value_59
            value_61 = local_t2p_l2871_691a6d4acb_59
            value_62 = value_61 < 0.0
            if value_62:
                return False
            else:
                pass
            value_63 = local_t2p_l2870_2aee5315ee_38
            if value_63.tag != 30:
                raise PortableFault(1, None)
            value_64 = (value_63._payload[0] if type(value_63._payload) is tuple else value_63._payload[0].get())
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = local_t2p_l2871_691a6d4acb_59
            value_67 = value_66
            if math.isnan(value_67):
                value_67 = 0
            elif math.isinf(value_67):
                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
            else:
                value_67 = int(value_67)
            value_68 = int(value_67) & ((1 << 64) - 1)
            if value_68 < 0 or value_68 >= len(value_65.cells):
                raise PortableFault(1, None)
            value_69 = value_65.cells[value_68]
            value_69 = value_69._value if not value_69._state else value_69.get()
            value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_69, True, True)
            return True
        else:
            pass
        value_71 = local_t2p_l2870_2aee5315ee_38
        value_72 = _storage._read_tag_f170232bf178d6(value_71, None)
        value_73 = value_72 == 3
        if value_73:
            value_74 = local_t2p_l2867_8f9bdcf0d5_1
            value_75 = value_74.tag
            value_76 = value_75 == 4
            if value_76:
                value_78 = local_t2p_l2867_8f9bdcf0d5_1
                if value_78.tag != 4:
                    raise PortableFault(1, None)
                value_79 = (value_78._payload[0] if type(value_78._payload) is tuple else value_78._payload[0].get())
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_79, True)
                value_77 = value_80
            else:
                value_81 = -(1.0)
                value_77 = value_81
            local_t2p_l2872_70ca752c9f_81 = value_77
            value_83 = local_t2p_l2867_8f9bdcf0d5_1
            value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_83, "length", True)
            value_85 = value_84
            if not value_84:
                value_86 = local_t2p_l2872_70ca752c9f_81
                value_87 = value_86 >= 0.0
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l2872_70ca752c9f_81
                    value_90 = local_t2p_l2870_2aee5315ee_38
                    if value_90.tag != 3:
                        raise PortableFault(1, None)
                    value_91 = (value_90._payload[0] if type(value_90._payload) is tuple else value_90._payload[0].get())
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = len(value_92.cells)
                    value_94 = int(value_93) & ((1 << 64) - 1)
                    value_95 = float(value_94)
                    value_96 = value_89 < value_95
                    value_88 = value_96
                value_97 = value_88
                if value_88:
                    value_98 = local_t2p_l2870_2aee5315ee_38
                    if value_98.tag != 3:
                        raise PortableFault(1, None)
                    value_99 = (value_98._payload[1] if type(value_98._payload) is tuple else value_98._payload[1].get())
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = local_t2p_l2872_70ca752c9f_81
                    value_102 = value_101
                    if math.isnan(value_102):
                        value_102 = 0
                    elif math.isinf(value_102):
                        value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                    else:
                        value_102 = int(value_102)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    if value_103 < 0 or value_103 >= len(value_100.cells):
                        raise PortableFault(1, None)
                    value_104 = value_100.cells[value_103]
                    value_104 = value_104._value if not value_104._state else value_104.get()
                    value_97 = value_104
                value_85 = value_97
            if value_85:
                return True
            else:
                pass
        else:
            pass
        value_105 = local_t2p_l2870_2aee5315ee_38
        value_106 = _storage._read_tag_f170232bf178d6(value_105, None)
        value_107 = value_106 == 33
        value_108 = value_107
        if value_107:
            value_109 = local_t2p_l2870_2aee5315ee_38
            if value_109.tag != 33:
                raise PortableFault(1, None)
            value_110 = (value_109._payload[0] if type(value_109._payload) is tuple else value_109._payload[0].get())
            value_111 = local_t2p_l2867_8f9bdcf0d5_1
            value_112 = fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_110, value_111, True)
            value_113 = -(2.0)
            value_114 = value_112 != value_113
            value_108 = value_114
        if value_108:
            value_115 = local_t2p_l2868_b317765c19_4
            value_116 = local_t2p_l2867_8f9bdcf0d5_1
            value_117 = unit_232313f05355.fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959(state, value_115, value_116, False, True)
            return value_117
        else:
            pass
        value_118 = local_t2p_l2868_b317765c19_4
        if value_118.tag != 7:
            raise PortableFault(1, None)
        value_119 = (value_118._payload[0] if type(value_118._payload) is tuple else value_118._payload[0].get())
        value_120 = local_t2p_l2867_8f9bdcf0d5_1
        value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_119, value_120, True)
        local_t2p_l2873_c16f6eaadb_121 = value_121
        value_123 = local_t2p_l2873_c16f6eaadb_121
        value_124 = value_123 >= 0.0
        return value_124
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5 = False
def fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5(state, local_t2p_l2879_a3a324f11c_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5"
    if not _by_value:
        local_t2p_l2879_a3a324f11c_0 = local_t2p_l2879_a3a324f11c_0._value if not local_t2p_l2879_a3a324f11c_0._state else local_t2p_l2879_a3a324f11c_0.get()
    global _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_3e84c00de5 = True
    try:
        value_2 = local_t2p_l2879_a3a324f11c_0
        value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba = False
def fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba(state, local_t2p_l2887_2942209dab_0, local_t2p_l2888_dbea72fed7_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba"
    if not _by_value:
        local_t2p_l2887_2942209dab_0 = local_t2p_l2887_2942209dab_0._value if not local_t2p_l2887_2942209dab_0._state else local_t2p_l2887_2942209dab_0.get()
        local_t2p_l2888_dbea72fed7_1 = local_t2p_l2888_dbea72fed7_1._value if not local_t2p_l2888_dbea72fed7_1._state else local_t2p_l2888_dbea72fed7_1.get()
    global _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba = True
    try:
        value_3 = local_t2p_l2888_dbea72fed7_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_4, True)
        local_t2p_l2889_9fbe72d862_5 = value_5
        value_7 = local_t2p_l2887_2942209dab_0
        value_8 = local_t2p_l2889_9fbe72d862_5
        value_9 = fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_7, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb = False
def fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb(state, local_t2p_l2916_b1498708fd_0, local_t2p_l2917_e0050da074_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb"
    if not _by_value:
        local_t2p_l2917_e0050da074_1 = local_t2p_l2917_e0050da074_1._value if not local_t2p_l2917_e0050da074_1._state else local_t2p_l2917_e0050da074_1.get()
    global _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb, unit_51fda80c043a, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectSetPrototypeOf_331_1ac3cf5dbb = True
    try:
        value_3 = local_t2p_l2917_e0050da074_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2918_61dee35bd0_4 = value_4
        value_6 = local_t2p_l2917_e0050da074_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        local_t2p_l2919_b29aa9998b_7 = value_7
        value_9 = local_t2p_l2918_61dee35bd0_4
        value_10 = value_9.tag
        value_11 = value_10 != 7
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reflect.setPrototypeOf called on non-object", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l2919_b29aa9998b_7
        value_14 = value_13.tag
        value_15 = value_14 != 7
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l2919_b29aa9998b_7
            value_18 = value_17.tag
            value_19 = value_18 != 1
            value_16 = value_19
        if value_16:
            value_20 = local_t2p_l2919_b29aa9998b_7
            value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l2918_61dee35bd0_4
        if value_22.tag != 7:
            raise PortableFault(1, None)
        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
        value_26 = _storage._read_tag_f170232bf178d6(value_25, None)
        value_27 = value_26 == 1
        if value_27:
            value_28 = local_t2p_l2918_61dee35bd0_4
            value_29 = local_t2p_l2919_b29aa9998b_7
            value_30 = fn_t2p_rt_core_ts_proxySetPrototype_261877__93ffa084a8(state, value_28, value_29, True)
            value_31 = value_30
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
            return value_32
        else:
            pass
        value_33 = local_t2p_l2918_61dee35bd0_4
        if value_33.tag != 7:
            raise PortableFault(1, None)
        value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
        value_35 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_34, True)
        value_36 = local_t2p_l2919_b29aa9998b_7
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_35, value_36, True)
        if value_37:
            value_38 = True
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
            return value_39
        else:
            pass
        value_40 = local_t2p_l2918_61dee35bd0_4
        if value_40.tag != 7:
            raise PortableFault(1, None)
        value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
        value_42 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_42 = value_42._value if not value_42._state else value_42.get()
        value_43 = _reference_identity(value_41) == _reference_identity(value_42)
        value_44 = value_43
        if not value_43:
            value_45 = local_t2p_l2918_61dee35bd0_4
            if value_45.tag != 7:
                raise PortableFault(1, None)
            value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[6].get() if value_47._addressed & (1 << 6) else value_47._fields[6])
            value_49 = _storage._read_tag_f170232bf178d6(value_48, None)
            value_50 = value_49 == 35
            value_44 = value_50
        value_51 = value_44
        if not value_44:
            value_52 = local_t2p_l2918_61dee35bd0_4
            if value_52.tag != 7:
                raise PortableFault(1, None)
            value_53 = (value_52._payload[0] if type(value_52._payload) is tuple else value_52._payload[0].get())
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
            value_56 = _storage._read_tag_f170232bf178d6(value_55, None)
            value_57 = value_56 == 36
            value_51 = value_57
        value_58 = value_51
        if not value_51:
            value_59 = local_t2p_l2918_61dee35bd0_4
            if value_59.tag != 7:
                raise PortableFault(1, None)
            value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[9].get() if value_61._addressed & (1 << 9) else value_61._fields[9])
            value_63 = not (value_62)
            value_58 = value_63
        if value_58:
            value_64 = False
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
            return value_65
        else:
            pass
        value_66 = local_t2p_l2919_b29aa9998b_7
        local_t2p_l2920_82316b4fda_66 = _Cell(value_66)
        while True:
            value_68 = local_t2p_l2920_82316b4fda_66._value if not local_t2p_l2920_82316b4fda_66._state else local_t2p_l2920_82316b4fda_66.get()
            value_69 = value_68.tag
            value_70 = value_69 == 7
            value_71 = value_70
            if not value_71:
                break
            try:
                value_72 = local_t2p_l2920_82316b4fda_66._value if not local_t2p_l2920_82316b4fda_66._state else local_t2p_l2920_82316b4fda_66.get()
                value_73 = local_t2p_l2918_61dee35bd0_4
                value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_72, value_73, True)
                if value_74:
                    value_75 = False
                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                    return value_76
                else:
                    pass
                value_77 = local_t2p_l2920_82316b4fda_66._value if not local_t2p_l2920_82316b4fda_66._state else local_t2p_l2920_82316b4fda_66.get()
                if value_77.tag != 7:
                    raise PortableFault(1, None)
                value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                value_81 = _storage._read_tag_f170232bf178d6(value_80, None)
                value_82 = value_81 == 1
                if value_82:
                    raise _Break()
                else:
                    pass
                value_83 = local_t2p_l2920_82316b4fda_66._value if not local_t2p_l2920_82316b4fda_66._state else local_t2p_l2920_82316b4fda_66.get()
                if value_83.tag != 7:
                    raise PortableFault(1, None)
                value_84 = (value_83._payload[0] if type(value_83._payload) is tuple else value_83._payload[0].get())
                value_85 = fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_84, True)
                local_t2p_l2920_82316b4fda_66._value = value_85
                local_t2p_l2920_82316b4fda_66._state = 0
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
        value_86 = None
        try:
            value_88 = local_t2p_l2918_61dee35bd0_4
            if value_88.tag != 7:
                raise PortableFault(1, None)
            value_89 = (value_88._payload[0] if type(value_88._payload) is tuple else value_88._payload[0].get())
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_87 = value_90
        except PortableFault as value_91:
            value_86 = value_91
            value_87 = None
        value_92 = local_t2p_l2919_b29aa9998b_7
        if value_86 is not None:
            raise value_86
        value_87._cell(0).value = value_92
        value_93 = True
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
        return value_94
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a = False
def fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a(state, local_t2p_l2928_99ec78c52f_0, local_t2p_l2929_f30514be7d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a"
    if not _by_value:
        local_t2p_l2929_f30514be7d_1 = local_t2p_l2929_f30514be7d_1._value if not local_t2p_l2929_f30514be7d_1._state else local_t2p_l2929_f30514be7d_1.get()
    global _linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a = True
    try:
        value_3 = local_t2p_l2929_f30514be7d_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2930_23167ebdff_4 = value_4
        value_6 = local_t2p_l2930_23167ebdff_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Object.defineProperties called on non-object", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l2930_23167ebdff_4
        value_11 = local_t2p_l2929_f30514be7d_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959(state, value_10, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d = False
def fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d(state, local_t2p_l3027_adbab67ac9_0, local_t2p_l3028_59a09373aa_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d"
    if not _by_value:
        local_t2p_l3027_adbab67ac9_0 = local_t2p_l3027_adbab67ac9_0._value if not local_t2p_l3027_adbab67ac9_0._state else local_t2p_l3027_adbab67ac9_0.get()
        local_t2p_l3028_59a09373aa_1 = local_t2p_l3028_59a09373aa_1._value if not local_t2p_l3028_59a09373aa_1._state else local_t2p_l3028_59a09373aa_1.get()
    global _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d = True
    try:
        value_3 = local_t2p_l3027_adbab67ac9_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            return True
        else:
            pass
        value_6 = local_t2p_l3027_adbab67ac9_0
        if value_6.tag != 7:
            raise PortableFault(1, None)
        value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = _storage._read_tag_f170232bf178d6(value_9, None)
        value_11 = value_10 == 1
        if value_11:
            value_12 = local_t2p_l3027_adbab67ac9_0
            value_13 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_12, True)
            if value_13:
                return False
            else:
                pass
            value_14 = local_t2p_l3027_adbab67ac9_0
            value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_14, True)
            local_t2p_l3029_6d57fe5591_15 = value_15
            local_t2p_l3030_d0d8ab9b7d_16 = 0.0
            while True:
                value_18 = local_t2p_l3030_d0d8ab9b7d_16
                value_19 = local_t2p_l3029_6d57fe5591_15
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_18 < value_23
                value_25 = value_24
                if not value_25:
                    break
                try:
                    value_26 = local_t2p_l3027_adbab67ac9_0
                    value_27 = local_t2p_l3029_6d57fe5591_15
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l3030_d0d8ab9b7d_16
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
                    value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_26, value_32, True)
                    local_t2p_l3031_e3ebc8b0f0_33 = value_33
                    value_35 = local_t2p_l3031_e3ebc8b0f0_33
                    value_36 = value_35.tag
                    value_37 = value_36 == 0
                    if value_37:
                        raise _Continue()
                    else:
                        pass
                    value_38 = local_t2p_l3031_e3ebc8b0f0_33
                    value_39 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "configurable", True)
                    value_40 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
                    if value_40:
                        return False
                    else:
                        pass
                    value_41 = local_t2p_l3028_59a09373aa_1
                    value_42 = value_41
                    if value_41:
                        value_43 = local_t2p_l3031_e3ebc8b0f0_33
                        value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_43, "writable", True)
                        value_42 = value_44
                    value_45 = value_42
                    if value_42:
                        value_46 = local_t2p_l3031_e3ebc8b0f0_33
                        value_47 = fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "writable", True)
                        value_48 = fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                        value_45 = value_48
                    if value_45:
                        return False
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_49 = local_t2p_l3030_d0d8ab9b7d_16
                    value_50 = value_49 + 1.0
                    local_t2p_l3030_d0d8ab9b7d_16 = value_50
                except _Continue:
                    continue
                except _Break:
                    break
            return True
        else:
            pass
        value_51 = local_t2p_l3027_adbab67ac9_0
        if value_51.tag != 7:
            raise PortableFault(1, None)
        value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[9].get() if value_53._addressed & (1 << 9) else value_53._fields[9])
        if value_54:
            return False
        else:
            pass
        value_55 = local_t2p_l3027_adbab67ac9_0
        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_55, True)
        local_t2p_l3032_3e7ef5a2b5_56 = value_56
        value_58 = local_t2p_l3027_adbab67ac9_0
        if value_58.tag != 7:
            raise PortableFault(1, None)
        value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
        value_62 = _storage._copy_f170232bf178d6(value_61, False)
        local_t2p_l3033_914104506e_62 = value_62
        value_64 = local_t2p_l3033_914104506e_62
        value_65 = _storage._read_tag_f170232bf178d6(value_64, None)
        value_66 = value_65 == 3
        if value_66:
            local_t2p_l3034_9f4bb6f805_66 = 0.0
            while True:
                value_68 = local_t2p_l3034_9f4bb6f805_66
                value_69 = local_t2p_l3033_914104506e_62
                if value_69.tag != 3:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[1] if type(value_69._payload) is tuple else value_69._payload[1].get())
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = len(value_71.cells)
                value_73 = int(value_72) & ((1 << 64) - 1)
                value_74 = float(value_73)
                value_75 = value_68 < value_74
                value_76 = value_75
                if not value_76:
                    break
                try:
                    value_77 = local_t2p_l3033_914104506e_62
                    if value_77.tag != 3:
                        raise PortableFault(1, None)
                    value_78 = (value_77._payload[1] if type(value_77._payload) is tuple else value_77._payload[1].get())
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = local_t2p_l3034_9f4bb6f805_66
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
                    value_84 = value_83
                    if value_83:
                        value_85 = local_t2p_l3033_914104506e_62
                        if value_85.tag != 3:
                            raise PortableFault(1, None)
                        value_86 = (value_85._payload[2] if type(value_85._payload) is tuple else value_85._payload[2].get())
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86._value if not value_86._state else value_86.get()
                        value_88 = (value_87._fields[3].get() if value_87._addressed & (1 << 3) else value_87._fields[3])
                        value_89 = not (value_88)
                        value_90 = value_89
                        if not value_89:
                            value_91 = local_t2p_l3028_59a09373aa_1
                            value_92 = value_91
                            if value_91:
                                value_93 = local_t2p_l3033_914104506e_62
                                if value_93.tag != 3:
                                    raise PortableFault(1, None)
                                value_94 = (value_93._payload[2] if type(value_93._payload) is tuple else value_93._payload[2].get())
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94._value if not value_94._state else value_94.get()
                                value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                value_97 = not (value_96)
                                value_92 = value_97
                            value_90 = value_92
                        value_84 = value_90
                    if value_84:
                        return False
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_98 = local_t2p_l3034_9f4bb6f805_66
                    value_99 = value_98 + 1.0
                    local_t2p_l3034_9f4bb6f805_66 = value_99
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l3035_32874fe6b3_99 = 0.0
        while True:
            value_101 = local_t2p_l3035_32874fe6b3_99
            value_102 = local_t2p_l3032_3e7ef5a2b5_56
            if value_102 is None:
                raise PortableFault(1, None)
            value_103 = value_102._value if not value_102._state else value_102.get()
            value_104 = len(value_103.cells)
            value_105 = int(value_104) & ((1 << 64) - 1)
            value_106 = float(value_105)
            value_107 = value_101 < value_106
            value_108 = value_107
            if not value_108:
                break
            try:
                value_109 = local_t2p_l3032_3e7ef5a2b5_56
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = local_t2p_l3035_32874fe6b3_99
                value_112 = value_111
                if math.isnan(value_112):
                    value_112 = 0
                elif math.isinf(value_112):
                    value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                else:
                    value_112 = int(value_112)
                value_113 = int(value_112) & ((1 << 64) - 1)
                if value_113 < 0 or value_113 >= len(value_110.cells):
                    raise PortableFault(1, None)
                value_114 = value_110.cells[value_113]
                value_114 = value_114._value if not value_114._state else value_114.get()
                local_t2p_l3036_ba51f21126_114 = value_114
                value_116 = local_t2p_l3033_914104506e_62
                value_117 = _storage._read_tag_f170232bf178d6(value_116, None)
                value_118 = value_117 == 30
                value_119 = value_118
                if value_118:
                    value_120 = local_t2p_l3036_ba51f21126_114
                    value_121 = value_120.tag
                    value_122 = value_121 == 4
                    value_119 = value_122
                if value_119:
                    value_123 = local_t2p_l3033_914104506e_62
                    if value_123.tag != 30:
                        raise PortableFault(1, None)
                    value_124 = (value_123._payload[1] if type(value_123._payload) is tuple else value_123._payload[1].get())
                    value_125 = local_t2p_l3036_ba51f21126_114
                    if value_125.tag != 4:
                        raise PortableFault(1, None)
                    value_126 = (value_125._payload[0] if type(value_125._payload) is tuple else value_125._payload[0].get())
                    value_127 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_124, value_126, True)
                    local_t2p_l3037_3ccd2fb82a_127 = value_127
                    value_129 = local_t2p_l3037_3ccd2fb82a_127
                    value_130 = value_129 >= 0.0
                    if value_130:
                        value_131 = local_t2p_l3033_914104506e_62
                        if value_131.tag != 30:
                            raise PortableFault(1, None)
                        value_132 = (value_131._payload[0] if type(value_131._payload) is tuple else value_131._payload[0].get())
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132._value if not value_132._state else value_132.get()
                        value_134 = local_t2p_l3037_3ccd2fb82a_127
                        value_135 = value_134
                        if math.isnan(value_135):
                            value_135 = 0
                        elif math.isinf(value_135):
                            value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                        else:
                            value_135 = int(value_135)
                        value_136 = int(value_135) & ((1 << 64) - 1)
                        if value_136 < 0 or value_136 >= len(value_133.cells):
                            raise PortableFault(1, None)
                        value_137 = value_133.cells[value_136]
                        value_137 = value_137._value if not value_137._state else value_137.get()
                        value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_137, True, True)
                        value_139 = local_t2p_l3028_59a09373aa_1
                        if value_139:
                            return False
                        else:
                            pass
                        raise _Continue()
                    else:
                        pass
                else:
                    pass
                value_140 = local_t2p_l3027_adbab67ac9_0
                if value_140.tag != 7:
                    raise PortableFault(1, None)
                value_141 = (value_140._payload[0] if type(value_140._payload) is tuple else value_140._payload[0].get())
                value_142 = local_t2p_l3036_ba51f21126_114
                value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_141, value_142, True)
                local_t2p_l3038_c15ea71d55_143 = value_143
                value_145 = local_t2p_l3038_c15ea71d55_143
                value_146 = value_145 >= 0.0
                if value_146:
                    value_147 = local_t2p_l3027_adbab67ac9_0
                    if value_147.tag != 7:
                        raise PortableFault(1, None)
                    value_148 = (value_147._payload[0] if type(value_147._payload) is tuple else value_147._payload[0].get())
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150._value if not value_150._state else value_150.get()
                    value_152 = local_t2p_l3038_c15ea71d55_143
                    value_153 = value_152
                    if math.isnan(value_153):
                        value_153 = 0
                    elif math.isinf(value_153):
                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                    else:
                        value_153 = int(value_153)
                    value_154 = int(value_153) & ((1 << 64) - 1)
                    if value_154 < 0 or value_154 >= len(value_151.cells):
                        raise PortableFault(1, None)
                    value_155 = value_151.cells[value_154]
                    value_155 = value_155._value if not value_155._state else value_155.get()
                    local_t2p_l3039_8ad486381d_155 = value_155
                    value_157 = local_t2p_l3039_8ad486381d_155
                    if value_157 is None:
                        raise PortableFault(1, None)
                    value_158 = value_157._value if not value_157._state else value_157.get()
                    value_159 = (value_158._fields[7].get() if value_158._addressed & (1 << 7) else value_158._fields[7])
                    value_160 = value_159
                    if not value_159:
                        value_161 = local_t2p_l3028_59a09373aa_1
                        value_162 = value_161
                        if value_161:
                            value_163 = local_t2p_l3039_8ad486381d_155
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163._value if not value_163._state else value_163.get()
                            value_165 = (value_164._fields[4].get() if value_164._addressed & (1 << 4) else value_164._fields[4])
                            value_166 = not (value_165)
                            value_162 = value_166
                        value_167 = value_162
                        if value_162:
                            value_168 = local_t2p_l3039_8ad486381d_155
                            if value_168 is None:
                                raise PortableFault(1, None)
                            value_169 = value_168._value if not value_168._state else value_168.get()
                            value_170 = (value_169._fields[6].get() if value_169._addressed & (1 << 6) else value_169._fields[6])
                            value_167 = value_170
                        value_160 = value_167
                    if value_160:
                        return False
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_171 = local_t2p_l3035_32874fe6b3_99
                value_172 = value_171 + 1.0
                local_t2p_l3035_32874fe6b3_99 = value_172
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa = False
def fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, local_t2p_l3344_46a6be13f7_0, local_t2p_l3345_f8a30502d6_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa"
    if not _by_value:
        local_t2p_l3344_46a6be13f7_0 = local_t2p_l3344_46a6be13f7_0._value if not local_t2p_l3344_46a6be13f7_0._state else local_t2p_l3344_46a6be13f7_0.get()
        local_t2p_l3345_f8a30502d6_1 = local_t2p_l3345_f8a30502d6_1._value if not local_t2p_l3345_f8a30502d6_1._state else local_t2p_l3345_f8a30502d6_1.get()
    global _linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa = True
    try:
        value_3 = local_t2p_l3344_46a6be13f7_0
        value_4 = local_t2p_l3345_f8a30502d6_1
        value_5 = value_3 + value_4
        local_t2p_l3346_feac028b09_5 = value_5
        value_7 = local_t2p_l3346_feac028b09_5
        value_8 = local_t2p_l3344_46a6be13f7_0
        value_9 = value_7 - value_8
        local_t2p_l3347_982862c29c_9 = value_9
        value_11 = local_t2p_l3346_feac028b09_5
        value_12 = local_t2p_l3344_46a6be13f7_0
        value_13 = local_t2p_l3346_feac028b09_5
        value_14 = local_t2p_l3347_982862c29c_9
        value_15 = value_13 - value_14
        value_16 = value_12 - value_15
        value_17 = local_t2p_l3345_f8a30502d6_1
        value_18 = local_t2p_l3347_982862c29c_9
        value_19 = value_17 - value_18
        value_20 = value_16 + value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(value_11, value_20)
        local_t2p_l3348_9c6f42f660_21 = _Cell(value_21)
        value_23 = local_t2p_l3348_9c6f42f660_21
        value_24 = value_23
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf = False
def fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf(state, local_t2p_l3369_acfb73e2cc_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf"
    if not _by_value:
        local_t2p_l3369_acfb73e2cc_0 = local_t2p_l3369_acfb73e2cc_0._value if not local_t2p_l3369_acfb73e2cc_0._state else local_t2p_l3369_acfb73e2cc_0.get()
    global _linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf, unit_73e301235121, unit_7b3fe7ddb961, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf = True
    try:
        value_2 = local_t2p_l3369_acfb73e2cc_0
        local_t2p_l3370_96cb4c03b2_2 = value_2
        local_t2p_l3371_166bbca1dc_3 = 0.0
        while True:
            value_5 = local_t2p_l3370_96cb4c03b2_2
            value_6 = value_5 > 1.4142135623730951
            value_7 = value_6
            if not value_7:
                break
            try:
                value_8 = local_t2p_l3370_96cb4c03b2_2
                if 2.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                else:
                    value_9 = value_8 / 2.0
                local_t2p_l3370_96cb4c03b2_2 = value_9
                value_10 = local_t2p_l3371_166bbca1dc_3
                value_11 = value_10 + 1.0
                local_t2p_l3371_166bbca1dc_3 = value_11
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
        while True:
            value_12 = local_t2p_l3370_96cb4c03b2_2
            value_13 = value_12 < 0.7071067811865476
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l3370_96cb4c03b2_2
                value_16 = value_15 * 2.0
                local_t2p_l3370_96cb4c03b2_2 = value_16
                value_17 = local_t2p_l3371_166bbca1dc_3
                value_18 = value_17 - 1.0
                local_t2p_l3371_166bbca1dc_3 = value_18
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
        value_19 = local_t2p_l3371_166bbca1dc_3
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_19, True)
        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state)
        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_20, value_21, True)
        local_t2p_l3372_531656af22_22 = value_22
        value_24 = local_t2p_l3370_96cb4c03b2_2
        value_25 = value_24 == 1.0
        if value_25:
            value_26 = local_t2p_l3372_531656af22_22
            return value_26
        else:
            pass
        value_27 = local_t2p_l3370_96cb4c03b2_2
        value_28 = value_27 - 1.0
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_28, True)
        value_30 = local_t2p_l3370_96cb4c03b2_2
        value_31 = fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_30, 1.0, True)
        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, value_29, value_31, True)
        local_t2p_l3373_b24b03fb94_32 = value_32
        value_34 = local_t2p_l3373_b24b03fb94_32
        value_35 = local_t2p_l3373_b24b03fb94_32
        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_34, value_35, True)
        local_t2p_l3374_81d8bdd079_36 = value_36
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, 0.0, True)
        local_t2p_l3375_6890180c13_38 = _Cell(value_38)
        local_t2p_l3376_4739abbcce_39 = 45.0
        while True:
            value_41 = local_t2p_l3376_4739abbcce_39
            value_42 = value_41 >= 1.0
            value_43 = value_42
            if not value_43:
                break
            try:
                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, 2.0, True)
                value_45 = local_t2p_l3376_4739abbcce_39
                value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_45, True)
                value_47 = unit_73e301235121.fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, value_44, value_46, True)
                value_48 = local_t2p_l3374_81d8bdd079_36
                value_49 = local_t2p_l3375_6890180c13_38._value if not local_t2p_l3375_6890180c13_38._state else local_t2p_l3375_6890180c13_38.get()
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_48, value_49, True)
                value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_47, value_50, True)
                local_t2p_l3375_6890180c13_38._value = value_51
                local_t2p_l3375_6890180c13_38._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_52 = local_t2p_l3376_4739abbcce_39
                value_53 = value_52 - 2.0
                local_t2p_l3376_4739abbcce_39 = value_53
            except _Continue:
                continue
            except _Break:
                break
        value_54 = local_t2p_l3372_531656af22_22
        value_55 = local_t2p_l3373_b24b03fb94_32
        value_56 = local_t2p_l3375_6890180c13_38._value if not local_t2p_l3375_6890180c13_38._state else local_t2p_l3375_6890180c13_38.get()
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_55, value_56, True)
        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_54, value_57, True)
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053 = False
def fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053(state, local_t2p_l3432_b567047241_0, local_t2p_l3433_3dfeed0be0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053"
    if not _by_value:
        local_t2p_l3432_b567047241_0 = local_t2p_l3432_b567047241_0._value if not local_t2p_l3432_b567047241_0._state else local_t2p_l3432_b567047241_0.get()
        local_t2p_l3433_3dfeed0be0_1 = local_t2p_l3433_3dfeed0be0_1._value if not local_t2p_l3433_3dfeed0be0_1._state else local_t2p_l3433_3dfeed0be0_1.get()
    global _linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053, unit_51fda80c043a, unit_524762336638, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053 = True
    try:
        value_3 = local_t2p_l3432_b567047241_0
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, value_3, "toFixed", True)
        local_t2p_l3434_2dadb68442_4 = value_4
        value_6 = local_t2p_l3433_3dfeed0be0_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        local_t2p_l3435_16ace346fe_8 = value_8
        value_10 = local_t2p_l3435_16ace346fe_8
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l3435_16ace346fe_8
            value_14 = value_13 > 100.0
            value_12 = value_14
        if value_12:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_15, "toFixed() digits argument must be between 0 and 100", True)
            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_16, True)
            return value_17
        else:
            pass
        value_18 = local_t2p_l3434_2dadb68442_4
        value_19 = value_18 < 0.0
        if value_19:
            value_21 = local_t2p_l3434_2dadb68442_4
            value_22 = -(value_21)
            value_20 = value_22
        else:
            value_23 = local_t2p_l3434_2dadb68442_4
            value_20 = value_23
        local_t2p_l3436_7659c0dd3a_23 = value_20
        value_25 = local_t2p_l3436_7659c0dd3a_23
        value_26 = local_t2p_l3436_7659c0dd3a_23
        value_27 = value_25 != value_26
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l3436_7659c0dd3a_23
            value_30 = value_29 >= 1e21
            value_28 = value_30
        if value_28:
            value_31 = local_t2p_l3434_2dadb68442_4
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_33, True)
            value_35 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            return value_36
        else:
            pass
        value_37 = local_t2p_l3435_16ace346fe_8
        local_t2p_l3437_6e9effaa11_37 = value_37
        while True:
            value_39 = local_t2p_l3436_7659c0dd3a_23
            value_40 = value_39 >= 9007199254740992.0
            value_41 = value_40
            if not value_41:
                break
            try:
                value_42 = local_t2p_l3436_7659c0dd3a_23
                if 2.0 == 0.0:
                    value_43 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, 2.0))
                else:
                    value_43 = value_42 / 2.0
                local_t2p_l3436_7659c0dd3a_23 = value_43
                value_44 = local_t2p_l3437_6e9effaa11_37
                value_45 = value_44 + 1.0
                local_t2p_l3437_6e9effaa11_37 = value_45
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
        while True:
            value_46 = local_t2p_l3436_7659c0dd3a_23
            if 1.0 == 0.0:
                value_47 = float('nan')
            else:
                try:
                    value_47 = math.fmod(value_46, 1.0)
                except ValueError:
                    value_47 = float('nan')
            value_48 = value_47 != 0.0
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = local_t2p_l3436_7659c0dd3a_23
                value_51 = value_50 * 2.0
                local_t2p_l3436_7659c0dd3a_23 = value_51
                value_52 = local_t2p_l3437_6e9effaa11_37
                value_53 = value_52 - 1.0
                local_t2p_l3437_6e9effaa11_37 = value_53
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
        value_54 = local_t2p_l3436_7659c0dd3a_23
        value_55 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_54, True)
        local_t2p_l3438_7e72767801_55 = _Cell(value_55)
        local_t2p_l3439_52c1a563ac_56 = 0.0
        while True:
            value_58 = local_t2p_l3439_52c1a563ac_56
            value_59 = local_t2p_l3435_16ace346fe_8
            value_60 = value_58 < value_59
            value_61 = value_60
            if not value_61:
                break
            try:
                value_62 = local_t2p_l3438_7e72767801_55._value if not local_t2p_l3438_7e72767801_55._state else local_t2p_l3438_7e72767801_55.get()
                value_63 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_62, 5.0, 0.0, True)
                local_t2p_l3438_7e72767801_55._value = value_63
                local_t2p_l3438_7e72767801_55._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l3439_52c1a563ac_56
                value_65 = value_64 + 1.0
                local_t2p_l3439_52c1a563ac_56 = value_65
            except _Continue:
                continue
            except _Break:
                break
        value_66 = local_t2p_l3437_6e9effaa11_37
        value_67 = value_66 < 0.0
        if value_67:
            value_68 = _Cell(1.0)
            value_69 = _Vector([value_68], 1)
            local_t2p_l3440_f3d3d34c4e_69 = _Cell(value_69)
            value_71 = local_t2p_l3440_f3d3d34c4e_69
            value_72 = value_71
            value_73 = local_t2p_l3437_6e9effaa11_37
            value_74 = -(value_73)
            value_75 = value_74 - 1.0
            value_76 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_72, value_75, True)
            local_t2p_l3441_0678027da0_76 = value_76
            value_78 = local_t2p_l3438_7e72767801_55._value if not local_t2p_l3438_7e72767801_55._state else local_t2p_l3438_7e72767801_55.get()
            value_79 = local_t2p_l3441_0678027da0_76
            value_80 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_78, value_79, True)
            value_81 = local_t2p_l3437_6e9effaa11_37
            value_82 = -(value_81)
            value_83 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, value_80, value_82, True)
            local_t2p_l3438_7e72767801_55._value = value_83
            local_t2p_l3438_7e72767801_55._state = 0
        else:
            value_84 = local_t2p_l3438_7e72767801_55._value if not local_t2p_l3438_7e72767801_55._state else local_t2p_l3438_7e72767801_55.get()
            value_85 = local_t2p_l3437_6e9effaa11_37
            value_86 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_84, value_85, True)
            local_t2p_l3438_7e72767801_55._value = value_86
            local_t2p_l3438_7e72767801_55._state = 0
        value_87 = local_t2p_l3438_7e72767801_55._value if not local_t2p_l3438_7e72767801_55._state else local_t2p_l3438_7e72767801_55.get()
        value_88 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, value_87, 10.0, True)
        local_t2p_l3442_1323d90cc9_88 = value_88
        value_90 = local_t2p_l3434_2dadb68442_4
        value_91 = value_90 < 0.0
        if value_91:
            value_92 = "-"
        else:
            value_92 = ""
        local_t2p_l3443_b18d8a1614_92 = value_92
        value_94 = local_t2p_l3442_1323d90cc9_88
        if value_94 is None:
            raise PortableFault(1, None)
        value_95 = value_94._value if not value_94._state else value_94.get()
        value_96 = len(value_95.cells)
        value_97 = int(value_96) & ((1 << 64) - 1)
        value_98 = float(value_97)
        value_99 = local_t2p_l3435_16ace346fe_8
        value_100 = value_98 > value_99
        if value_100:
            value_101 = 0.0
        else:
            value_102 = local_t2p_l3442_1323d90cc9_88
            if value_102 is None:
                raise PortableFault(1, None)
            value_103 = value_102._value if not value_102._state else value_102.get()
            value_104 = len(value_103.cells)
            value_105 = int(value_104) & ((1 << 64) - 1)
            value_106 = float(value_105)
            value_107 = local_t2p_l3435_16ace346fe_8
            value_108 = value_106 - value_107
            value_109 = value_108 - 1.0
            value_101 = value_109
        local_t2p_l3444_f1d2d15340_109 = value_101
        while True:
            value_111 = local_t2p_l3444_f1d2d15340_109
            value_112 = local_t2p_l3442_1323d90cc9_88
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = len(value_113.cells)
            value_115 = int(value_114) & ((1 << 64) - 1)
            value_116 = float(value_115)
            value_117 = value_111 < value_116
            value_118 = value_117
            if not value_118:
                break
            try:
                value_119 = local_t2p_l3444_f1d2d15340_109
                value_120 = local_t2p_l3442_1323d90cc9_88
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = len(value_121.cells)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = float(value_123)
                value_125 = local_t2p_l3435_16ace346fe_8
                value_126 = value_124 - value_125
                value_127 = value_119 == value_126
                if value_127:
                    value_128 = local_t2p_l3443_b18d8a1614_92
                    value_129 = value_128 + "."
                    local_t2p_l3443_b18d8a1614_92 = value_129
                else:
                    pass
                value_130 = local_t2p_l3443_b18d8a1614_92
                value_131 = local_t2p_l3444_f1d2d15340_109
                value_132 = value_131 < 0.0
                if value_132:
                    value_133 = "0"
                else:
                    value_134 = local_t2p_l3442_1323d90cc9_88
                    if value_134 is None:
                        raise PortableFault(1, None)
                    value_135 = value_134._value if not value_134._state else value_134.get()
                    value_136 = local_t2p_l3444_f1d2d15340_109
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
                    value_140 = value_139
                    if math.isnan(value_140):
                        value_140 = 0
                    elif math.isinf(value_140):
                        value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                    else:
                        value_140 = int(value_140)
                    value_141 = int(value_140) & ((1 << 64) - 1)
                    if value_141 < 0 or value_141 >= len("0123456789"):
                        raise PortableFault(1, None)
                    value_142 = "0123456789"[value_141]
                    value_133 = value_142
                value_143 = value_130 + value_133
                local_t2p_l3443_b18d8a1614_92 = value_143
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_144 = local_t2p_l3444_f1d2d15340_109
                value_145 = value_144 + 1.0
                local_t2p_l3444_f1d2d15340_109 = value_145
            except _Continue:
                continue
            except _Break:
                break
        value_146 = local_t2p_l3443_b18d8a1614_92
        value_147 = value_146
        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
        return value_148
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d = False
def fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d(state, local_t2p_l3451_d935fdf43f_0, local_t2p_l3452_c8393e8ce0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d"
    if not _by_value:
        local_t2p_l3452_c8393e8ce0_1 = local_t2p_l3452_c8393e8ce0_1._value if not local_t2p_l3452_c8393e8ce0_1._state else local_t2p_l3452_c8393e8ce0_1.get()
    global _linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d = True
    try:
        value_3 = local_t2p_l3452_c8393e8ce0_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3453_36e3b45c01_4 = value_4
        value_6 = local_t2p_l3453_36e3b45c01_4
        value_7 = value_6.tag
        value_8 = value_7 == 3
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l3453_36e3b45c01_4
            if value_10.tag != 3:
                raise PortableFault(1, None)
            value_11 = (value_10._payload[0] if type(value_10._payload) is tuple else value_10._payload[0].get())
            value_12 = local_t2p_l3453_36e3b45c01_4
            if value_12.tag != 3:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = value_11 != value_13
            value_9 = value_14
        value_15 = value_9
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de = False
def fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, local_t2p_l3528_9cb06596b3_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de"
    if not _by_value:
        local_t2p_l3528_9cb06596b3_0 = local_t2p_l3528_9cb06596b3_0._value if not local_t2p_l3528_9cb06596b3_0._state else local_t2p_l3528_9cb06596b3_0.get()
    global _linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de, unit_3d0c4d3b503e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de = True
    try:
        value_2 = local_t2p_l3528_9cb06596b3_0
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_2, True)
        local_t2p_l3529_5a998bea3f_3 = value_3
        value_5 = local_t2p_l3529_5a998bea3f_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_7, True)
        value_9 = None
        try:
            value_11 = local_t2p_l3529_5a998bea3f_3
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_9 is not None:
            raise value_9
        value_10._cell(0).value = value_14
        value_15 = None
        try:
            value_17 = local_t2p_l3529_5a998bea3f_3
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        if value_15 is not None:
            raise value_15
        value_16._cell(3).value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb = False
def fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb(state, local_t2p_l3530_97c4372161_0, local_t2p_l3531_6901c8c4f6_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb"
    if not _by_value:
        local_t2p_l3530_97c4372161_0 = local_t2p_l3530_97c4372161_0._value if not local_t2p_l3530_97c4372161_0._state else local_t2p_l3530_97c4372161_0.get()
        local_t2p_l3531_6901c8c4f6_1 = local_t2p_l3531_6901c8c4f6_1._value if not local_t2p_l3531_6901c8c4f6_1._state else local_t2p_l3531_6901c8c4f6_1.get()
    global _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb, unit_51fda80c043a, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_403486___0ac94593bb = True
    try:
        value_3 = local_t2p_l3530_97c4372161_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l3532_2f2c2e7d45_4 = value_4
        value_6 = _Vector([], 0)
        local_t2p_l3533_c798d17733_6 = _Cell(value_6)
        value_8 = local_t2p_l3533_c798d17733_6
        value_9 = value_8
        local_t2p_l3534_16c797a44f_9 = value_9
        value_11 = local_t2p_l3531_6901c8c4f6_1
        local_t2p_l3535_8cdb4e2d8a_11 = value_11
        while True:
            value_13 = local_t2p_l3535_8cdb4e2d8a_11
            value_14 = local_t2p_l3532_2f2c2e7d45_4
            value_15 = value_13 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l3534_16c797a44f_9
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l3530_97c4372161_0
                value_20 = local_t2p_l3535_8cdb4e2d8a_11
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_19, value_20, True)
                value_22 = value_18.capacity
                try:
                    value_18.cells.append(_Cell(value_21))
                    value_23 = len(value_18.cells)
                    value_18.capacity = value_22 if value_23 <= value_22 else max(value_23, max(1, value_22 * 2))
                    if value_18.capacity != value_22:
                        value_18.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_24 = local_t2p_l3535_8cdb4e2d8a_11
                value_25 = value_24 + 1.0
                local_t2p_l3535_8cdb4e2d8a_11 = value_25
            except _Continue:
                continue
            except _Break:
                break
        value_26 = local_t2p_l3534_16c797a44f_9
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_26, True)
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2 = False
def fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2(state, local_t2p_l3556_609aa072bd_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2"
    if not _by_value:
        local_t2p_l3556_609aa072bd_0 = local_t2p_l3556_609aa072bd_0._value if not local_t2p_l3556_609aa072bd_0._state else local_t2p_l3556_609aa072bd_0.get()
    global _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2 = True
    try:
        local_t2p_l3557_9f20ba3c7f_1 = 0.0
        while True:
            value_3 = local_t2p_l3557_9f20ba3c7f_1
            value_4 = state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f
            value_4 = value_4._value if not value_4._state else value_4.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = value_3 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l3557_9f20ba3c7f_1
                value_14 = value_13
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_16 = value_12.cells[value_15]
                value_16 = value_16._value if not value_16._state else value_16.get()
                value_17 = local_t2p_l3556_609aa072bd_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_18 = value_16.invoke(value_17)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_19 = local_t2p_l3557_9f20ba3c7f_1
                value_20 = value_19 + 1.0
                local_t2p_l3557_9f20ba3c7f_1 = value_20
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf(state, local_t2p_l3590_a41735fff0_0, local_t2p_l3591_6edc6adfc7_1, local_t2p_l3592_c1b0930991_2, local_t2p_l3593_4711776dfb_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf"
    if not _by_value:
        local_t2p_l3590_a41735fff0_0 = local_t2p_l3590_a41735fff0_0._value if not local_t2p_l3590_a41735fff0_0._state else local_t2p_l3590_a41735fff0_0.get()
        local_t2p_l3591_6edc6adfc7_1 = local_t2p_l3591_6edc6adfc7_1._value if not local_t2p_l3591_6edc6adfc7_1._state else local_t2p_l3591_6edc6adfc7_1.get()
        local_t2p_l3592_c1b0930991_2 = local_t2p_l3592_c1b0930991_2._value if not local_t2p_l3592_c1b0930991_2._state else local_t2p_l3592_c1b0930991_2.get()
    try:
        value_5 = local_t2p_l3590_a41735fff0_0
        value_6 = local_t2p_l3591_6edc6adfc7_1
        value_7 = local_t2p_l3592_c1b0930991_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_8 = value_5.invoke(value_6, value_7)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_indexedCollections_28171__8583dd449d(state):
    "Generated function: fn_t2p_rt_core_ts_indexedCollections_28171__8583dd449d"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7 = False
def fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7(state):
    "Generated function: fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7"
    global _linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stackSetter_107487___init_b7a5928cb7 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc = False
def fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc(state):
    "Generated function: fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc"
    global _linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b = False
def fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b(state):
    "Generated function: fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b"
    global _linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = ""
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = _Cell(value_5)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_6])
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3 = False
def fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3 = True
    try:
        value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275020____23d441593d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a = False
def fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275534_done___ini_9ddaa7d40a = True
    try:
        value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275534____87e064a342(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff = False
def fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_275650_done___ini_dac906b7ff = True
    try:
        value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275650____ec7f35689d(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711 = False
def fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711(state):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711"
    global _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mapIteratorPrototype_2768_89ecd3a711 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_1, True)
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_realmJobCursor_404596___i_e9a6de5430(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_realmJobCursor_404596___i_e9a6de5430"
    _leaf_result = None
    _leaf_result = 0.0
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e = False
def fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e = True
    try:
        value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b = False
def fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b = True
    try:
        value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
