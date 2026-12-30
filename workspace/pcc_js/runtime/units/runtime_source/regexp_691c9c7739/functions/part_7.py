# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, local_t2p_l141_870182163f_0, local_t2p_l142_7614050236_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f"
    if not _by_value:
        local_t2p_l141_870182163f_0 = local_t2p_l141_870182163f_0._value if not local_t2p_l141_870182163f_0._state else local_t2p_l141_870182163f_0.get()
        local_t2p_l142_7614050236_1 = local_t2p_l142_7614050236_1._value if not local_t2p_l142_7614050236_1._state else local_t2p_l142_7614050236_1.get()
    try:
        value_3 = local_t2p_l141_870182163f_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
        if value_5:
            value_6 = 3.0 + 14.0
            value_7 = _Cell(value_6)
            value_8 = _Cell(1.0)
            value_9 = _Cell(0.0)
            value_10 = local_t2p_l142_7614050236_1
            value_11 = _Cell(value_10)
            value_12 = local_t2p_l142_7614050236_1
            value_13 = _Cell(value_12)
            value_14 = _Vector([value_7, value_8, value_9, value_11, value_13], 5)
            local_t2p_l143_6d81c35155_14 = _Cell(value_14)
            value_16 = local_t2p_l143_6d81c35155_14
            value_17 = value_16
            return value_17
        else:
            pass
        value_18 = local_t2p_l141_870182163f_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
        value_21 = not (value_20)
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l142_7614050236_1
            value_24 = value_23 > 65535.0
            value_22 = value_24
        if value_22:
            value_25 = local_t2p_l142_7614050236_1
            value_26 = value_25 - 65536.0
            local_t2p_l144_afba9a0f90_26 = value_26
            value_28 = _Cell(1.0)
            value_29 = local_t2p_l144_afba9a0f90_26
            value_30 = local_t2p_l144_afba9a0f90_26
            if 1024.0 == 0.0:
                value_31 = float('nan')
            else:
                try:
                    value_31 = math.fmod(value_30, 1024.0)
                except ValueError:
                    value_31 = float('nan')
            value_32 = value_29 - value_31
            if 1024.0 == 0.0:
                value_33 = float('nan') if value_32 == 0.0 or math.isnan(value_32) else math.copysign(float('inf'), value_32 * math.copysign(1.0, 1024.0))
            else:
                value_33 = value_32 / 1024.0
            value_34 = 55296.0 + value_33
            value_35 = _Cell(value_34)
            value_36 = _Cell(1.0)
            value_37 = local_t2p_l144_afba9a0f90_26
            if 1024.0 == 0.0:
                value_38 = float('nan')
            else:
                try:
                    value_38 = math.fmod(value_37, 1024.0)
                except ValueError:
                    value_38 = float('nan')
            value_39 = 56320.0 + value_38
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_28, value_35, value_36, value_40], 4)
            local_t2p_l145_0cd52f4c23_41 = _Cell(value_41)
            value_43 = local_t2p_l145_0cd52f4c23_41
            value_44 = value_43
            return value_44
        else:
            pass
        value_45 = _Cell(1.0)
        value_46 = local_t2p_l142_7614050236_1
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_45, value_47], 2)
        local_t2p_l146_e0c98ecf34_48 = _Cell(value_48)
        value_50 = local_t2p_l146_e0c98ecf34_48
        value_51 = value_50
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c = False
def fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c(state, local_t2p_l159_6525af1b89_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
    global _linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c = True
    try:
        value_2 = local_t2p_l159_6525af1b89_0
        value_3 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_2, True)
        local_t2p_l160_dba3228c45_3 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l161_56399994a4_5 = _Cell(value_5)
        value_7 = local_t2p_l161_56399994a4_5
        value_8 = value_7
        local_t2p_l162_8080691cd2_8 = _Cell(value_8)
        value_10 = local_t2p_l160_dba3228c45_3
        value_11 = value_10 == 100.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l160_dba3228c45_3
            value_14 = value_13 == 68.0
            value_12 = value_14
        if value_12:
            value_15 = _Cell(48.0)
            value_16 = _Cell(57.0)
            value_17 = _Vector([value_15, value_16], 2)
            local_t2p_l163_2b47db7f96_17 = _Cell(value_17)
            value_19 = local_t2p_l163_2b47db7f96_17
            value_20 = value_19
            local_t2p_l162_8080691cd2_8._value = value_20
            local_t2p_l162_8080691cd2_8._state = 0
        else:
            value_21 = local_t2p_l160_dba3228c45_3
            value_22 = value_21 == 119.0
            value_23 = value_22
            if not value_22:
                value_24 = local_t2p_l160_dba3228c45_3
                value_25 = value_24 == 87.0
                value_23 = value_25
            if value_23:
                value_26 = [_Cell(item) for item in (48.0, 57.0, 65.0, 90.0, 95.0, 95.0, 97.0, 122.0,)]
                value_27 = _Vector(value_26, 8)
                local_t2p_l164_eedf7b2887_27 = _Cell(value_27)
                value_29 = local_t2p_l164_eedf7b2887_27
                value_30 = value_29
                local_t2p_l162_8080691cd2_8._value = value_30
                local_t2p_l162_8080691cd2_8._state = 0
            else:
                value_31 = local_t2p_l160_dba3228c45_3
                value_32 = value_31 == 115.0
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l160_dba3228c45_3
                    value_35 = value_34 == 83.0
                    value_33 = value_35
                if value_33:
                    value_36 = [_Cell(item) for item in (9.0, 13.0, 32.0, 32.0, 160.0, 160.0, 5760.0, 5760.0, 8192.0, 8202.0, 8232.0, 8233.0, 8239.0, 8239.0, 8287.0, 8287.0, 12288.0, 12288.0, 65279.0, 65279.0,)]
                    value_37 = _Vector(value_36, 20)
                    local_t2p_l165_e9f40e69ab_37 = _Cell(value_37)
                    value_39 = local_t2p_l165_e9f40e69ab_37
                    value_40 = value_39
                    local_t2p_l162_8080691cd2_8._value = value_40
                    local_t2p_l162_8080691cd2_8._state = 0
                else:
                    value_41 = _Vector([], 0)
                    local_t2p_l166_17780fbaaa_41 = _Cell(value_41)
                    value_43 = local_t2p_l166_17780fbaaa_41
                    value_44 = value_43
                    return value_44
        value_45 = local_t2p_l160_dba3228c45_3
        value_46 = value_45 == 119.0
        value_47 = value_46
        if not value_46:
            value_48 = local_t2p_l160_dba3228c45_3
            value_49 = value_48 == 87.0
            value_47 = value_49
        value_50 = value_47
        if value_47:
            value_51 = local_t2p_l159_6525af1b89_0
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
            value_50 = value_53
        value_54 = value_50
        if value_50:
            value_55 = local_t2p_l159_6525af1b89_0
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[4].get() if value_56._addressed & (1 << 4) else value_56._fields[4])
            value_54 = value_57
        if value_54:
            value_58 = local_t2p_l162_8080691cd2_8._value if not local_t2p_l162_8080691cd2_8._state else local_t2p_l162_8080691cd2_8.get()
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = value_59.capacity
            try:
                value_59.cells.append(_Cell(383.0))
                value_61 = len(value_59.cells)
                value_59.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                if value_59.capacity != value_60:
                    value_59.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_62 = local_t2p_l162_8080691cd2_8._value if not local_t2p_l162_8080691cd2_8._state else local_t2p_l162_8080691cd2_8.get()
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = value_63.capacity
            try:
                value_63.cells.append(_Cell(383.0))
                value_65 = len(value_63.cells)
                value_63.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                if value_63.capacity != value_64:
                    value_63.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_66 = local_t2p_l162_8080691cd2_8._value if not local_t2p_l162_8080691cd2_8._state else local_t2p_l162_8080691cd2_8.get()
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = value_67.capacity
            try:
                value_67.cells.append(_Cell(8490.0))
                value_69 = len(value_67.cells)
                value_67.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                if value_67.capacity != value_68:
                    value_67.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_70 = local_t2p_l162_8080691cd2_8._value if not local_t2p_l162_8080691cd2_8._state else local_t2p_l162_8080691cd2_8.get()
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = value_71.capacity
            try:
                value_71.cells.append(_Cell(8490.0))
                value_73 = len(value_71.cells)
                value_71.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                if value_71.capacity != value_72:
                    value_71.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_74 = None
        try:
            value_76 = local_t2p_l159_6525af1b89_0
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_75 = value_77
        except PortableFault as value_78:
            value_74 = value_78
            value_75 = None
        value_79 = local_t2p_l159_6525af1b89_0
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
        value_82 = value_81 + 1.0
        if value_74 is not None:
            raise value_74
        value_75._cell(1).value = value_82
        value_83 = local_t2p_l160_dba3228c45_3
        value_84 = value_83 == 68.0
        value_85 = value_84
        if not value_84:
            value_86 = local_t2p_l160_dba3228c45_3
            value_87 = value_86 == 87.0
            value_85 = value_87
        value_88 = value_85
        if not value_85:
            value_89 = local_t2p_l160_dba3228c45_3
            value_90 = value_89 == 83.0
            value_88 = value_90
        if value_88:
            value_91 = local_t2p_l162_8080691cd2_8._value if not local_t2p_l162_8080691cd2_8._state else local_t2p_l162_8080691cd2_8.get()
            value_92 = local_t2p_l159_6525af1b89_0
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[2].get() if value_93._addressed & (1 << 2) else value_93._fields[2])
            if value_94:
                value_95 = 1114111.0
            else:
                value_95 = 65535.0
            value_96 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e(state, value_91, value_95, True)
            return value_96
        else:
            pass
        value_97 = local_t2p_l162_8080691cd2_8._value if not local_t2p_l162_8080691cd2_8._state else local_t2p_l162_8080691cd2_8.get()
        return value_97
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, local_t2p_l313_f74b5ddcdd_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81"
    if not _by_value:
        local_t2p_l313_f74b5ddcdd_0 = local_t2p_l313_f74b5ddcdd_0._value if not local_t2p_l313_f74b5ddcdd_0._state else local_t2p_l313_f74b5ddcdd_0.get()
    _leaf_result = None
    value_2 = local_t2p_l313_f74b5ddcdd_0
    value_3 = value_2 == 10.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l313_f74b5ddcdd_0
        value_6 = value_5 == 13.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l313_f74b5ddcdd_0
        value_9 = value_8 == 8232.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l313_f74b5ddcdd_0
        value_12 = value_11 == 8233.0
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1 = False
def fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1"
    if not _by_value:
        local_t2p_l390_a7b6cdc305_0 = local_t2p_l390_a7b6cdc305_0._value if not local_t2p_l390_a7b6cdc305_0._state else local_t2p_l390_a7b6cdc305_0.get()
        local_t2p_l391_0a6d4143c5_1 = local_t2p_l391_0a6d4143c5_1._value if not local_t2p_l391_0a6d4143c5_1._state else local_t2p_l391_0a6d4143c5_1.get()
        local_t2p_l392_0156687b58_2 = local_t2p_l392_0156687b58_2._value if not local_t2p_l392_0156687b58_2._state else local_t2p_l392_0156687b58_2.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1, unit_4fb770ef35bb, unit_ba81cffc06f1
    if not _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l393_684f42a4bb_4 = _Cell(value_4)
        value_6 = local_t2p_l393_684f42a4bb_4
        value_7 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l394_ee865972b1_8 = _Cell(value_8)
        value_10 = local_t2p_l394_ee865972b1_8
        value_11 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l395_a63f6b0a08_12 = _Cell(value_12)
        value_14 = local_t2p_l395_a63f6b0a08_12
        value_15 = value_14
        value_16 = _Vector([], 0)
        local_t2p_l396_9ca710b6bd_16 = _Cell(value_16)
        value_18 = local_t2p_l396_9ca710b6bd_16
        value_19 = value_18
        value_20 = unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(value_7, value_11, value_15, value_19)
        local_t2p_l397_42544d1d8d_20 = _Cell(value_20)
        value_22 = local_t2p_l397_42544d1d8d_20
        value_23 = value_22
        local_t2p_l398_6356d2a8f4_23 = value_23
        local_t2p_l399_3667e9a70a_24 = 0.0
        while True:
            value_26 = local_t2p_l399_3667e9a70a_24
            value_27 = local_t2p_l390_a7b6cdc305_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
            value_30 = value_26 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l398_6356d2a8f4_23
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = -(1.0)
                value_37 = value_35.capacity
                try:
                    value_35.cells.append(_Cell(value_36))
                    value_38 = len(value_35.cells)
                    value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_35.capacity != value_37:
                        value_35.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l399_3667e9a70a_24
                value_40 = value_39 + 1.0
                local_t2p_l399_3667e9a70a_24 = value_40
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l400_502dc902b0_40 = 0.0
        while True:
            value_42 = local_t2p_l400_502dc902b0_40
            value_43 = local_t2p_l390_a7b6cdc305_0
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
            value_46 = value_42 < value_45
            value_47 = value_46
            if not value_47:
                break
            try:
                value_48 = local_t2p_l398_6356d2a8f4_23
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = -(1.0)
                value_53 = value_51.capacity
                try:
                    value_51.cells.append(_Cell(value_52))
                    value_54 = len(value_51.cells)
                    value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                    if value_51.capacity != value_53:
                        value_51.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l400_502dc902b0_40
                value_56 = value_55 + 1.0
                local_t2p_l400_502dc902b0_40 = value_56
            except _Continue:
                continue
            except _Break:
                break
        value_57 = local_t2p_l390_a7b6cdc305_0
        value_58 = local_t2p_l391_0a6d4143c5_1
        value_59 = local_t2p_l392_0156687b58_2
        value_60 = local_t2p_l398_6356d2a8f4_23
        value_61 = -(1.0)
        value_62 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9(state, value_57, value_58, 0.0, value_59, value_60, value_61, 1.0, True)
        value_63 = value_62 < 0.0
        if value_63:
            value_64 = _Vector([], 0)
            local_t2p_l401_708029a851_64 = _Cell(value_64)
            value_66 = local_t2p_l401_708029a851_64
            value_67 = value_66
            return value_67
        else:
            pass
        value_68 = local_t2p_l398_6356d2a8f4_23
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
        return value_70
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa = False
def fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, local_t2p_l405_1e5446f27f_0, local_t2p_l406_d8306e591d_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa"
    if not _by_value:
        local_t2p_l405_1e5446f27f_0 = local_t2p_l405_1e5446f27f_0._value if not local_t2p_l405_1e5446f27f_0._state else local_t2p_l405_1e5446f27f_0.get()
        local_t2p_l406_d8306e591d_1 = local_t2p_l406_d8306e591d_1._value if not local_t2p_l406_d8306e591d_1._state else local_t2p_l406_d8306e591d_1.get()
    global _linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa, unit_881de94e997a, unit_c5fed1039dd5, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa = True
    try:
        value_3 = local_t2p_l405_1e5446f27f_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l405_1e5446f27f_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._copy_f170232bf178d6(value_9, False)
            local_t2p_l407_abe4c55afc_10 = value_10
            value_12 = local_t2p_l407_abe4c55afc_10
            value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
            value_14 = value_13 == 22
            if value_14:
                value_15 = local_t2p_l407_abe4c55afc_10
                if value_15.tag != 22:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[2] if type(value_15._payload) is tuple else value_15._payload[2].get())
                return value_16
            else:
                pass
        else:
            pass
        value_17 = local_t2p_l406_d8306e591d_1
        value_18 = "Method RegExp.prototype." + value_17
        value_19 = local_t2p_l405_1e5446f27f_0
        value_20 = unit_881de94e997a.fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_19, True)
        value_21 = value_20 + ""
        value_22 = " called on incompatible receiver " + value_21
        value_23 = value_18 + value_22
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23, True)
        value_25 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4(state, "", "", True)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574 = False
def fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, local_t2p_l434_82ee72bd7a_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574"
    if not _by_value:
        local_t2p_l434_82ee72bd7a_0 = local_t2p_l434_82ee72bd7a_0._value if not local_t2p_l434_82ee72bd7a_0._state else local_t2p_l434_82ee72bd7a_0.get()
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574 = True
    try:
        value_2 = local_t2p_l434_82ee72bd7a_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l435_db9aa165d2_5 = _Cell(value_5)
        value_7 = local_t2p_l435_db9aa165d2_5
        value_8 = value_7
        local_t2p_l436_f9299e6a57_8 = value_8
        value_10 = local_t2p_l436_f9299e6a57_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 - 1.0
        local_t2p_l437_889804e607_15 = value_15
        while True:
            value_17 = local_t2p_l437_889804e607_15
            value_18 = value_17 > 0.0
            value_19 = value_18
            if value_18:
                value_20 = local_t2p_l436_f9299e6a57_8
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l437_889804e607_15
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
                value_26 = value_25 != 47.0
                value_19 = value_26
            value_27 = value_19
            if not value_27:
                break
            try:
                value_28 = local_t2p_l437_889804e607_15
                value_29 = value_28 - 1.0
                local_t2p_l437_889804e607_15 = value_29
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
        value_30 = local_t2p_l436_f9299e6a57_8
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = 1.0
        if math.isnan(value_32):
            value_32 = 0
        elif math.isinf(value_32):
            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
        else:
            value_32 = int(value_32)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = local_t2p_l437_889804e607_15
        value_35 = value_34
        if math.isnan(value_35):
            value_35 = 0
        elif math.isinf(value_35):
            value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
        else:
            value_35 = int(value_35)
        value_36 = int(value_35) & ((1 << 64) - 1)
        if value_33 < 0 or value_36 < value_33 or value_36 > len(value_31.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_37 = bytearray()
        for value_38 in range(value_33, value_36):
            value_39 = value_31.cells[value_38]
            value_39 = value_39._value if not value_39._state else value_39.get()
            if not (0 <= value_39 <= 65535) or int(value_39) != value_39:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_40 = int(value_39)
            value_37.append(value_40 & 255)
            value_37.append(value_40 >> 8)
        try:
            value_41 = value_37.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_42 = local_t2p_l436_f9299e6a57_8
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = local_t2p_l437_889804e607_15
        value_45 = value_44 + 1.0
        value_46 = value_45
        if math.isnan(value_46):
            value_46 = 0
        elif math.isinf(value_46):
            value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
        else:
            value_46 = int(value_46)
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = local_t2p_l436_f9299e6a57_8
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = len(value_49.cells)
        value_51 = int(value_50) & ((1 << 64) - 1)
        value_52 = float(value_51)
        value_53 = value_52
        if math.isnan(value_53):
            value_53 = 0
        elif math.isinf(value_53):
            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
        else:
            value_53 = int(value_53)
        value_54 = int(value_53) & ((1 << 64) - 1)
        if value_47 < 0 or value_54 < value_47 or value_54 > len(value_43.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_55 = bytearray()
        for value_56 in range(value_47, value_54):
            value_57 = value_43.cells[value_56]
            value_57 = value_57._value if not value_57._state else value_57.get()
            if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_58 = int(value_57)
            value_55.append(value_58 & 255)
            value_55.append(value_58 >> 8)
        try:
            value_59 = value_55.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_60 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681(state, value_41, value_59, True)
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_canonicalFlags_48220____a718e2abb5(state, local_t2p_l438_aa2616c465_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_canonicalFlags_48220____a718e2abb5"
    if not _by_value:
        local_t2p_l438_aa2616c465_0 = local_t2p_l438_aa2616c465_0._value if not local_t2p_l438_aa2616c465_0._state else local_t2p_l438_aa2616c465_0.get()
    try:
        local_t2p_l439_3c123da189_1 = "dgimsuvy"
        value_3 = local_t2p_l438_aa2616c465_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l440_8d797c0d3a_6 = _Cell(value_6)
        value_8 = local_t2p_l440_8d797c0d3a_6
        value_9 = value_8
        local_t2p_l441_8510a59661_9 = value_9
        value_11 = local_t2p_l439_3c123da189_1
        value_12 = value_11.encode('utf-16-le')
        def value_13(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_14 = value_13(value_12)
        local_t2p_l442_981916214f_14 = _Cell(value_14)
        value_16 = local_t2p_l442_981916214f_14
        value_17 = value_16
        local_t2p_l443_7cdff1acde_17 = value_17
        local_t2p_l444_0c7325cf67_18 = ""
        local_t2p_l445_8af2c7bced_19 = 0.0
        while True:
            value_21 = local_t2p_l445_8af2c7bced_19
            value_22 = local_t2p_l443_7cdff1acde_17
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                local_t2p_l446_a340583acc_28 = 0.0
                while True:
                    value_30 = local_t2p_l446_a340583acc_28
                    value_31 = local_t2p_l441_8510a59661_9
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = len(value_32.cells)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    value_35 = float(value_34)
                    value_36 = value_30 < value_35
                    value_37 = value_36
                    if not value_37:
                        break
                    try:
                        value_38 = local_t2p_l441_8510a59661_9
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = local_t2p_l446_a340583acc_28
                        value_41 = value_40
                        if math.isnan(value_41):
                            value_41 = 0
                        elif math.isinf(value_41):
                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                        else:
                            value_41 = int(value_41)
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        if value_42 < 0 or value_42 >= len(value_39.cells):
                            raise PortableFault(1, None)
                        value_43 = value_39.cells[value_42]
                        value_43 = value_43._value if not value_43._state else value_43.get()
                        value_44 = local_t2p_l443_7cdff1acde_17
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = local_t2p_l445_8af2c7bced_19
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
                        value_50 = value_43 == value_49
                        if value_50:
                            value_51 = local_t2p_l444_0c7325cf67_18
                            value_52 = local_t2p_l443_7cdff1acde_17
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52._value if not value_52._state else value_52.get()
                            value_54 = local_t2p_l445_8af2c7bced_19
                            value_55 = value_54
                            if math.isnan(value_55):
                                value_55 = 0
                            elif math.isinf(value_55):
                                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                            else:
                                value_55 = int(value_55)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            value_57 = local_t2p_l445_8af2c7bced_19
                            value_58 = value_57 + 1.0
                            value_59 = value_58
                            if math.isnan(value_59):
                                value_59 = 0
                            elif math.isinf(value_59):
                                value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                            else:
                                value_59 = int(value_59)
                            value_60 = int(value_59) & ((1 << 64) - 1)
                            if value_56 < 0 or value_60 < value_56 or value_60 > len(value_53.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_61 = bytearray()
                            for value_62 in range(value_56, value_60):
                                value_63 = value_53.cells[value_62]
                                value_63 = value_63._value if not value_63._state else value_63.get()
                                if not (0 <= value_63 <= 65535) or int(value_63) != value_63:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_64 = int(value_63)
                                value_61.append(value_64 & 255)
                                value_61.append(value_64 >> 8)
                            try:
                                value_65 = value_61.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_66 = value_51 + value_65
                            local_t2p_l444_0c7325cf67_18 = value_66
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_67 = local_t2p_l446_a340583acc_28
                        value_68 = value_67 + 1.0
                        local_t2p_l446_a340583acc_28 = value_68
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_69 = local_t2p_l445_8af2c7bced_19
                value_70 = value_69 + 1.0
                local_t2p_l445_8af2c7bced_19 = value_70
            except _Continue:
                continue
            except _Break:
                break
        value_71 = local_t2p_l444_0c7325cf67_18
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148 = False
def fn_t2p_rt_regexp_ts_execString_50040____f669c23148(state, local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_execString_50040____f669c23148"
    if not _by_value:
        local_t2p_l462_8dbc4a143e_0 = local_t2p_l462_8dbc4a143e_0._value if not local_t2p_l462_8dbc4a143e_0._state else local_t2p_l462_8dbc4a143e_0.get()
        local_t2p_l463_04970c883d_1 = local_t2p_l463_04970c883d_1._value if not local_t2p_l463_04970c883d_1._state else local_t2p_l463_04970c883d_1.get()
    global _linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148, unit_73e301235121, unit_8464c6923070, unit_9770eb13ba5c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148 = True
    try:
        value_3 = local_t2p_l463_04970c883d_1
        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_3, True)
        local_t2p_l464_06b95a23fa_4 = value_4
        value_6 = local_t2p_l462_8dbc4a143e_0
        value_7 = local_t2p_l464_06b95a23fa_4
        value_8 = unit_8464c6923070.fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67(state, value_6, value_7, True)
        local_t2p_l465_674f3ec0aa_8 = value_8
        value_10 = local_t2p_l465_674f3ec0aa_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_16
        else:
            pass
        value_17 = local_t2p_l462_8dbc4a143e_0
        value_18 = fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, value_17, "exec", True)
        value_19 = local_t2p_l464_06b95a23fa_4
        value_20 = local_t2p_l463_04970c883d_1
        value_21 = local_t2p_l465_674f3ec0aa_8
        value_22 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755(state, value_18, value_19, value_20, value_21, True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f = False
def fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, local_t2p_l486_cac44bebe9_0, local_t2p_l487_b0a398fc1c_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_exec_51989____5fd852643f"
    if not _by_value:
        local_t2p_l486_cac44bebe9_0 = local_t2p_l486_cac44bebe9_0._value if not local_t2p_l486_cac44bebe9_0._state else local_t2p_l486_cac44bebe9_0.get()
        local_t2p_l487_b0a398fc1c_1 = local_t2p_l487_b0a398fc1c_1._value if not local_t2p_l487_b0a398fc1c_1._state else local_t2p_l487_b0a398fc1c_1.get()
    global _linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f5a25cf338b8, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f = True
    try:
        value_3 = local_t2p_l486_cac44bebe9_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "exec", True)
        local_t2p_l488_78b76163f2_4 = value_4
        value_6 = local_t2p_l488_78b76163f2_4
        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_6, True)
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l488_78b76163f2_4
            value_10 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c(state, value_9, True)
            value_11 = not (value_10)
            value_8 = value_11
        if value_8:
            value_12 = local_t2p_l488_78b76163f2_4
            value_13 = local_t2p_l486_cac44bebe9_0
            value_14 = local_t2p_l487_b0a398fc1c_1
            value_15 = value_14
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_17 = _Cell(value_16)
            value_18 = _Vector([value_17], 1)
            local_t2p_l489_42336b02b8_18 = _Cell(value_18)
            value_20 = local_t2p_l489_42336b02b8_18
            value_21 = value_20
            value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_13, value_21, True)
            local_t2p_l490_58e23165ad_22 = value_22
            value_24 = local_t2p_l490_58e23165ad_22
            value_25 = value_24.tag
            value_26 = value_25 != 7
            value_27 = value_26
            if value_26:
                value_28 = local_t2p_l490_58e23165ad_22
                value_29 = value_28.tag
                value_30 = value_29 != 1
                value_27 = value_30
            if value_27:
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "RegExp exec method returned something other than an Object or null", True)
                return value_31
            else:
                pass
            value_32 = local_t2p_l490_58e23165ad_22
            return value_32
        else:
            pass
        value_33 = local_t2p_l486_cac44bebe9_0
        value_34 = local_t2p_l487_b0a398fc1c_1
        value_35 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0(state, value_33, value_34, True)
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade = False
def fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade(state, local_t2p_l494_ab787e6efb_0, local_t2p_l495_67f356c5ec_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade"
    if not _by_value:
        local_t2p_l494_ab787e6efb_0 = local_t2p_l494_ab787e6efb_0._value if not local_t2p_l494_ab787e6efb_0._state else local_t2p_l494_ab787e6efb_0.get()
        local_t2p_l495_67f356c5ec_1 = local_t2p_l495_67f356c5ec_1._value if not local_t2p_l495_67f356c5ec_1._state else local_t2p_l495_67f356c5ec_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade, unit_51fda80c043a, unit_73e301235121, unit_8464c6923070, unit_881de94e997a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade = True
    try:
        value_3 = local_t2p_l494_ab787e6efb_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l494_ab787e6efb_0
            value_7 = unit_881de94e997a.fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_6, True)
            value_8 = value_7 + ""
            value_9 = "Method RegExp.prototype.test called on incompatible receiver " + value_8
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9, True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l495_67f356c5ec_1
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_12, True)
        local_t2p_l496_5b2a6fdfe1_13 = value_13
        value_15 = local_t2p_l494_ab787e6efb_0
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "exec", True)
        local_t2p_l497_ae6655a79d_16 = value_16
        value_18 = local_t2p_l497_ae6655a79d_16
        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_18, True)
        value_20 = value_19
        if value_19:
            value_21 = local_t2p_l497_ae6655a79d_16
            value_22 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c(state, value_21, True)
            value_23 = not (value_22)
            value_20 = value_23
        if value_20:
            value_24 = local_t2p_l497_ae6655a79d_16
            value_25 = local_t2p_l494_ab787e6efb_0
            value_26 = local_t2p_l496_5b2a6fdfe1_13
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l498_469f77a78e_28 = _Cell(value_28)
            value_30 = local_t2p_l498_469f77a78e_28
            value_31 = value_30
            value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_24, value_25, value_31, True)
            local_t2p_l499_e1383f4d52_32 = value_32
            value_34 = local_t2p_l499_e1383f4d52_32
            value_35 = value_34.tag
            value_36 = value_35 != 7
            value_37 = value_36
            if value_36:
                value_38 = local_t2p_l499_e1383f4d52_32
                value_39 = value_38.tag
                value_40 = value_39 != 1
                value_37 = value_40
            if value_37:
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "RegExp exec method returned something other than an Object or null", True)
                return value_41
            else:
                pass
            value_42 = local_t2p_l499_e1383f4d52_32
            value_43 = value_42.tag
            value_44 = value_43 != 1
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            return value_46
        else:
            pass
        value_47 = local_t2p_l494_ab787e6efb_0
        value_48 = local_t2p_l496_5b2a6fdfe1_13
        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_48, True)
        value_50 = unit_8464c6923070.fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67(state, value_47, value_49, True)
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = len(value_51.cells)
        value_53 = int(value_52) & ((1 << 64) - 1)
        value_54 = float(value_53)
        value_55 = value_54 > 0.0
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684 = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684(state, local_t2p_l507_974132fc1e_0, local_t2p_l508_c00033ee7a_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684"
    if not _by_value:
        local_t2p_l507_974132fc1e_0 = local_t2p_l507_974132fc1e_0._value if not local_t2p_l507_974132fc1e_0._state else local_t2p_l507_974132fc1e_0.get()
        local_t2p_l508_c00033ee7a_1 = local_t2p_l508_c00033ee7a_1._value if not local_t2p_l508_c00033ee7a_1._state else local_t2p_l508_c00033ee7a_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea7d341df42a, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684 = True
    try:
        value_3 = local_t2p_l508_c00033ee7a_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l508_c00033ee7a_1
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
        local_t2p_l509_30ff9f5cf5_16 = value_16
        value_18 = local_t2p_l507_974132fc1e_0
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "global", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        value_21 = not (value_20)
        if value_21:
            value_22 = local_t2p_l507_974132fc1e_0
            value_23 = local_t2p_l509_30ff9f5cf5_16
            value_24 = fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_22, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l507_974132fc1e_0
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "unicode", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l507_974132fc1e_0
            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "unicodeSets", True)
            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
            value_28 = value_31
        local_t2p_l510_f728cb540b_31 = value_28
        value_33 = local_t2p_l507_974132fc1e_0
        value_34 = 0.0
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_33, "lastIndex", value_35, True)
        value_37 = local_t2p_l509_30ff9f5cf5_16
        value_38 = value_37.encode('utf-16-le')
        def value_39(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_40 = value_39(value_38)
        local_t2p_l511_fda375da5f_40 = _Cell(value_40)
        value_42 = local_t2p_l511_fda375da5f_40
        value_43 = value_42
        local_t2p_l512_06d1e42187_43 = value_43
        value_45 = _Vector([], 0)
        local_t2p_l513_e75f8ec5d5_45 = _Cell(value_45)
        value_47 = local_t2p_l513_e75f8ec5d5_45
        value_48 = value_47
        local_t2p_l514_a1b60fd3d9_48 = value_48
        while True:
            value_50 = True
            if not value_50:
                break
            try:
                value_51 = local_t2p_l507_974132fc1e_0
                value_52 = local_t2p_l509_30ff9f5cf5_16
                value_53 = fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_51, value_52, True)
                local_t2p_l515_5a7553e71f_53 = value_53
                value_55 = local_t2p_l515_5a7553e71f_53
                value_56 = value_55.tag
                value_57 = value_56 == 1
                if value_57:
                    value_58 = local_t2p_l514_a1b60fd3d9_48
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = len(value_59.cells)
                    value_61 = int(value_60) & ((1 << 64) - 1)
                    value_62 = float(value_61)
                    value_63 = value_62 == 0.0
                    if value_63:
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_64 = value_65
                    else:
                        value_66 = local_t2p_l514_a1b60fd3d9_48
                        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_66, True)
                        value_64 = value_67
                    return value_64
                else:
                    pass
                value_68 = local_t2p_l515_5a7553e71f_53
                value_69 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_68, True)
                local_t2p_l516_ae30b01bc5_69 = value_69
                value_71 = local_t2p_l514_a1b60fd3d9_48
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = local_t2p_l516_ae30b01bc5_69
                value_74 = value_73
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                value_76 = value_72.capacity
                try:
                    value_72.cells.append(_Cell(value_75))
                    value_77 = len(value_72.cells)
                    value_72.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                    if value_72.capacity != value_76:
                        value_72.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_78 = local_t2p_l516_ae30b01bc5_69
                value_79 = value_78 == ""
                if value_79:
                    value_80 = local_t2p_l507_974132fc1e_0
                    value_81 = local_t2p_l512_06d1e42187_43
                    value_82 = local_t2p_l507_974132fc1e_0
                    value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "lastIndex", True)
                    value_84 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_83, True)
                    value_85 = local_t2p_l510_f728cb540b_31
                    value_86 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_81, value_84, value_85, True)
                    value_87 = value_86
                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
                    value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_80, "lastIndex", value_88, True)
                else:
                    pass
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8 = False
def fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "y", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get sticky", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "sticky", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c = False
def fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c"
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d = False
def fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d = True
    try:
        value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997 = False
def fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997 = True
    try:
        value_1 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b = False
def fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b = True
    try:
        value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e = False
def fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e = True
    try:
        value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
