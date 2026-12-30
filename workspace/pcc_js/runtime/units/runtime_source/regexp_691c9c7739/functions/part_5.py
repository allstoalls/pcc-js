# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_append_3585____bc081ec41d"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    try:
        local_t2p_l14_1e0578a88a_2 = 0.0
        while True:
            value_4 = local_t2p_l14_1e0578a88a_2
            value_5 = local_t2p_l13_7c5e0b83ce_1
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
                value_12 = local_t2p_l12_ce5cecb714_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l13_7c5e0b83ce_1
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l14_1e0578a88a_2
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                value_20 = value_13.capacity
                try:
                    value_13.cells.append(_Cell(value_19))
                    value_21 = len(value_13.cells)
                    value_13.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_13.capacity != value_20:
                        value_13.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_22 = local_t2p_l14_1e0578a88a_2
                value_23 = value_22 + 1.0
                local_t2p_l14_1e0578a88a_2 = value_23
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0 = False
def fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, local_t2p_l57_b6d032597d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
    global _linked_fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0 = True
    try:
        value_2 = local_t2p_l57_b6d032597d_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = value_4 + 1.0
        local_t2p_l58_6c79e4146d_5 = value_5
        value_7 = local_t2p_l58_6c79e4146d_5
        local_t2p_l59_1390630493_7 = value_7
        while True:
            value_9 = local_t2p_l58_6c79e4146d_5
            value_10 = local_t2p_l57_b6d032597d_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if value_17:
                value_19 = local_t2p_l57_b6d032597d_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l58_6c79e4146d_5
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
                value_27 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_26, True)
                value_18 = value_27
            value_28 = value_18
            if not value_28:
                break
            try:
                value_29 = local_t2p_l58_6c79e4146d_5
                value_30 = value_29 + 1.0
                local_t2p_l58_6c79e4146d_5 = value_30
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
        value_31 = local_t2p_l58_6c79e4146d_5
        value_32 = local_t2p_l59_1390630493_7
        value_33 = value_31 == value_32
        if value_33:
            return False
        else:
            pass
        value_34 = local_t2p_l58_6c79e4146d_5
        value_35 = local_t2p_l57_b6d032597d_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = len(value_38.cells)
        value_40 = int(value_39) & ((1 << 64) - 1)
        value_41 = float(value_40)
        value_42 = value_34 < value_41
        value_43 = value_42
        if value_42:
            value_44 = local_t2p_l57_b6d032597d_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = local_t2p_l58_6c79e4146d_5
            value_49 = value_48
            if math.isnan(value_49):
                value_49 = 0
            elif math.isinf(value_49):
                value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
            else:
                value_49 = int(value_49)
            value_50 = int(value_49) & ((1 << 64) - 1)
            if value_50 < 0 or value_50 >= len(value_47.cells):
                raise PortableFault(1, None)
            value_51 = value_47.cells[value_50]
            value_51 = value_51._value if not value_51._state else value_51.get()
            value_52 = value_51 == 44.0
            value_43 = value_52
        if value_43:
            value_53 = local_t2p_l58_6c79e4146d_5
            value_54 = value_53 + 1.0
            local_t2p_l58_6c79e4146d_5 = value_54
            while True:
                value_55 = local_t2p_l58_6c79e4146d_5
                value_56 = local_t2p_l57_b6d032597d_0
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = len(value_59.cells)
                value_61 = int(value_60) & ((1 << 64) - 1)
                value_62 = float(value_61)
                value_63 = value_55 < value_62
                value_64 = value_63
                if value_63:
                    value_65 = local_t2p_l57_b6d032597d_0
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = local_t2p_l58_6c79e4146d_5
                    value_70 = value_69
                    if math.isnan(value_70):
                        value_70 = 0
                    elif math.isinf(value_70):
                        value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                    else:
                        value_70 = int(value_70)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    if value_71 < 0 or value_71 >= len(value_68.cells):
                        raise PortableFault(1, None)
                    value_72 = value_68.cells[value_71]
                    value_72 = value_72._value if not value_72._state else value_72.get()
                    value_73 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_72, True)
                    value_64 = value_73
                value_74 = value_64
                if not value_74:
                    break
                try:
                    value_75 = local_t2p_l58_6c79e4146d_5
                    value_76 = value_75 + 1.0
                    local_t2p_l58_6c79e4146d_5 = value_76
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
        value_77 = local_t2p_l58_6c79e4146d_5
        value_78 = local_t2p_l57_b6d032597d_0
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = len(value_81.cells)
        value_83 = int(value_82) & ((1 << 64) - 1)
        value_84 = float(value_83)
        value_85 = value_77 < value_84
        value_86 = value_85
        if value_85:
            value_87 = local_t2p_l57_b6d032597d_0
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = local_t2p_l58_6c79e4146d_5
            value_92 = value_91
            if math.isnan(value_92):
                value_92 = 0
            elif math.isinf(value_92):
                value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
            else:
                value_92 = int(value_92)
            value_93 = int(value_92) & ((1 << 64) - 1)
            if value_93 < 0 or value_93 >= len(value_90.cells):
                raise PortableFault(1, None)
            value_94 = value_90.cells[value_93]
            value_94 = value_94._value if not value_94._state else value_94.get()
            value_95 = value_94 == 125.0
            value_86 = value_95
        return value_86
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203 = False
def fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203(state, local_t2p_l147_f90dc91665_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203"
    if not _by_value:
        local_t2p_l147_f90dc91665_0 = local_t2p_l147_f90dc91665_0._value if not local_t2p_l147_f90dc91665_0._state else local_t2p_l147_f90dc91665_0.get()
    global _linked_fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203, unit_4f482208d373, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_e9a86ac3d944, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203 = True
    try:
        value_2 = local_t2p_l147_f90dc91665_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l147_f90dc91665_0
            value_7 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_6, 123.0, True)
            value_5 = value_7
        if value_5:
            local_t2p_l148_6d4368a803_7 = 0.0
            value_9 = local_t2p_l147_f90dc91665_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
            local_t2p_l149_a3697c3e83_11 = value_11
            while True:
                value_13 = local_t2p_l147_f90dc91665_0
                value_14 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_13, True)
                value_15 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_14, True)
                value_16 = value_15
                if not value_16:
                    break
                try:
                    value_17 = local_t2p_l148_6d4368a803_7
                    value_18 = value_17 * 16.0
                    value_19 = local_t2p_l147_f90dc91665_0
                    value_20 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_19, True)
                    value_21 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_20, True)
                    value_22 = value_18 + value_21
                    local_t2p_l148_6d4368a803_7 = value_22
                    value_23 = None
                    try:
                        value_25 = local_t2p_l147_f90dc91665_0
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25._value if not value_25._state else value_25.get()
                        value_24 = value_26
                    except PortableFault as value_27:
                        value_23 = value_27
                        value_24 = None
                    value_28 = local_t2p_l147_f90dc91665_0
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                    value_31 = value_30 + 1.0
                    if value_23 is not None:
                        raise value_23
                    value_24._cell(1).value = value_31
                    value_32 = local_t2p_l148_6d4368a803_7
                    value_33 = value_32 > 1114111.0
                    if value_33:
                        value_34 = local_t2p_l147_f90dc91665_0
                        value_35 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_34, "Invalid Unicode escape", True)
                        return 0.0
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
            value_36 = local_t2p_l147_f90dc91665_0
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
            value_39 = local_t2p_l149_a3697c3e83_11
            value_40 = value_38 == value_39
            value_41 = value_40
            if not value_40:
                value_42 = local_t2p_l147_f90dc91665_0
                value_43 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_42, 125.0, True)
                value_44 = not (value_43)
                value_41 = value_44
            if value_41:
                value_45 = local_t2p_l147_f90dc91665_0
                value_46 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_45, "Invalid Unicode escape", True)
                return 0.0
            else:
                pass
            value_47 = local_t2p_l148_6d4368a803_7
            return value_47
        else:
            pass
        value_48 = local_t2p_l147_f90dc91665_0
        value_49 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_48, True)
        value_50 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_49, True)
        value_51 = value_50
        if value_50:
            value_52 = local_t2p_l147_f90dc91665_0
            value_53 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_52, 1.0, True)
            value_54 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_53, True)
            value_51 = value_54
        value_55 = value_51
        if value_51:
            value_56 = local_t2p_l147_f90dc91665_0
            value_57 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_56, 2.0, True)
            value_58 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_57, True)
            value_55 = value_58
        value_59 = value_55
        if value_55:
            value_60 = local_t2p_l147_f90dc91665_0
            value_61 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_60, 3.0, True)
            value_62 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_61, True)
            value_59 = value_62
        value_63 = not (value_59)
        if value_63:
            value_64 = local_t2p_l147_f90dc91665_0
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
            if value_66:
                value_67 = local_t2p_l147_f90dc91665_0
                value_68 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_67, "Invalid Unicode escape", True)
                return 0.0
            else:
                pass
            return 117.0
        else:
            pass
        value_69 = local_t2p_l147_f90dc91665_0
        value_70 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_69, True)
        value_71 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_70, True)
        value_72 = value_71 * 4096.0
        value_73 = local_t2p_l147_f90dc91665_0
        value_74 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_73, 1.0, True)
        value_75 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_74, True)
        value_76 = value_75 * 256.0
        value_77 = value_72 + value_76
        value_78 = local_t2p_l147_f90dc91665_0
        value_79 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_78, 2.0, True)
        value_80 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_79, True)
        value_81 = value_80 * 16.0
        value_82 = value_77 + value_81
        value_83 = local_t2p_l147_f90dc91665_0
        value_84 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_83, 3.0, True)
        value_85 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_84, True)
        value_86 = value_82 + value_85
        local_t2p_l150_e87f8ce08f_86 = value_86
        value_88 = None
        try:
            value_90 = local_t2p_l147_f90dc91665_0
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_89 = value_91
        except PortableFault as value_92:
            value_88 = value_92
            value_89 = None
        value_93 = local_t2p_l147_f90dc91665_0
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
        value_96 = value_95 + 4.0
        if value_88 is not None:
            raise value_88
        value_89._cell(1).value = value_96
        value_97 = local_t2p_l147_f90dc91665_0
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
        value_100 = value_99
        if value_99:
            value_101 = local_t2p_l150_e87f8ce08f_86
            value_102 = value_101 >= 55296.0
            value_100 = value_102
        value_103 = value_100
        if value_100:
            value_104 = local_t2p_l150_e87f8ce08f_86
            value_105 = value_104 <= 56319.0
            value_103 = value_105
        value_106 = value_103
        if value_103:
            value_107 = local_t2p_l147_f90dc91665_0
            value_108 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_107, True)
            value_109 = value_108 == 92.0
            value_106 = value_109
        value_110 = value_106
        if value_106:
            value_111 = local_t2p_l147_f90dc91665_0
            value_112 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_111, 1.0, True)
            value_113 = value_112 == 117.0
            value_110 = value_113
        value_114 = value_110
        if value_110:
            value_115 = local_t2p_l147_f90dc91665_0
            value_116 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_115, 2.0, True)
            value_117 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_116, True)
            value_114 = value_117
        value_118 = value_114
        if value_114:
            value_119 = local_t2p_l147_f90dc91665_0
            value_120 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_119, 3.0, True)
            value_121 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_120, True)
            value_118 = value_121
        value_122 = value_118
        if value_118:
            value_123 = local_t2p_l147_f90dc91665_0
            value_124 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_123, 4.0, True)
            value_125 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_124, True)
            value_122 = value_125
        value_126 = value_122
        if value_122:
            value_127 = local_t2p_l147_f90dc91665_0
            value_128 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_127, 5.0, True)
            value_129 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_128, True)
            value_126 = value_129
        if value_126:
            value_130 = local_t2p_l147_f90dc91665_0
            value_131 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_130, 2.0, True)
            value_132 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_131, True)
            value_133 = value_132 * 4096.0
            value_134 = local_t2p_l147_f90dc91665_0
            value_135 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_134, 3.0, True)
            value_136 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_135, True)
            value_137 = value_136 * 256.0
            value_138 = value_133 + value_137
            value_139 = local_t2p_l147_f90dc91665_0
            value_140 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_139, 4.0, True)
            value_141 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_140, True)
            value_142 = value_141 * 16.0
            value_143 = value_138 + value_142
            value_144 = local_t2p_l147_f90dc91665_0
            value_145 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_144, 5.0, True)
            value_146 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_145, True)
            value_147 = value_143 + value_146
            local_t2p_l151_9fc4f6207a_147 = value_147
            value_149 = local_t2p_l151_9fc4f6207a_147
            value_150 = value_149 >= 56320.0
            value_151 = value_150
            if value_150:
                value_152 = local_t2p_l151_9fc4f6207a_147
                value_153 = value_152 <= 57343.0
                value_151 = value_153
            if value_151:
                value_154 = None
                try:
                    value_156 = local_t2p_l147_f90dc91665_0
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156._value if not value_156._state else value_156.get()
                    value_155 = value_157
                except PortableFault as value_158:
                    value_154 = value_158
                    value_155 = None
                value_159 = local_t2p_l147_f90dc91665_0
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159._value if not value_159._state else value_159.get()
                value_161 = (value_160._fields[1].get() if value_160._addressed & (1 << 1) else value_160._fields[1])
                value_162 = value_161 + 6.0
                if value_154 is not None:
                    raise value_154
                value_155._cell(1).value = value_162
                value_163 = local_t2p_l150_e87f8ce08f_86
                value_164 = value_163 - 55296.0
                value_165 = value_164 * 1024.0
                value_166 = local_t2p_l151_9fc4f6207a_147
                value_167 = value_166 - 56320.0
                value_168 = value_165 + value_167
                value_169 = value_168 + 65536.0
                return value_169
            else:
                pass
        else:
            pass
        value_170 = local_t2p_l150_e87f8ce08f_86
        return value_170
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8 = False
def fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, local_t2p_l506_edb8dfdf9f_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8"
    if not _by_value:
        local_t2p_l506_edb8dfdf9f_0 = local_t2p_l506_edb8dfdf9f_0._value if not local_t2p_l506_edb8dfdf9f_0._state else local_t2p_l506_edb8dfdf9f_0.get()
    global _linked_fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8 = True
    try:
        value_2 = local_t2p_l506_edb8dfdf9f_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "0", True)
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23 = False
def fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23, unit_232313f05355, unit_5229676a188f, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "search", True)
        def value_3():
            def invoke(argument0, argument1):
                return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.search]", 1.0, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_1, value_2, value_5, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50 = False
def fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50, unit_51fda80c043a, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "RegExp.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc = False
def fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68511_done___in_245597cacc = True
    try:
        value_1 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_68511____aa7c6e23f2(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
