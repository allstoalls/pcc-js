# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f = False
def fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f(state, local_t2p_l410_988862de5b_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f"
    if not _by_value:
        local_t2p_l410_988862de5b_0 = local_t2p_l410_988862de5b_0._value if not local_t2p_l410_988862de5b_0._state else local_t2p_l410_988862de5b_0.get()
    global _linked_fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f, unit_4d89f1d7a209, unit_73e301235121, unit_8464c6923070, unit_d79bc5f7d0bd, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f = True
    try:
        value_2 = local_t2p_l410_988862de5b_0
        value_3 = unit_8464c6923070.fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894(state, value_2, True)
        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_3, True)
        local_t2p_l411_d1da75cbbd_4 = value_4
        value_6 = local_t2p_l411_d1da75cbbd_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        value_11 = value_10 == 0.0
        if value_11:
            value_12 = "(?:)"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            return value_13
        else:
            pass
        value_14 = _Vector([], 0)
        local_t2p_l412_d6f2a82f83_14 = _Cell(value_14)
        value_16 = local_t2p_l412_d6f2a82f83_14
        value_17 = value_16
        local_t2p_l413_db0194291d_17 = value_17
        local_t2p_l414_2e85eb511f_18 = False
        local_t2p_l415_301f0c8f2d_19 = False
        local_t2p_l416_80449e707c_20 = 0.0
        while True:
            value_22 = local_t2p_l416_80449e707c_20
            value_23 = local_t2p_l411_d1da75cbbd_4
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
                value_30 = local_t2p_l411_d1da75cbbd_4
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l416_80449e707c_20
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
                local_t2p_l417_d86c330bbb_35 = value_35
                value_37 = local_t2p_l417_d86c330bbb_35
                value_38 = value_37 == 10.0
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l417_d86c330bbb_35
                    value_41 = value_40 == 13.0
                    value_39 = value_41
                value_42 = value_39
                if not value_39:
                    value_43 = local_t2p_l417_d86c330bbb_35
                    value_44 = value_43 == 8232.0
                    value_42 = value_44
                value_45 = value_42
                if not value_42:
                    value_46 = local_t2p_l417_d86c330bbb_35
                    value_47 = value_46 == 8233.0
                    value_45 = value_47
                if value_45:
                    value_48 = local_t2p_l414_2e85eb511f_18
                    value_49 = not (value_48)
                    if value_49:
                        value_50 = local_t2p_l413_db0194291d_17
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = value_51.capacity
                        try:
                            value_51.cells.append(_Cell(92.0))
                            value_53 = len(value_51.cells)
                            value_51.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                            if value_51.capacity != value_52:
                                value_51.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                    value_54 = local_t2p_l413_db0194291d_17
                    value_55 = local_t2p_l417_d86c330bbb_35
                    value_56 = value_55 == 10.0
                    if value_56:
                        value_57 = "n"
                    else:
                        value_58 = local_t2p_l417_d86c330bbb_35
                        value_59 = value_58 == 13.0
                        if value_59:
                            value_60 = "r"
                        else:
                            value_61 = local_t2p_l417_d86c330bbb_35
                            value_62 = value_61 == 8232.0
                            if value_62:
                                value_63 = "u2028"
                            else:
                                value_63 = "u2029"
                            value_60 = value_63
                        value_57 = value_60
                    value_64 = value_57.encode('utf-16-le')
                    def value_65(raw):
                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                    value_66 = value_65(value_64)
                    local_t2p_l418_86f5d81ddc_66 = _Cell(value_66)
                    value_68 = local_t2p_l418_86f5d81ddc_66
                    value_69 = value_68
                    value_70 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_54, value_69, True)
                    local_t2p_l414_2e85eb511f_18 = False
                else:
                    value_71 = local_t2p_l417_d86c330bbb_35
                    value_72 = value_71 == 47.0
                    value_73 = value_72
                    if value_72:
                        value_74 = local_t2p_l414_2e85eb511f_18
                        value_75 = not (value_74)
                        value_73 = value_75
                    value_76 = value_73
                    if value_73:
                        value_77 = local_t2p_l415_301f0c8f2d_19
                        value_78 = not (value_77)
                        value_76 = value_78
                    if value_76:
                        value_79 = local_t2p_l413_db0194291d_17
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = value_80.capacity
                        try:
                            value_80.cells.append(_Cell(92.0))
                            value_82 = len(value_80.cells)
                            value_80.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                            if value_80.capacity != value_81:
                                value_80.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                    value_83 = local_t2p_l413_db0194291d_17
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_85 = local_t2p_l417_d86c330bbb_35
                    value_86 = value_84.capacity
                    try:
                        value_84.cells.append(_Cell(value_85))
                        value_87 = len(value_84.cells)
                        value_84.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                        if value_84.capacity != value_86:
                            value_84.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_88 = local_t2p_l414_2e85eb511f_18
                    value_89 = not (value_88)
                    value_90 = value_89
                    if value_89:
                        value_91 = local_t2p_l417_d86c330bbb_35
                        value_92 = value_91 == 91.0
                        value_90 = value_92
                    if value_90:
                        local_t2p_l415_301f0c8f2d_19 = True
                    else:
                        pass
                    value_93 = local_t2p_l414_2e85eb511f_18
                    value_94 = not (value_93)
                    value_95 = value_94
                    if value_94:
                        value_96 = local_t2p_l417_d86c330bbb_35
                        value_97 = value_96 == 93.0
                        value_95 = value_97
                    if value_95:
                        local_t2p_l415_301f0c8f2d_19 = False
                    else:
                        pass
                    value_98 = local_t2p_l414_2e85eb511f_18
                    value_99 = not (value_98)
                    value_100 = value_99
                    if value_99:
                        value_101 = local_t2p_l417_d86c330bbb_35
                        value_102 = value_101 == 92.0
                        value_100 = value_102
                    local_t2p_l414_2e85eb511f_18 = value_100
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_103 = local_t2p_l416_80449e707c_20
                value_104 = value_103 + 1.0
                local_t2p_l416_80449e707c_20 = value_104
            except _Continue:
                continue
            except _Break:
                break
        value_105 = local_t2p_l413_db0194291d_17
        value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, value_105, True)
        return value_106
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22 = False
def fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22(state, local_t2p_l517_0d317d136f_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22"
    if not _by_value:
        local_t2p_l517_0d317d136f_0 = local_t2p_l517_0d317d136f_0._value if not local_t2p_l517_0d317d136f_0._state else local_t2p_l517_0d317d136f_0.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22 = True
    try:
        value_2 = local_t2p_l517_0d317d136f_0
        value_3 = fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state)
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15(state, value_2, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba = False
def fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba(state, local_t2p_l539_8d81df9e6d_0, local_t2p_l540_bee0969299_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba"
    if not _by_value:
        local_t2p_l539_8d81df9e6d_0 = local_t2p_l539_8d81df9e6d_0._value if not local_t2p_l539_8d81df9e6d_0._state else local_t2p_l539_8d81df9e6d_0.get()
        local_t2p_l540_bee0969299_1 = local_t2p_l540_bee0969299_1._value if not local_t2p_l540_bee0969299_1._state else local_t2p_l540_bee0969299_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba = True
    try:
        value_3 = local_t2p_l540_bee0969299_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l540_bee0969299_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = 0.0
            if math.isnan(value_12):
                value_12 = 0
            elif math.isinf(value_12):
                value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
            else:
                value_12 = int(value_12)
            value_13 = int(value_12) & ((1 << 64) - 1)
            if value_13 < 0 or value_13 >= len(value_11.cells):
                raise PortableFault(1, None)
            value_14 = value_11.cells[value_13]
            value_14 = value_14._value if not value_14._state else value_14.get()
            value_9 = value_14
        else:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_9 = value_15
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_9, True)
        local_t2p_l541_21c83f85b0_16 = value_16
        value_18 = local_t2p_l539_8d81df9e6d_0
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "lastIndex", True)
        local_t2p_l542_38d677de85_19 = value_19
        value_21 = 0.0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
        local_t2p_l543_2f6cc98940_22 = value_22
        value_24 = local_t2p_l542_38d677de85_19
        value_25 = local_t2p_l543_2f6cc98940_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_24, value_25, True)
        value_27 = not (value_26)
        if value_27:
            value_28 = local_t2p_l539_8d81df9e6d_0
            value_29 = local_t2p_l543_2f6cc98940_22
            value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_28, "lastIndex", value_29, True)
        else:
            pass
        value_31 = local_t2p_l539_8d81df9e6d_0
        value_32 = local_t2p_l541_21c83f85b0_16
        value_33 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_31, value_32, True)
        local_t2p_l544_4bfd037262_33 = value_33
        value_35 = local_t2p_l539_8d81df9e6d_0
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "lastIndex", True)
        value_37 = local_t2p_l542_38d677de85_19
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_36, value_37, True)
        value_39 = not (value_38)
        if value_39:
            value_40 = local_t2p_l539_8d81df9e6d_0
            value_41 = local_t2p_l542_38d677de85_19
            value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_40, "lastIndex", value_41, True)
        else:
            pass
        value_43 = local_t2p_l544_4bfd037262_33
        value_44 = value_43.tag
        value_45 = value_44 == 1
        if value_45:
            value_46 = -(1.0)
            value_47 = value_46
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
            return value_48
        else:
            pass
        value_49 = local_t2p_l544_4bfd037262_33
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "index", True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4 = False
def fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4"
    if not _by_value:
        local_t2p_l650_18d74559bc_0 = local_t2p_l650_18d74559bc_0._value if not local_t2p_l650_18d74559bc_0._state else local_t2p_l650_18d74559bc_0.get()
        local_t2p_l651_34cfb1359f_1 = local_t2p_l651_34cfb1359f_1._value if not local_t2p_l651_34cfb1359f_1._state else local_t2p_l651_34cfb1359f_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4 = True
    try:
        value_3 = local_t2p_l651_34cfb1359f_1
        value_4 = local_t2p_l651_34cfb1359f_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_5, True)
        value_7 = unit_efc399a19347.fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb(state, value_3, value_6, True)
        local_t2p_l652_5894f26a25_7 = value_7
        value_9 = local_t2p_l650_18d74559bc_0
        value_10 = value_9.tag
        value_11 = value_10 == 7
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l652_5894f26a25_7
            value_14 = value_13.tag
            value_15 = value_14 == 7
            value_12 = value_15
        if value_12:
            value_16 = None
            try:
                value_18 = local_t2p_l650_18d74559bc_0
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_17 = value_20
            except PortableFault as value_21:
                value_16 = value_21
                value_17 = None
            value_22 = local_t2p_l652_5894f26a25_7
            if value_22.tag != 7:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
            value_26 = _storage._copy_f170232bf178d6(value_25, False)
            if value_16 is not None:
                raise value_16
            value_17._cell(6).value = _storage._store_f170232bf178d6(value_17._cell(6).value, value_26)
            value_27 = local_t2p_l650_18d74559bc_0
            if value_27.tag != 7:
                raise PortableFault(1, None)
            value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
            value_29 = local_t2p_l652_5894f26a25_7
            if value_29.tag != 7:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
            value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_28, value_32, True)
            value_34 = local_t2p_l650_18d74559bc_0
            return value_34
        else:
            pass
        value_35 = local_t2p_l652_5894f26a25_7
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe = False
def fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe, unit_4fb770ef35bb, unit_51fda80c043a, unit_5a6dc32cde16, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpGlobalCache_1756__14bc3b6641
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7), (state, ))
            value_5 = value_4()
            def value_6():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_6()
                return _Function(fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_regExpConstruct_67305___2583b613b4), (state, ))
            value_7 = value_6()
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "RegExp", 2.0, value_5, value_7, True)
            local_t2p_l653_07b27e793e_8 = value_8
            value_10 = local_t2p_l653_07b27e793e_8
            value_11 = value_10.tag
            value_12 = value_11 == 7
            if value_12:
                value_13 = local_t2p_l653_07b27e793e_8
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                value_15 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
                value_15 = value_15._value if not value_15._state else value_15.get()
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_16,))
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_14, "prototype", value_17, False, False, False, True)
                value_19 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
                value_19 = value_19._value if not value_19._state else value_19.get()
                value_20 = local_t2p_l653_07b27e793e_8
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_19, "constructor", value_20, False, True, True, True)
            else:
                pass
            value_22 = local_t2p_l653_07b27e793e_8
            value_23 = value_22.tag
            value_24 = value_23 == 7
            if value_24:
                value_25 = local_t2p_l653_07b27e793e_8
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_26, "RegExp", True)
            else:
                pass
            value_28 = local_t2p_l653_07b27e793e_8
            state.global_t2p_rt_regexp_ts_regExpGlobalCache_1756__14bc3b6641.value = value_28
            value_29 = local_t2p_l653_07b27e793e_8
            value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_29, True)
        else:
            pass
        value_31 = state.global_t2p_rt_regexp_ts_regExpGlobalCache_1756__14bc3b6641
        value_31 = value_31._value if not value_31._state else value_31.get()
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9 = False
def fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9, unit_232313f05355, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "test", 1.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "test", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012 = False
def fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012, unit_232313f05355, unit_5a6dc32cde16, unit_881de94e997a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toString", 0.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "toString", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972 = False
def fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972, unit_232313f05355, unit_5a6dc32cde16, unit_8464c6923070, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "split", True)
        def value_3():
            def invoke(argument0, argument1):
                return unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933, invoke, clone, state._function_code(unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.split]", 2.0, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_1, value_2, value_5, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7 = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7(state, local_t2p_l654_678a640f03_0, local_t2p_l655_353af15445_1, local_t2p_l656_cd98ff9fb5_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7"
    if not _by_value:
        local_t2p_l654_678a640f03_0 = local_t2p_l654_678a640f03_0._value if not local_t2p_l654_678a640f03_0._state else local_t2p_l654_678a640f03_0.get()
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_ea7d341df42a, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7 = True
    try:
        value_4 = local_t2p_l654_678a640f03_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        if value_6:
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Generator is already running", True)
            raise _Return(value_7)
        else:
            pass
        value_8 = local_t2p_l654_678a640f03_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        if value_10:
            value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_12 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b(state, value_11, True, True)
            raise _Return(value_12)
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l654_678a640f03_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(5).value = True
        value_18 = None
        try:
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l654_678a640f03_0
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                if value_20 is not None:
                    raise value_20
                value_21._cell(4).value = True
                value_25 = local_t2p_l654_678a640f03_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                value_28 = local_t2p_l654_678a640f03_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                value_31 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_27, value_30, True)
                local_t2p_l657_7d4f4a1a81_31 = value_31
                value_33 = local_t2p_l657_7d4f4a1a81_31
                value_34 = value_33.tag
                value_35 = value_34 == 1
                if value_35:
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_37 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b(state, value_36, True, True)
                    raise _Return(value_37)
                else:
                    pass
                value_38 = local_t2p_l654_678a640f03_0
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                if value_40:
                    value_41 = local_t2p_l657_7d4f4a1a81_31
                    value_42 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_41, True)
                    value_43 = value_42 == ""
                    if value_43:
                        def value_44():
                            nonlocal local_t2p_l654_678a640f03_0
                            value_45 = local_t2p_l654_678a640f03_0
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45._value if not value_45._state else value_45.get()
                            value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                            value_48 = value_47.encode('utf-16-le')
                            def value_49(raw):
                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                            value_50 = value_49(value_48)
                            local_t2p_l658_63d3135f75_50 = _Cell(value_50)
                            value_52 = local_t2p_l658_63d3135f75_50
                            value_53 = value_52
                            local_t2p_l659_baca5b472a_53 = value_53
                            value_55 = local_t2p_l654_678a640f03_0
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55._value if not value_55._state else value_55.get()
                            value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                            value_58 = local_t2p_l659_baca5b472a_53
                            value_59 = local_t2p_l654_678a640f03_0
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59._value if not value_59._state else value_59.get()
                            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "lastIndex", True)
                            value_63 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_62, True)
                            value_64 = local_t2p_l654_678a640f03_0
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64._value if not value_64._state else value_64.get()
                            value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                            value_67 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_58, value_63, value_66, True)
                            value_68 = value_67
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                            value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_57, "lastIndex", value_69, True)
                        value_44()
                    else:
                        pass
                    value_71 = None
                    try:
                        value_73 = local_t2p_l654_678a640f03_0
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_72 = value_74
                    except PortableFault as value_75:
                        value_71 = value_75
                        value_72 = None
                    if value_71 is not None:
                        raise value_71
                    value_72._cell(4).value = False
                else:
                    pass
                value_76 = local_t2p_l657_7d4f4a1a81_31
                value_77 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_iterationResult_55249___13c0ed1c2b(state, value_76, False, True)
                raise _Return(value_77)
            except _Thrown as value_19:
                raise
        except BaseException as value_19:
            value_18 = value_19
        if not isinstance(value_18, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_18):
                    value_78 = None
                    try:
                        value_80 = local_t2p_l654_678a640f03_0
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80._value if not value_80._state else value_80.get()
                        value_79 = value_81
                    except PortableFault as value_82:
                        value_78 = value_82
                        value_79 = None
                    if value_78 is not None:
                        raise value_78
                    value_79._cell(5).value = False
            except BaseException as value_19:
                value_18 = value_19
        if value_18 is not None:
            raise value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_compiledSources_2105____38235ff84a(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledSources_2105____38235ff84a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1 = False
def fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69145_done___in_954eb2daa1 = True
    try:
        value_1 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
