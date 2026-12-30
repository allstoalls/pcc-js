# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c = False
def fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l195_c327a541d6_1 = local_t2p_l195_c327a541d6_1._value if not local_t2p_l195_c327a541d6_1._state else local_t2p_l195_c327a541d6_1.get()
        local_t2p_l196_c7afb23433_2 = local_t2p_l196_c7afb23433_2._value if not local_t2p_l196_c7afb23433_2._state else local_t2p_l196_c7afb23433_2.get()
    global _linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c = True
    try:
        value_4 = local_t2p_l194_cfeac37c04_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6:
            value_7 = 17.0
        else:
            value_7 = 3.0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l195_c327a541d6_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        if 2.0 == 0.0:
            value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 2.0))
        else:
            value_14 = value_13 / 2.0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l196_c7afb23433_2
        if value_16:
            value_17 = 1.0
        else:
            value_17 = 0.0
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_8, value_15, value_18], 3)
        local_t2p_l197_205f8a75d2_19 = _Cell(value_19)
        value_21 = local_t2p_l197_205f8a75d2_19
        value_22 = value_21
        local_t2p_l198_da5bf2b888_22 = value_22
        value_24 = local_t2p_l198_da5bf2b888_22
        value_25 = local_t2p_l195_c327a541d6_1
        value_26 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_24, value_25, True)
        value_27 = local_t2p_l198_da5bf2b888_22
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894 = False
def fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894(state, local_t2p_l408_0278637f05_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894"
    if not _by_value:
        local_t2p_l408_0278637f05_0 = local_t2p_l408_0278637f05_0._value if not local_t2p_l408_0278637f05_0._state else local_t2p_l408_0278637f05_0.get()
    global _linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894 = True
    try:
        value_2 = local_t2p_l408_0278637f05_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_5 = local_t2p_l408_0278637f05_0
            if value_5.tag != 7:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = _storage._copy_f170232bf178d6(value_8, False)
            local_t2p_l409_9f61996219_9 = value_9
            value_11 = local_t2p_l409_9f61996219_9
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 22
            if value_13:
                value_14 = local_t2p_l409_9f61996219_9
                if value_14.tag != 22:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                return value_15
            else:
                pass
        else:
            pass
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "RegExp.prototype.source getter called on non-RegExp object", True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67 = False
def fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67"
    if not _by_value:
        local_t2p_l421_8683cd7679_0 = local_t2p_l421_8683cd7679_0._value if not local_t2p_l421_8683cd7679_0._state else local_t2p_l421_8683cd7679_0.get()
        local_t2p_l422_e0d8907585_1 = local_t2p_l422_e0d8907585_1._value if not local_t2p_l422_e0d8907585_1._state else local_t2p_l422_e0d8907585_1.get()
    global _linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67 = True
    try:
        value_3 = local_t2p_l421_8683cd7679_0
        value_4 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333(state, value_3, True)
        value_5 = value_4.encode('utf-16-le')
        def value_6(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_7 = value_6(value_5)
        local_t2p_l423_fc274b76e1_7 = _Cell(value_7)
        value_9 = local_t2p_l423_fc274b76e1_7
        value_10 = value_9
        local_t2p_l424_7b20a309d4_10 = value_10
        value_12 = local_t2p_l422_e0d8907585_1
        value_13 = value_12.encode('utf-16-le')
        def value_14(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_15 = value_14(value_13)
        local_t2p_l425_ecf64a3b95_15 = _Cell(value_15)
        value_17 = local_t2p_l425_ecf64a3b95_15
        value_18 = value_17
        local_t2p_l426_7af04a8f4d_18 = value_18
        local_t2p_l427_7597dba74e_19 = 0.0
        while True:
            value_21 = local_t2p_l427_7597dba74e_19
            value_22 = local_t2p_l424_7b20a309d4_10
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
                value_29 = local_t2p_l424_7b20a309d4_10
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l427_7597dba74e_19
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
                value_35 = local_t2p_l426_7af04a8f4d_18
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = 0.0
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_39 = value_36.cells[value_38]
                value_39 = value_39._value if not value_39._state else value_39.get()
                value_40 = value_34 == value_39
                if value_40:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l427_7597dba74e_19
                value_42 = value_41 + 1.0
                local_t2p_l427_7597dba74e_19 = value_42
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67 = False
def fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67(state, local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67"
    if not _by_value:
        local_t2p_l449_a4336b834a_0 = local_t2p_l449_a4336b834a_0._value if not local_t2p_l449_a4336b834a_0._state else local_t2p_l449_a4336b834a_0.get()
        local_t2p_l450_ac16e4845a_1 = local_t2p_l450_ac16e4845a_1._value if not local_t2p_l450_ac16e4845a_1._state else local_t2p_l450_ac16e4845a_1.get()
    global _linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67 = True
    try:
        value_3 = local_t2p_l449_a4336b834a_0
        value_4 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, value_3, "exec", True)
        local_t2p_l451_be64301109_4 = value_4
        value_6 = local_t2p_l449_a4336b834a_0
        value_7 = fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, value_6, "g", True)
        local_t2p_l452_bb5b1c697e_7 = value_7
        value_9 = local_t2p_l449_a4336b834a_0
        value_10 = fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, value_9, "y", True)
        local_t2p_l453_89415d9cf4_10 = value_10
        value_12 = local_t2p_l449_a4336b834a_0
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "lastIndex", True)
        value_14 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_13, True)
        local_t2p_l454_5c168e2a85_14 = value_14
        value_16 = local_t2p_l452_bb5b1c697e_7
        value_17 = not (value_16)
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l453_89415d9cf4_10
            value_20 = not (value_19)
            value_18 = value_20
        if value_18:
            local_t2p_l454_5c168e2a85_14 = 0.0
        else:
            pass
        value_21 = local_t2p_l451_be64301109_4
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l454_5c168e2a85_14
            value_26 = value_25 > 0.0
            value_24 = value_26
        value_27 = value_24
        if value_24:
            value_28 = local_t2p_l454_5c168e2a85_14
            value_29 = local_t2p_l450_ac16e4845a_1
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 < value_33
            value_27 = value_34
        value_35 = value_27
        if value_27:
            value_36 = local_t2p_l450_ac16e4845a_1
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = local_t2p_l454_5c168e2a85_14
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
            value_42 = value_41 >= 56320.0
            value_35 = value_42
        value_43 = value_35
        if value_35:
            value_44 = local_t2p_l450_ac16e4845a_1
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = local_t2p_l454_5c168e2a85_14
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
            value_50 = value_49 <= 57343.0
            value_43 = value_50
        value_51 = value_43
        if value_43:
            value_52 = local_t2p_l450_ac16e4845a_1
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = local_t2p_l454_5c168e2a85_14
            value_55 = value_54 - 1.0
            value_56 = value_55
            if math.isnan(value_56):
                value_56 = 0
            elif math.isinf(value_56):
                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
            else:
                value_56 = int(value_56)
            value_57 = int(value_56) & ((1 << 64) - 1)
            if value_57 < 0 or value_57 >= len(value_53.cells):
                raise PortableFault(1, None)
            value_58 = value_53.cells[value_57]
            value_58 = value_58._value if not value_58._state else value_58.get()
            value_59 = value_58 >= 55296.0
            value_51 = value_59
        value_60 = value_51
        if value_51:
            value_61 = local_t2p_l450_ac16e4845a_1
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = local_t2p_l454_5c168e2a85_14
            value_64 = value_63 - 1.0
            value_65 = value_64
            if math.isnan(value_65):
                value_65 = 0
            elif math.isinf(value_65):
                value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
            else:
                value_65 = int(value_65)
            value_66 = int(value_65) & ((1 << 64) - 1)
            if value_66 < 0 or value_66 >= len(value_62.cells):
                raise PortableFault(1, None)
            value_67 = value_62.cells[value_66]
            value_67 = value_67._value if not value_67._state else value_67.get()
            value_68 = value_67 <= 56319.0
            value_60 = value_68
        if value_60:
            value_69 = local_t2p_l453_89415d9cf4_10
            value_70 = not (value_69)
            if value_70:
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Unicode global lastIndex inside a surrogate pair needs the native search-start profile", True)
                value_72 = _Vector([], 0)
                local_t2p_l455_0676711305_72 = _Cell(value_72)
                value_74 = local_t2p_l455_0676711305_72
                value_75 = value_74
                return value_75
            else:
                pass
            value_76 = local_t2p_l454_5c168e2a85_14
            value_77 = value_76 - 1.0
            local_t2p_l454_5c168e2a85_14 = value_77
        else:
            pass
        value_78 = _Vector([], 0)
        local_t2p_l456_b9221b7e47_78 = _Cell(value_78)
        value_80 = local_t2p_l456_b9221b7e47_78
        value_81 = value_80
        local_t2p_l457_5c93c63624_81 = _Cell(value_81)
        while True:
            value_83 = True
            if not value_83:
                break
            try:
                value_84 = local_t2p_l454_5c168e2a85_14
                value_85 = local_t2p_l450_ac16e4845a_1
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = len(value_86.cells)
                value_88 = int(value_87) & ((1 << 64) - 1)
                value_89 = float(value_88)
                value_90 = value_84 > value_89
                if value_90:
                    value_91 = local_t2p_l452_bb5b1c697e_7
                    value_92 = value_91
                    if not value_91:
                        value_93 = local_t2p_l453_89415d9cf4_10
                        value_92 = value_93
                    if value_92:
                        value_94 = local_t2p_l449_a4336b834a_0
                        value_95 = 0.0
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_95,))
                        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_94, "lastIndex", value_96, True)
                    else:
                        pass
                    value_98 = _Vector([], 0)
                    local_t2p_l458_738c2d6f83_98 = _Cell(value_98)
                    value_100 = local_t2p_l458_738c2d6f83_98
                    value_101 = value_100
                    return value_101
                else:
                    pass
                value_102 = local_t2p_l451_be64301109_4
                value_103 = local_t2p_l450_ac16e4845a_1
                value_104 = local_t2p_l454_5c168e2a85_14
                value_105 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1(state, value_102, value_103, value_104, True)
                local_t2p_l457_5c93c63624_81._value = value_105
                local_t2p_l457_5c93c63624_81._state = 0
                value_106 = local_t2p_l457_5c93c63624_81._value if not local_t2p_l457_5c93c63624_81._state else local_t2p_l457_5c93c63624_81.get()
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = len(value_107.cells)
                value_109 = int(value_108) & ((1 << 64) - 1)
                value_110 = float(value_109)
                value_111 = value_110 > 0.0
                if value_111:
                    raise _Break()
                else:
                    pass
                value_112 = local_t2p_l453_89415d9cf4_10
                if value_112:
                    value_113 = local_t2p_l449_a4336b834a_0
                    value_114 = 0.0
                    value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_114,))
                    value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_113, "lastIndex", value_115, True)
                    value_117 = _Vector([], 0)
                    local_t2p_l459_f025a8fe43_117 = _Cell(value_117)
                    value_119 = local_t2p_l459_f025a8fe43_117
                    value_120 = value_119
                    return value_120
                else:
                    pass
                value_121 = local_t2p_l454_5c168e2a85_14
                value_122 = local_t2p_l454_5c168e2a85_14
                value_123 = local_t2p_l450_ac16e4845a_1
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123._value if not value_123._state else value_123.get()
                value_125 = len(value_124.cells)
                value_126 = int(value_125) & ((1 << 64) - 1)
                value_127 = float(value_126)
                value_128 = value_122 < value_127
                value_129 = value_128
                if value_128:
                    value_130 = local_t2p_l451_be64301109_4
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130._value if not value_130._state else value_130.get()
                    value_132 = (value_131._fields[4].get() if value_131._addressed & (1 << 4) else value_131._fields[4])
                    value_129 = value_132
                if value_129:
                    value_134 = local_t2p_l450_ac16e4845a_1
                    value_135 = local_t2p_l454_5c168e2a85_14
                    value_136 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_134, value_135, True, True)
                    value_133 = value_136
                else:
                    value_133 = 1.0
                value_137 = value_121 + value_133
                local_t2p_l454_5c168e2a85_14 = value_137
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
        value_138 = local_t2p_l452_bb5b1c697e_7
        value_139 = value_138
        if not value_138:
            value_140 = local_t2p_l453_89415d9cf4_10
            value_139 = value_140
        if value_139:
            value_141 = local_t2p_l449_a4336b834a_0
            value_142 = local_t2p_l457_5c93c63624_81._value if not local_t2p_l457_5c93c63624_81._state else local_t2p_l457_5c93c63624_81.get()
            if value_142 is None:
                raise PortableFault(1, None)
            value_143 = value_142._value if not value_142._state else value_142.get()
            value_144 = 1.0
            if math.isnan(value_144):
                value_144 = 0
            elif math.isinf(value_144):
                value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
            else:
                value_144 = int(value_144)
            value_145 = int(value_144) & ((1 << 64) - 1)
            if value_145 < 0 or value_145 >= len(value_143.cells):
                raise PortableFault(1, None)
            value_146 = value_143.cells[value_145]
            value_146 = value_146._value if not value_146._state else value_146.get()
            value_147 = value_146
            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
            value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_141, "lastIndex", value_148, True)
        else:
            pass
        value_150 = local_t2p_l457_5c93c63624_81._value if not local_t2p_l457_5c93c63624_81._state else local_t2p_l457_5c93c63624_81.get()
        return value_150
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933 = False
def fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933(state, local_t2p_l605_f3210bc4db_0, local_t2p_l606_548bfca67e_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933"
    if not _by_value:
        local_t2p_l605_f3210bc4db_0 = local_t2p_l605_f3210bc4db_0._value if not local_t2p_l605_f3210bc4db_0._state else local_t2p_l605_f3210bc4db_0.get()
        local_t2p_l606_548bfca67e_1 = local_t2p_l606_548bfca67e_1._value if not local_t2p_l606_548bfca67e_1._state else local_t2p_l606_548bfca67e_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933, unit_4d89f1d7a209, unit_51fda80c043a, unit_5229676a188f, unit_73e301235121, unit_74a9ef478e7d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933 = True
    try:
        value_3 = local_t2p_l606_548bfca67e_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l606_548bfca67e_1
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
        local_t2p_l607_d1388aeabe_16 = value_16
        value_18 = local_t2p_l605_f3210bc4db_0
        value_19 = unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22(state, value_18, True)
        local_t2p_l608_0813a5c274_19 = value_19
        value_21 = local_t2p_l605_f3210bc4db_0
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "flags", True)
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_22, True)
        local_t2p_l609_8eb6f84026_23 = value_23
        value_25 = local_t2p_l609_8eb6f84026_23
        value_26 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_25, 117.0, True)
        value_27 = value_26
        if not value_26:
            value_28 = local_t2p_l609_8eb6f84026_23
            value_29 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_28, 118.0, True)
            value_27 = value_29
        local_t2p_l610_8fcb7e5587_29 = value_27
        value_31 = local_t2p_l608_0813a5c274_19
        value_32 = local_t2p_l605_f3210bc4db_0
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l609_8eb6f84026_23
        value_35 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_34, 121.0, True)
        if value_35:
            value_37 = local_t2p_l609_8eb6f84026_23
            value_36 = value_37
        else:
            value_38 = local_t2p_l609_8eb6f84026_23
            value_39 = value_38 + "y"
            value_36 = value_39
        value_40 = value_36
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_33, value_42], 2)
        local_t2p_l611_023b6f0a0f_43 = _Cell(value_43)
        value_45 = local_t2p_l611_023b6f0a0f_43
        value_46 = value_45
        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_31, value_46, True)
        local_t2p_l612_762577214f_47 = value_47
        value_49 = local_t2p_l606_548bfca67e_1
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = len(value_50.cells)
        value_52 = int(value_51) & ((1 << 64) - 1)
        value_53 = float(value_52)
        value_54 = value_53 > 1.0
        if value_54:
            value_56 = local_t2p_l606_548bfca67e_1
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = 1.0
            if math.isnan(value_58):
                value_58 = 0
            elif math.isinf(value_58):
                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
            else:
                value_58 = int(value_58)
            value_59 = int(value_58) & ((1 << 64) - 1)
            if value_59 < 0 or value_59 >= len(value_57.cells):
                raise PortableFault(1, None)
            value_60 = value_57.cells[value_59]
            value_60 = value_60._value if not value_60._state else value_60.get()
            value_55 = value_60
        else:
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_55 = value_61
        local_t2p_l613_d8b1291d46_61 = value_55
        value_63 = local_t2p_l613_d8b1291d46_61
        value_64 = value_63.tag
        value_65 = value_64 == 0
        if value_65:
            value_66 = 4294967295.0
        else:
            value_67 = local_t2p_l613_d8b1291d46_61
            value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_67, True)
            value_66 = value_68
        local_t2p_l614_a15f3c9119_68 = value_66
        value_70 = local_t2p_l607_d1388aeabe_16
        value_71 = value_70.encode('utf-16-le')
        def value_72(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_73 = value_72(value_71)
        local_t2p_l615_35d3ad9da5_73 = _Cell(value_73)
        value_75 = local_t2p_l615_35d3ad9da5_73
        value_76 = value_75
        local_t2p_l616_95e6760c10_76 = value_76
        value_78 = _Vector([], 0)
        local_t2p_l617_d121c3d9aa_78 = _Cell(value_78)
        value_80 = local_t2p_l617_d121c3d9aa_78
        value_81 = value_80
        local_t2p_l618_d76d2823e2_81 = value_81
        value_83 = local_t2p_l614_a15f3c9119_68
        value_84 = value_83 == 0.0
        if value_84:
            value_85 = local_t2p_l618_d76d2823e2_81
            value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_85, True)
            return value_86
        else:
            pass
        value_87 = local_t2p_l616_95e6760c10_76
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = len(value_88.cells)
        value_90 = int(value_89) & ((1 << 64) - 1)
        value_91 = float(value_90)
        value_92 = value_91 == 0.0
        if value_92:
            value_93 = local_t2p_l612_762577214f_47
            value_94 = local_t2p_l607_d1388aeabe_16
            value_95 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_93, value_94, True)
            value_96 = value_95.tag
            value_97 = value_96 == 1
            if value_97:
                value_98 = local_t2p_l618_d76d2823e2_81
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = local_t2p_l607_d1388aeabe_16
                value_101 = value_100
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                value_103 = value_99.capacity
                try:
                    value_99.cells.append(_Cell(value_102))
                    value_104 = len(value_99.cells)
                    value_99.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                    if value_99.capacity != value_103:
                        value_99.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
            value_105 = local_t2p_l618_d76d2823e2_81
            value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_105, True)
            return value_106
        else:
            pass
        local_t2p_l619_1075a75d17_106 = 0.0
        local_t2p_l620_e3a4465859_107 = 0.0
        while True:
            value_109 = local_t2p_l620_e3a4465859_107
            value_110 = local_t2p_l616_95e6760c10_76
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = len(value_111.cells)
            value_113 = int(value_112) & ((1 << 64) - 1)
            value_114 = float(value_113)
            value_115 = value_109 < value_114
            value_116 = value_115
            if not value_116:
                break
            try:
                value_117 = local_t2p_l612_762577214f_47
                value_118 = local_t2p_l620_e3a4465859_107
                value_119 = value_118
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_119,))
                value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_117, "lastIndex", value_120, True)
                value_122 = local_t2p_l612_762577214f_47
                value_123 = local_t2p_l607_d1388aeabe_16
                value_124 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_122, value_123, True)
                local_t2p_l621_978a7447ec_124 = value_124
                value_126 = local_t2p_l621_978a7447ec_124
                value_127 = value_126.tag
                value_128 = value_127 == 1
                if value_128:
                    value_129 = local_t2p_l616_95e6760c10_76
                    value_130 = local_t2p_l620_e3a4465859_107
                    value_131 = local_t2p_l610_8fcb7e5587_29
                    value_132 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_129, value_130, value_131, True)
                    local_t2p_l620_e3a4465859_107 = value_132
                    raise _Continue()
                else:
                    pass
                value_133 = local_t2p_l612_762577214f_47
                value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "lastIndex", True)
                value_135 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_134, True)
                local_t2p_l622_45ac3b43a3_135 = value_135
                value_137 = local_t2p_l622_45ac3b43a3_135
                value_138 = local_t2p_l616_95e6760c10_76
                if value_138 is None:
                    raise PortableFault(1, None)
                value_139 = value_138._value if not value_138._state else value_138.get()
                value_140 = len(value_139.cells)
                value_141 = int(value_140) & ((1 << 64) - 1)
                value_142 = float(value_141)
                value_143 = value_137 > value_142
                if value_143:
                    value_144 = local_t2p_l616_95e6760c10_76
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = len(value_145.cells)
                    value_147 = int(value_146) & ((1 << 64) - 1)
                    value_148 = float(value_147)
                    local_t2p_l622_45ac3b43a3_135 = value_148
                else:
                    pass
                value_149 = local_t2p_l622_45ac3b43a3_135
                value_150 = local_t2p_l619_1075a75d17_106
                value_151 = value_149 == value_150
                if value_151:
                    value_152 = local_t2p_l616_95e6760c10_76
                    value_153 = local_t2p_l620_e3a4465859_107
                    value_154 = local_t2p_l610_8fcb7e5587_29
                    value_155 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_152, value_153, value_154, True)
                    local_t2p_l620_e3a4465859_107 = value_155
                    raise _Continue()
                else:
                    pass
                value_156 = local_t2p_l618_d76d2823e2_81
                if value_156 is None:
                    raise PortableFault(1, None)
                value_157 = value_156._value if not value_156._state else value_156.get()
                value_158 = local_t2p_l616_95e6760c10_76
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = local_t2p_l619_1075a75d17_106
                value_161 = value_160
                if math.isnan(value_161):
                    value_161 = 0
                elif math.isinf(value_161):
                    value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                else:
                    value_161 = int(value_161)
                value_162 = int(value_161) & ((1 << 64) - 1)
                value_163 = local_t2p_l620_e3a4465859_107
                value_164 = value_163
                if math.isnan(value_164):
                    value_164 = 0
                elif math.isinf(value_164):
                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                else:
                    value_164 = int(value_164)
                value_165 = int(value_164) & ((1 << 64) - 1)
                if value_162 < 0 or value_165 < value_162 or value_165 > len(value_159.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_166 = bytearray()
                for value_167 in range(value_162, value_165):
                    value_168 = value_159.cells[value_167]
                    value_168 = value_168._value if not value_168._state else value_168.get()
                    if not (0 <= value_168 <= 65535) or int(value_168) != value_168:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_169 = int(value_168)
                    value_166.append(value_169 & 255)
                    value_166.append(value_169 >> 8)
                try:
                    value_170 = value_166.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_171 = value_170
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                value_173 = value_157.capacity
                try:
                    value_157.cells.append(_Cell(value_172))
                    value_174 = len(value_157.cells)
                    value_157.capacity = value_173 if value_174 <= value_173 else max(value_174, max(1, value_173 * 2))
                    if value_157.capacity != value_173:
                        value_157.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_175 = local_t2p_l618_d76d2823e2_81
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175._value if not value_175._state else value_175.get()
                value_177 = len(value_176.cells)
                value_178 = int(value_177) & ((1 << 64) - 1)
                value_179 = float(value_178)
                value_180 = local_t2p_l614_a15f3c9119_68
                value_181 = value_179 == value_180
                if value_181:
                    value_182 = local_t2p_l618_d76d2823e2_81
                    value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_182, True)
                    return value_183
                else:
                    pass
                value_184 = local_t2p_l622_45ac3b43a3_135
                local_t2p_l619_1075a75d17_106 = value_184
                value_185 = local_t2p_l621_978a7447ec_124
                value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, "length", True)
                value_187 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_186, True)
                local_t2p_l623_9ee99d117b_187 = value_187
                local_t2p_l624_a8286437f2_188 = 1.0
                while True:
                    value_190 = local_t2p_l624_a8286437f2_188
                    value_191 = local_t2p_l623_9ee99d117b_187
                    value_192 = value_190 < value_191
                    value_193 = value_192
                    if not value_193:
                        break
                    try:
                        value_194 = local_t2p_l618_d76d2823e2_81
                        if value_194 is None:
                            raise PortableFault(1, None)
                        value_195 = value_194._value if not value_194._state else value_194.get()
                        value_196 = local_t2p_l621_978a7447ec_124
                        value_197 = local_t2p_l624_a8286437f2_188
                        local_t2p_l625_0c37b66775_197 = value_197
                        value_199 = local_t2p_l625_0c37b66775_197
                        value_200 = value_199 == 0.0
                        if value_200:
                            value_201 = "0"
                        else:
                            value_202 = local_t2p_l625_0c37b66775_197
                            value_203 = _t2p_float_text(value_202, 64, "Decimal")
                            value_201 = value_203
                        value_204 = value_201
                        value_205 = value_204 + ""
                        value_206 = "" + value_205
                        value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_196, value_206, True)
                        value_208 = value_195.capacity
                        try:
                            value_195.cells.append(_Cell(value_207))
                            value_209 = len(value_195.cells)
                            value_195.capacity = value_208 if value_209 <= value_208 else max(value_209, max(1, value_208 * 2))
                            if value_195.capacity != value_208:
                                value_195.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_210 = local_t2p_l618_d76d2823e2_81
                        if value_210 is None:
                            raise PortableFault(1, None)
                        value_211 = value_210._value if not value_210._state else value_210.get()
                        value_212 = len(value_211.cells)
                        value_213 = int(value_212) & ((1 << 64) - 1)
                        value_214 = float(value_213)
                        value_215 = local_t2p_l614_a15f3c9119_68
                        value_216 = value_214 == value_215
                        if value_216:
                            value_217 = local_t2p_l618_d76d2823e2_81
                            value_218 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_217, True)
                            return value_218
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_219 = local_t2p_l624_a8286437f2_188
                        value_220 = value_219 + 1.0
                        local_t2p_l624_a8286437f2_188 = value_220
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_221 = local_t2p_l619_1075a75d17_106
                local_t2p_l620_e3a4465859_107 = value_221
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
        value_222 = local_t2p_l618_d76d2823e2_81
        if value_222 is None:
            raise PortableFault(1, None)
        value_223 = value_222._value if not value_222._state else value_222.get()
        value_224 = local_t2p_l616_95e6760c10_76
        if value_224 is None:
            raise PortableFault(1, None)
        value_225 = value_224._value if not value_224._state else value_224.get()
        value_226 = local_t2p_l619_1075a75d17_106
        value_227 = value_226
        if math.isnan(value_227):
            value_227 = 0
        elif math.isinf(value_227):
            value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
        else:
            value_227 = int(value_227)
        value_228 = int(value_227) & ((1 << 64) - 1)
        value_229 = local_t2p_l616_95e6760c10_76
        if value_229 is None:
            raise PortableFault(1, None)
        value_230 = value_229._value if not value_229._state else value_229.get()
        value_231 = len(value_230.cells)
        value_232 = int(value_231) & ((1 << 64) - 1)
        value_233 = float(value_232)
        value_234 = value_233
        if math.isnan(value_234):
            value_234 = 0
        elif math.isinf(value_234):
            value_234 = ((1 << 64) - 1) if value_234 > 0 else 0
        else:
            value_234 = int(value_234)
        value_235 = int(value_234) & ((1 << 64) - 1)
        if value_228 < 0 or value_235 < value_228 or value_235 > len(value_225.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_236 = bytearray()
        for value_237 in range(value_228, value_235):
            value_238 = value_225.cells[value_237]
            value_238 = value_238._value if not value_238._state else value_238.get()
            if not (0 <= value_238 <= 65535) or int(value_238) != value_238:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_239 = int(value_238)
            value_236.append(value_239 & 255)
            value_236.append(value_239 >> 8)
        try:
            value_240 = value_236.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_241 = value_240
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
        value_243 = value_223.capacity
        try:
            value_223.cells.append(_Cell(value_242))
            value_244 = len(value_223.cells)
            value_223.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
            if value_223.capacity != value_243:
                value_223.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_245 = local_t2p_l618_d76d2823e2_81
        value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_245, True)
        return value_246
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2 = False
def fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d, invoke, clone, state._function_code(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get source", 0.0, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "source", value_4, value_5, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62 = False
def fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69145____38b1da1f62 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "s", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get dotAll", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "dotAll", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada = False
def fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada = True
    try:
        value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
