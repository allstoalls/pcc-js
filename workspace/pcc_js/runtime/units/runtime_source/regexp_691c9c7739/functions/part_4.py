# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1 = False
def fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1"
    if not _by_value:
        local_t2p_l218_d0778f7314_0 = local_t2p_l218_d0778f7314_0._value if not local_t2p_l218_d0778f7314_0._state else local_t2p_l218_d0778f7314_0.get()
        local_t2p_l219_02df5149c4_1 = local_t2p_l219_02df5149c4_1._value if not local_t2p_l219_02df5149c4_1._state else local_t2p_l219_02df5149c4_1.get()
    global _linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_efc399a19347, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1 = True
    try:
        value_3 = local_t2p_l218_d0778f7314_0
        value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3, True)
        local_t2p_l220_e44eb8cb0e_4 = value_4
        value_6 = local_t2p_l220_e44eb8cb0e_4
        value_7 = value_6 < 0.0
        if value_7:
            value_8 = local_t2p_l218_d0778f7314_0
            value_9 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_8, "Unterminated character class", True)
            return False
        else:
            pass
        value_10 = local_t2p_l220_e44eb8cb0e_4
        value_11 = value_10 == 92.0
        if value_11:
            value_12 = None
            try:
                value_14 = local_t2p_l218_d0778f7314_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_13 = value_15
            except PortableFault as value_16:
                value_12 = value_16
                value_13 = None
            value_17 = local_t2p_l218_d0778f7314_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            value_20 = value_19 + 1.0
            if value_12 is not None:
                raise value_12
            value_13._cell(1).value = value_20
            value_21 = local_t2p_l218_d0778f7314_0
            value_22 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615(state, value_21, True)
            if value_22:
                value_23 = local_t2p_l219_02df5149c4_1
                value_24 = local_t2p_l218_d0778f7314_0
                value_25 = unit_efc399a19347.fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2(state, value_24, True, True)
                value_26 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_23, value_25, True)
                return False
            else:
                pass
            value_27 = local_t2p_l218_d0778f7314_0
            value_28 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c(state, value_27, True)
            local_t2p_l221_d6c300ab65_28 = value_28
            value_30 = local_t2p_l221_d6c300ab65_28
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = value_34 > 0.0
            if value_35:
                value_36 = local_t2p_l219_02df5149c4_1
                value_37 = local_t2p_l221_d6c300ab65_28
                value_38 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_36, value_37, True)
                return False
            else:
                pass
            value_39 = local_t2p_l218_d0778f7314_0
            value_40 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6(state, value_39, True, True)
            local_t2p_l222_6f0d581dde_40 = value_40
            value_42 = local_t2p_l219_02df5149c4_1
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = local_t2p_l222_6f0d581dde_40
            value_45 = value_43.capacity
            try:
                value_43.cells.append(_Cell(value_44))
                value_46 = len(value_43.cells)
                value_43.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                if value_43.capacity != value_45:
                    value_43.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_47 = local_t2p_l219_02df5149c4_1
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = local_t2p_l222_6f0d581dde_40
            value_50 = value_48.capacity
            try:
                value_48.cells.append(_Cell(value_49))
                value_51 = len(value_48.cells)
                value_48.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                if value_48.capacity != value_50:
                    value_48.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            return True
        else:
            pass
        value_52 = local_t2p_l218_d0778f7314_0
        value_53 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_52, True)
        local_t2p_l223_5ab93ccfa9_53 = value_53
        value_55 = local_t2p_l219_02df5149c4_1
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = local_t2p_l223_5ab93ccfa9_53
        value_58 = value_56.capacity
        try:
            value_56.cells.append(_Cell(value_57))
            value_59 = len(value_56.cells)
            value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
            if value_56.capacity != value_58:
                value_56.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_60 = local_t2p_l219_02df5149c4_1
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = local_t2p_l223_5ab93ccfa9_53
        value_63 = value_61.capacity
        try:
            value_61.cells.append(_Cell(value_62))
            value_64 = len(value_61.cells)
            value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
            if value_61.capacity != value_63:
                value_61.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc = False
def fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
        local_t2p_l226_6c9e9c148d_1 = local_t2p_l226_6c9e9c148d_1._value if not local_t2p_l226_6c9e9c148d_1._state else local_t2p_l226_6c9e9c148d_1.get()
    global _linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc, unit_4f482208d373, unit_9770eb13ba5c, unit_978244ecfe9e, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc = True
    try:
        value_3 = local_t2p_l225_a8efe57cb0_0
        value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3, True)
        local_t2p_l227_2d4d13c241_4 = value_4
        value_6 = local_t2p_l227_2d4d13c241_4
        value_7 = value_6 == 40.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l227_2d4d13c241_4
            value_10 = value_9 == 41.0
            value_8 = value_10
        value_11 = value_8
        if not value_8:
            value_12 = local_t2p_l227_2d4d13c241_4
            value_13 = value_12 == 45.0
            value_11 = value_13
        value_14 = value_11
        if not value_11:
            value_15 = local_t2p_l227_2d4d13c241_4
            value_16 = value_15 == 47.0
            value_14 = value_16
        value_17 = value_14
        if not value_14:
            value_18 = local_t2p_l227_2d4d13c241_4
            value_19 = value_18 == 91.0
            value_17 = value_19
        value_20 = value_17
        if not value_17:
            value_21 = local_t2p_l227_2d4d13c241_4
            value_22 = value_21 == 93.0
            value_20 = value_22
        value_23 = value_20
        if not value_20:
            value_24 = local_t2p_l227_2d4d13c241_4
            value_25 = value_24 == 123.0
            value_23 = value_25
        value_26 = value_23
        if not value_23:
            value_27 = local_t2p_l227_2d4d13c241_4
            value_28 = value_27 == 124.0
            value_26 = value_28
        value_29 = value_26
        if not value_26:
            value_30 = local_t2p_l227_2d4d13c241_4
            value_31 = value_30 == 125.0
            value_29 = value_31
        if value_29:
            value_32 = local_t2p_l225_a8efe57cb0_0
            value_33 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_32, "Invalid character in character class", True)
            return False
        else:
            pass
        value_34 = local_t2p_l227_2d4d13c241_4
        value_35 = local_t2p_l225_a8efe57cb0_0
        value_36 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_35, 1.0, True)
        value_37 = value_34 == value_36
        value_38 = value_37
        if value_37:
            value_39 = local_t2p_l227_2d4d13c241_4
            value_40 = unit_4f482208d373.fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a(state, value_39, True)
            value_41 = value_40
            if not value_40:
                value_42 = local_t2p_l227_2d4d13c241_4
                value_43 = value_42 == 36.0
                value_41 = value_43
            value_44 = value_41
            if not value_41:
                value_45 = local_t2p_l227_2d4d13c241_4
                value_46 = value_45 == 42.0
                value_44 = value_46
            value_47 = value_44
            if not value_44:
                value_48 = local_t2p_l227_2d4d13c241_4
                value_49 = value_48 == 43.0
                value_47 = value_49
            value_50 = value_47
            if not value_47:
                value_51 = local_t2p_l227_2d4d13c241_4
                value_52 = value_51 == 46.0
                value_50 = value_52
            value_53 = value_50
            if not value_50:
                value_54 = local_t2p_l227_2d4d13c241_4
                value_55 = value_54 == 63.0
                value_53 = value_55
            value_56 = value_53
            if not value_53:
                value_57 = local_t2p_l227_2d4d13c241_4
                value_58 = value_57 == 94.0
                value_56 = value_58
            value_38 = value_56
        if value_38:
            value_59 = local_t2p_l225_a8efe57cb0_0
            value_60 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_59, "Invalid set operation in character class", True)
            return False
        else:
            pass
        value_61 = local_t2p_l227_2d4d13c241_4
        value_62 = value_61 == 92.0
        value_63 = value_62
        if value_62:
            value_64 = local_t2p_l225_a8efe57cb0_0
            value_65 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_64, 1.0, True)
            value_66 = value_65 == 113.0
            value_63 = value_66
        value_67 = value_63
        if value_63:
            value_68 = local_t2p_l225_a8efe57cb0_0
            value_69 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_68, 2.0, True)
            value_70 = value_69 == 123.0
            value_67 = value_70
        if value_67:
            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Unicode set string disjunction requires variable-length alternatives", True)
            return False
        else:
            pass
        value_72 = local_t2p_l225_a8efe57cb0_0
        value_73 = local_t2p_l226_6c9e9c148d_1
        value_74 = fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, value_72, value_73, True)
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1, local_t2p_l326_c078a6d1d4_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a"
    if not _by_value:
        local_t2p_l324_b4cf9a5979_0 = local_t2p_l324_b4cf9a5979_0._value if not local_t2p_l324_b4cf9a5979_0._state else local_t2p_l324_b4cf9a5979_0.get()
        local_t2p_l325_70cef00322_1 = local_t2p_l325_70cef00322_1._value if not local_t2p_l325_70cef00322_1._state else local_t2p_l325_70cef00322_1.get()
        local_t2p_l326_c078a6d1d4_2 = local_t2p_l326_c078a6d1d4_2._value if not local_t2p_l326_c078a6d1d4_2._state else local_t2p_l326_c078a6d1d4_2.get()
    try:
        value_4 = local_t2p_l324_b4cf9a5979_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l325_70cef00322_1
        value_7 = value_6
        if math.isnan(value_7):
            value_7 = 0
        elif math.isinf(value_7):
            value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
        else:
            value_7 = int(value_7)
        value_8 = int(value_7) & ((1 << 64) - 1)
        if value_8 < 0 or value_8 >= len(value_5.cells):
            raise PortableFault(1, None)
        value_9 = value_5.cells[value_8]
        value_9 = value_9._value if not value_9._state else value_9.get()
        local_t2p_l327_e6eb69a503_9 = value_9
        value_11 = local_t2p_l326_c078a6d1d4_2
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l327_e6eb69a503_9
            value_14 = value_13 >= 55296.0
            value_12 = value_14
        value_15 = value_12
        if value_12:
            value_16 = local_t2p_l327_e6eb69a503_9
            value_17 = value_16 <= 56319.0
            value_15 = value_17
        value_18 = value_15
        if value_15:
            value_19 = local_t2p_l325_70cef00322_1
            value_20 = value_19 + 1.0
            value_21 = local_t2p_l324_b4cf9a5979_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 < value_25
            value_18 = value_26
        if value_18:
            value_27 = local_t2p_l324_b4cf9a5979_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = local_t2p_l325_70cef00322_1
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
            local_t2p_l328_670452ffce_33 = value_33
            value_35 = local_t2p_l328_670452ffce_33
            value_36 = value_35 >= 56320.0
            value_37 = value_36
            if value_36:
                value_38 = local_t2p_l328_670452ffce_33
                value_39 = value_38 <= 57343.0
                value_37 = value_39
            if value_37:
                value_40 = local_t2p_l327_e6eb69a503_9
                value_41 = value_40 - 55296.0
                value_42 = value_41 * 1024.0
                value_43 = local_t2p_l328_670452ffce_33
                value_44 = value_43 - 56320.0
                value_45 = value_42 + value_44
                value_46 = value_45 + 65536.0
                return value_46
            else:
                pass
        else:
            pass
        value_47 = local_t2p_l327_e6eb69a503_9
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364 = False
def fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, local_t2p_l402_f15f260e94_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364"
    if not _by_value:
        local_t2p_l402_f15f260e94_0 = local_t2p_l402_f15f260e94_0._value if not local_t2p_l402_f15f260e94_0._state else local_t2p_l402_f15f260e94_0.get()
    global _linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364 = True
    try:
        value_2 = local_t2p_l402_f15f260e94_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = local_t2p_l402_f15f260e94_0
            value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l402_f15f260e94_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
        value_12 = value_11 == 3
        if value_12:
            return "[object Array]"
        else:
            pass
        value_13 = local_t2p_l402_f15f260e94_0
        if value_13.tag != 7:
            raise PortableFault(1, None)
        value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
        value_17 = _storage._read_tag_f170232bf178d6(value_16, None)
        value_18 = value_17 == 0
        if value_18:
            local_t2p_l403_6b35d8057f_18 = 0.0
            while True:
                value_20 = local_t2p_l403_6b35d8057f_18
                value_21 = local_t2p_l402_f15f260e94_0
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_20 < value_28
                value_30 = value_29
                if not value_30:
                    break
                try:
                    value_31 = local_t2p_l402_f15f260e94_0
                    if value_31.tag != 7:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l403_6b35d8057f_18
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
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                    value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_41, "toString", True)
                    if value_42:
                        return "[object Object]"
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_43 = local_t2p_l403_6b35d8057f_18
                    value_44 = value_43 + 1.0
                    local_t2p_l403_6b35d8057f_18 = value_44
                except _Continue:
                    continue
                except _Break:
                    break
            value_45 = local_t2p_l402_f15f260e94_0
            if value_45.tag != 7:
                raise PortableFault(1, None)
            value_46 = (value_45._payload[0] if type(value_45._payload) is tuple else value_45._payload[0].get())
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_46, True)
            local_t2p_l404_5f22ac6c13_47 = value_47
            value_49 = local_t2p_l404_5f22ac6c13_47
            value_50 = value_49.tag
            value_51 = value_50 == 1
            if value_51:
                return "[object Object]"
            else:
                pass
            value_52 = local_t2p_l404_5f22ac6c13_47
            value_53 = value_52.tag
            value_54 = value_53 == 7
            value_55 = value_54
            if value_54:
                value_56 = local_t2p_l404_5f22ac6c13_47
                if value_56.tag != 7:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                value_58 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_58 = value_58._value if not value_58._state else value_58.get()
                value_59 = _reference_identity(value_57) == _reference_identity(value_58)
                value_55 = value_59
            if value_55:
                return "#<Object>"
            else:
                pass
        else:
            pass
        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: regular expression receiver inspection for this object kind is not translated yet", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45 = False
def fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45(state, local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45"
    if not _by_value:
        local_t2p_l500_93817ce5d7_0 = local_t2p_l500_93817ce5d7_0._value if not local_t2p_l500_93817ce5d7_0._state else local_t2p_l500_93817ce5d7_0.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpToString_53315____743a80cf45 = True
    try:
        value_3 = "/"
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
        value_5 = local_t2p_l500_93817ce5d7_0
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "source", True)
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_6, True)
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_4, value_7, True)
        local_t2p_l502_99e128b1e4_8 = value_8
        value_10 = local_t2p_l502_99e128b1e4_8
        value_11 = "/"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_10, value_12, True)
        value_14 = local_t2p_l500_93817ce5d7_0
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "flags", True)
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_15, True)
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_13, value_16, True)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb = False
def fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb"
    if not _by_value:
        local_t2p_l526_573d1a5220_0 = local_t2p_l526_573d1a5220_0._value if not local_t2p_l526_573d1a5220_0._state else local_t2p_l526_573d1a5220_0.get()
        local_t2p_l527_e0c5459c24_1 = local_t2p_l527_e0c5459c24_1._value if not local_t2p_l527_e0c5459c24_1._state else local_t2p_l527_e0c5459c24_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb = True
    try:
        value_3 = local_t2p_l526_573d1a5220_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l526_573d1a5220_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._copy_f170232bf178d6(value_9, False)
            local_t2p_l528_c499f3437c_10 = value_10
            value_12 = local_t2p_l528_c499f3437c_10
            value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
            value_14 = value_13 == 24
            if value_14:
                value_15 = local_t2p_l528_c499f3437c_10
                if value_15.tag != 24:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                value_17 = local_t2p_l526_573d1a5220_0
                value_18 = local_t2p_l527_e0c5459c24_1
                if value_16 is None:
                    raise PortableFault(1, None)
                value_19 = value_16.invoke(value_17, value_18)
                return value_19
            else:
                pass
        else:
            pass
        value_20 = local_t2p_l526_573d1a5220_0
        value_21 = fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_20, True)
        value_22 = value_21 + ""
        value_23 = "Method %RegExpStringIteratorPrototype%.next called on incompatible receiver " + value_22
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e(state, local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e"
    if not _by_value:
        local_t2p_l529_e1ecbfe862_0 = local_t2p_l529_e1ecbfe862_0._value if not local_t2p_l529_e1ecbfe862_0._state else local_t2p_l529_e1ecbfe862_0.get()
        local_t2p_l530_ba9203539e_1 = local_t2p_l530_ba9203539e_1._value if not local_t2p_l530_ba9203539e_1._state else local_t2p_l530_ba9203539e_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e, unit_51fda80c043a, unit_5229676a188f, unit_5a6dc32cde16, unit_73e301235121, unit_74a9ef478e7d, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ba81cffc06f1, unit_d79bc5f7d0bd, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e = True
    try:
        value_3 = local_t2p_l530_ba9203539e_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l530_ba9203539e_1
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
        local_t2p_l531_fc838e851f_16 = value_16
        value_18 = local_t2p_l529_e1ecbfe862_0
        value_19 = unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSpecies_54805____2a766ebc22(state, value_18, True)
        local_t2p_l532_691e756ac2_19 = value_19
        value_21 = local_t2p_l529_e1ecbfe862_0
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "flags", True)
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_22, True)
        local_t2p_l533_ecda6dd5e5_23 = value_23
        value_25 = local_t2p_l532_691e756ac2_19
        value_26 = local_t2p_l529_e1ecbfe862_0
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l533_ecda6dd5e5_23
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_27, value_31], 2)
        local_t2p_l534_4bfc2a95c8_32 = _Cell(value_32)
        value_34 = local_t2p_l534_4bfc2a95c8_32
        value_35 = value_34
        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_25, value_35, True)
        local_t2p_l535_ce7ac7303c_36 = value_36
        value_38 = local_t2p_l535_ce7ac7303c_36
        value_39 = local_t2p_l529_e1ecbfe862_0
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "lastIndex", True)
        value_41 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_40, True)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_38, "lastIndex", value_43, True)
        value_45 = local_t2p_l535_ce7ac7303c_36
        value_46 = local_t2p_l531_fc838e851f_16
        value_47 = local_t2p_l533_ecda6dd5e5_23
        value_48 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_47, 103.0, True)
        value_49 = local_t2p_l533_ecda6dd5e5_23
        value_50 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_49, 117.0, True)
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l533_ecda6dd5e5_23
            value_53 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, value_52, 118.0, True)
            value_51 = value_53
        value_54 = unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RegExpIteration_55114___05af41e134(value_45, value_46, value_48, value_51, False, False)
        local_t2p_l536_9efe786c56_54 = _Cell(value_54)
        value_56 = local_t2p_l536_9efe786c56_54
        value_57 = value_56
        local_t2p_l537_b6bbef3564_57 = value_57
        value_59 = local_t2p_l537_b6bbef3564_57
        value_60 = _Cell(value_59)
        def value_61(capture0):
            def invoke(argument1, argument2):
                return unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _Cell(value_62)
                return value_61(value_63)
            return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_static_fn_56481____f4930d7ae7), (state, capture0,))
        value_64 = value_61(value_60)
        local_t2p_l538_5b7157ca52_64 = value_64
        value_66 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = value_66
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_67,))
        value_69 = local_t2p_l538_5b7157ca52_64
        value_70 = value_69
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(24, (value_70,))
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_68, value_71, True)
        value_73 = value_72
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_73,))
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3 = False
def fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "m", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get multiline", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "multiline", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56 = False
def fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56, unit_232313f05355, unit_5a6dc32cde16, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_regExpIteratorNext_5546_c3f8d424cb), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 0.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "next", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3 = False
def fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3, unit_51fda80c043a, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_1, "RegExpStringIterator.prototype", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd = False
def fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70765_done___in_2292dea7bd = True
    try:
        value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_70765____eb9c8c2a50(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
