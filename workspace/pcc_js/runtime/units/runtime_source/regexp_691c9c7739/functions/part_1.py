# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754 = False
def fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, local_t2p_l42_cf6373f4d7_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
    global _linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754, unit_4f482208d373, unit_74a9ef478e7d, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754 = True
    try:
        value_2 = local_t2p_l42_cf6373f4d7_0
        value_3 = unit_4f482208d373.fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885(state, value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l43_afdf41e8b9_5 = _Cell(value_5)
        value_7 = local_t2p_l43_afdf41e8b9_5
        value_8 = value_7
        local_t2p_l44_98e87f3811_8 = value_8
        while True:
            value_10 = local_t2p_l42_cf6373f4d7_0
            value_11 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_10, 124.0, True)
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l44_98e87f3811_8
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l42_cf6373f4d7_0
                value_16 = unit_4f482208d373.fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885(state, value_15, True)
                value_17 = value_14.capacity
                try:
                    value_14.cells.append(_Cell(value_16))
                    value_18 = len(value_14.cells)
                    value_14.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                    if value_14.capacity != value_17:
                        value_14.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
        value_19 = local_t2p_l44_98e87f3811_8
        value_20 = unit_efc399a19347.fn_t2p_rt_regexp_ts_choices_7000____fc373ec304(state, value_19, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615 = False
def fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615(state, local_t2p_l173_06567c6827_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615"
    if not _by_value:
        local_t2p_l173_06567c6827_0 = local_t2p_l173_06567c6827_0._value if not local_t2p_l173_06567c6827_0._state else local_t2p_l173_06567c6827_0.get()
    global _linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615 = True
    try:
        value_2 = local_t2p_l173_06567c6827_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l173_06567c6827_0
            value_7 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_6, True)
            value_8 = value_7 == 112.0
            value_9 = value_8
            if not value_8:
                value_10 = local_t2p_l173_06567c6827_0
                value_11 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_10, True)
                value_12 = value_11 == 80.0
                value_9 = value_12
            value_5 = value_9
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936 = False
def fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, local_t2p_l174_40543aba3e_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
    global _linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936, unit_51fda80c043a, unit_716063a2aab9, unit_e9a86ac3d944, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936 = True
    try:
        local_t2p_l175_9a4619eb6b_1 = 0.0
        while True:
            value_3 = local_t2p_l175_9a4619eb6b_1
            value_4 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98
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
                value_11 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l175_9a4619eb6b_1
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
                value_17 = local_t2p_l174_40543aba3e_0
                value_18 = value_16 != value_17
                if value_18:
                    raise _Continue()
                else:
                    pass
                value_19 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98
                value_19 = value_19._value if not value_19._state else value_19.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l175_9a4619eb6b_1
                value_22 = value_21 + 1.0
                value_23 = value_22
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                if value_24 < 0 or value_24 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_25 = value_20.cells[value_24]
                value_25 = value_25._value if not value_25._state else value_25.get()
                value_26 = value_25.encode('utf-16-le')
                def value_27(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_28 = value_27(value_26)
                local_t2p_l176_e12fe5541c_28 = _Cell(value_28)
                value_30 = local_t2p_l176_e12fe5541c_28
                value_31 = value_30
                local_t2p_l177_6943ff4e80_31 = value_31
                value_33 = _Vector([], 0)
                local_t2p_l178_3fae759af4_33 = _Cell(value_33)
                value_35 = local_t2p_l178_3fae759af4_33
                value_36 = value_35
                local_t2p_l179_3f91bb9e57_36 = value_36
                local_t2p_l180_1b5db7117d_37 = 0.0
                local_t2p_l181_d33c509333_38 = 0.0
                while True:
                    value_40 = local_t2p_l181_d33c509333_38
                    value_41 = local_t2p_l177_6943ff4e80_31
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = len(value_42.cells)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = float(value_44)
                    value_46 = value_40 <= value_45
                    value_47 = value_46
                    if not value_47:
                        break
                    try:
                        value_48 = local_t2p_l181_d33c509333_38
                        value_49 = local_t2p_l177_6943ff4e80_31
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = len(value_50.cells)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = float(value_52)
                        value_54 = value_48 < value_53
                        value_55 = value_54
                        if value_54:
                            value_56 = local_t2p_l177_6943ff4e80_31
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = local_t2p_l181_d33c509333_38
                            value_59 = value_58
                            if math.isnan(value_59):
                                value_59 = 0
                            elif math.isinf(value_59):
                                value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                            else:
                                value_59 = int(value_59)
                            value_60 = int(value_59) & ((1 << 64) - 1)
                            if value_60 < 0 or value_60 >= len(value_57.cells):
                                raise PortableFault(1, None)
                            value_61 = value_57.cells[value_60]
                            value_61 = value_61._value if not value_61._state else value_61.get()
                            value_62 = value_61 != 32.0
                            value_55 = value_62
                        if value_55:
                            raise _Continue()
                        else:
                            pass
                        value_63 = local_t2p_l179_3f91bb9e57_36
                        value_64 = local_t2p_l177_6943ff4e80_31
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64._value if not value_64._state else value_64.get()
                        value_66 = local_t2p_l180_1b5db7117d_37
                        value_67 = value_66
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        value_69 = local_t2p_l181_d33c509333_38
                        value_70 = value_69
                        if math.isnan(value_70):
                            value_70 = 0
                        elif math.isinf(value_70):
                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                        else:
                            value_70 = int(value_70)
                        value_71 = int(value_70) & ((1 << 64) - 1)
                        if value_68 < 0 or value_71 < value_68 or value_71 > len(value_65.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_72 = bytearray()
                        for value_73 in range(value_68, value_71):
                            value_74 = value_65.cells[value_73]
                            value_74 = value_74._value if not value_74._state else value_74.get()
                            if not (0 <= value_74 <= 65535) or int(value_74) != value_74:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_75 = int(value_74)
                            value_72.append(value_75 & 255)
                            value_72.append(value_75 >> 8)
                        try:
                            value_76 = value_72.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, value_76, True)
                        value_78 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_63, value_77, True)
                        value_79 = local_t2p_l181_d33c509333_38
                        value_80 = value_79 + 1.0
                        local_t2p_l180_1b5db7117d_37 = value_80
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_81 = local_t2p_l181_d33c509333_38
                        value_82 = value_81 + 1.0
                        local_t2p_l181_d33c509333_38 = value_82
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_83 = local_t2p_l179_3f91bb9e57_36
                value_84 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_83, True)
                return value_84
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_85 = local_t2p_l175_9a4619eb6b_1
                value_86 = value_85 + 2.0
                local_t2p_l175_9a4619eb6b_1 = value_86
            except _Continue:
                continue
            except _Break:
                break
        value_87 = local_t2p_l174_40543aba3e_0
        value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, value_87, True)
        return value_88
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e = False
def fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e(state, local_t2p_l206_5d7f623191_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e"
    if not _by_value:
        local_t2p_l206_5d7f623191_0 = local_t2p_l206_5d7f623191_0._value if not local_t2p_l206_5d7f623191_0._state else local_t2p_l206_5d7f623191_0.get()
    global _linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e, unit_4f482208d373, unit_74a9ef478e7d, unit_8464c6923070, unit_9770eb13ba5c, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l206_5d7f623191_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l206_5d7f623191_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = local_t2p_l206_5d7f623191_0
        value_12 = fn_t2p_rt_regexp_ts_atProperty_21674____12c08d9615(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l206_5d7f623191_0
            value_14 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c(state, value_13, False, True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l206_5d7f623191_0
        value_16 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c(state, value_15, True)
        local_t2p_l207_f203ca8f52_16 = value_16
        value_18 = local_t2p_l207_f203ca8f52_16
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = len(value_19.cells)
        value_21 = int(value_20) & ((1 << 64) - 1)
        value_22 = float(value_21)
        value_23 = value_22 > 0.0
        if value_23:
            value_24 = local_t2p_l206_5d7f623191_0
            value_25 = local_t2p_l207_f203ca8f52_16
            value_26 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_24, value_25, False, True)
            return value_26
        else:
            pass
        value_27 = local_t2p_l206_5d7f623191_0
        value_28 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_27, True)
        local_t2p_l208_22c452a454_28 = value_28
        value_30 = local_t2p_l208_22c452a454_28
        value_31 = value_30 >= 49.0
        value_32 = value_31
        if value_31:
            value_33 = local_t2p_l208_22c452a454_28
            value_34 = value_33 <= 57.0
            value_32 = value_34
        if value_32:
            value_35 = local_t2p_l206_5d7f623191_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
            local_t2p_l209_724b6680cc_37 = value_37
            value_39 = local_t2p_l206_5d7f623191_0
            value_40 = unit_4f482208d373.fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, value_39, True)
            local_t2p_l210_0f00f135c2_40 = value_40
            value_42 = local_t2p_l210_0f00f135c2_40
            value_43 = local_t2p_l206_5d7f623191_0
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[8].get() if value_44._addressed & (1 << 8) else value_44._fields[8])
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = len(value_46.cells)
            value_48 = int(value_47) & ((1 << 64) - 1)
            value_49 = float(value_48)
            value_50 = value_42 < value_49
            if value_50:
                value_51 = local_t2p_l206_5d7f623191_0
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
                if value_53:
                    value_54 = 18.0
                else:
                    value_54 = 10.0
                value_55 = _Cell(value_54)
                value_56 = local_t2p_l210_0f00f135c2_40
                value_57 = _Cell(value_56)
                value_58 = _Vector([value_55, value_57], 2)
                local_t2p_l211_804722c2e7_58 = _Cell(value_58)
                value_60 = local_t2p_l211_804722c2e7_58
                value_61 = value_60
                return value_61
            else:
                pass
            value_62 = None
            try:
                value_64 = local_t2p_l206_5d7f623191_0
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_63 = value_65
            except PortableFault as value_66:
                value_62 = value_66
                value_63 = None
            value_67 = local_t2p_l209_724b6680cc_37
            if value_62 is not None:
                raise value_62
            value_63._cell(1).value = value_67
            value_68 = local_t2p_l206_5d7f623191_0
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
            if value_70:
                value_71 = local_t2p_l206_5d7f623191_0
                value_72 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_71, "Invalid escape", True)
                return value_72
            else:
                pass
        else:
            pass
        value_73 = local_t2p_l208_22c452a454_28
        value_74 = value_73 == 107.0
        value_75 = value_74
        if value_74:
            value_76 = local_t2p_l206_5d7f623191_0
            value_77 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hasNames_25824____7873aeebf6(state, value_76, True)
            value_75 = value_77
        if value_75:
            value_78 = None
            try:
                value_80 = local_t2p_l206_5d7f623191_0
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_79 = value_81
            except PortableFault as value_82:
                value_78 = value_82
                value_79 = None
            value_83 = local_t2p_l206_5d7f623191_0
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
            value_86 = value_85 + 1.0
            if value_78 is not None:
                raise value_78
            value_79._cell(1).value = value_86
            value_87 = local_t2p_l206_5d7f623191_0
            value_88 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_87, 60.0, True)
            value_89 = not (value_88)
            if value_89:
                value_90 = local_t2p_l206_5d7f623191_0
                value_91 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_90, "Invalid named reference", True)
                return value_91
            else:
                pass
            value_92 = local_t2p_l206_5d7f623191_0
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
            local_t2p_l212_c44a312e45_94 = value_94
            while True:
                value_96 = local_t2p_l206_5d7f623191_0
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                value_99 = local_t2p_l206_5d7f623191_0
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99._value if not value_99._state else value_99.get()
                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101._value if not value_101._state else value_101.get()
                value_103 = len(value_102.cells)
                value_104 = int(value_103) & ((1 << 64) - 1)
                value_105 = float(value_104)
                value_106 = value_98 < value_105
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l206_5d7f623191_0
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108._value if not value_108._state else value_108.get()
                    value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110._value if not value_110._state else value_110.get()
                    value_112 = local_t2p_l206_5d7f623191_0
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112._value if not value_112._state else value_112.get()
                    value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                    value_115 = value_114
                    if math.isnan(value_115):
                        value_115 = 0
                    elif math.isinf(value_115):
                        value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                    else:
                        value_115 = int(value_115)
                    value_116 = int(value_115) & ((1 << 64) - 1)
                    if value_116 < 0 or value_116 >= len(value_111.cells):
                        raise PortableFault(1, None)
                    value_117 = value_111.cells[value_116]
                    value_117 = value_117._value if not value_117._state else value_117.get()
                    value_118 = value_117 != 62.0
                    value_107 = value_118
                value_119 = value_107
                if not value_119:
                    break
                try:
                    value_120 = None
                    try:
                        value_122 = local_t2p_l206_5d7f623191_0
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122._value if not value_122._state else value_122.get()
                        value_121 = value_123
                    except PortableFault as value_124:
                        value_120 = value_124
                        value_121 = None
                    value_125 = local_t2p_l206_5d7f623191_0
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125._value if not value_125._state else value_125.get()
                    value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
                    value_128 = value_127 + 1.0
                    if value_120 is not None:
                        raise value_120
                    value_121._cell(1).value = value_128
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
            value_129 = local_t2p_l206_5d7f623191_0
            value_130 = local_t2p_l212_c44a312e45_94
            value_131 = local_t2p_l206_5d7f623191_0
            if value_131 is None:
                raise PortableFault(1, None)
            value_132 = value_131._value if not value_131._state else value_131.get()
            value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
            value_134 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052(state, value_129, value_130, value_133, True)
            local_t2p_l213_82c75efeee_134 = value_134
            value_136 = local_t2p_l206_5d7f623191_0
            value_137 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_136, 62.0, True)
            value_138 = not (value_137)
            if value_138:
                value_139 = local_t2p_l206_5d7f623191_0
                value_140 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_139, "Invalid named reference", True)
                return value_140
            else:
                pass
            local_t2p_l214_0cab2ba1c0_140 = 1.0
            while True:
                value_142 = local_t2p_l214_0cab2ba1c0_140
                value_143 = local_t2p_l206_5d7f623191_0
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_145 = (value_144._fields[8].get() if value_144._addressed & (1 << 8) else value_144._fields[8])
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145._value if not value_145._state else value_145.get()
                value_147 = len(value_146.cells)
                value_148 = int(value_147) & ((1 << 64) - 1)
                value_149 = float(value_148)
                value_150 = value_142 < value_149
                value_151 = value_150
                if not value_151:
                    break
                try:
                    value_152 = local_t2p_l206_5d7f623191_0
                    if value_152 is None:
                        raise PortableFault(1, None)
                    value_153 = value_152._value if not value_152._state else value_152.get()
                    value_154 = (value_153._fields[8].get() if value_153._addressed & (1 << 8) else value_153._fields[8])
                    if value_154 is None:
                        raise PortableFault(1, None)
                    value_155 = value_154._value if not value_154._state else value_154.get()
                    value_156 = local_t2p_l214_0cab2ba1c0_140
                    value_157 = value_156
                    if math.isnan(value_157):
                        value_157 = 0
                    elif math.isinf(value_157):
                        value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                    else:
                        value_157 = int(value_157)
                    value_158 = int(value_157) & ((1 << 64) - 1)
                    if value_158 < 0 or value_158 >= len(value_155.cells):
                        raise PortableFault(1, None)
                    value_159 = value_155.cells[value_158]
                    value_159 = value_159._value if not value_159._state else value_159.get()
                    value_160 = local_t2p_l213_82c75efeee_134
                    value_161 = value_159 == value_160
                    if value_161:
                        value_162 = local_t2p_l206_5d7f623191_0
                        if value_162 is None:
                            raise PortableFault(1, None)
                        value_163 = value_162._value if not value_162._state else value_162.get()
                        value_164 = (value_163._fields[4].get() if value_163._addressed & (1 << 4) else value_163._fields[4])
                        if value_164:
                            value_165 = 18.0
                        else:
                            value_165 = 10.0
                        value_166 = _Cell(value_165)
                        value_167 = local_t2p_l214_0cab2ba1c0_140
                        value_168 = _Cell(value_167)
                        value_169 = _Vector([value_166, value_168], 2)
                        local_t2p_l215_d22d0faa12_169 = _Cell(value_169)
                        value_171 = local_t2p_l215_d22d0faa12_169
                        value_172 = value_171
                        return value_172
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_173 = local_t2p_l214_0cab2ba1c0_140
                    value_174 = value_173 + 1.0
                    local_t2p_l214_0cab2ba1c0_140 = value_174
                except _Continue:
                    continue
                except _Break:
                    break
            value_175 = local_t2p_l206_5d7f623191_0
            value_176 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_175, "Invalid named capture referenced", True)
            return value_176
        else:
            pass
        value_177 = local_t2p_l206_5d7f623191_0
        value_178 = local_t2p_l206_5d7f623191_0
        value_179 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6(state, value_178, False, True)
        value_180 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, value_177, value_179, True)
        return value_180
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2, local_t2p_l339_697156627f_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859"
    if not _by_value:
        local_t2p_l336_38fbb941ca_0 = local_t2p_l336_38fbb941ca_0._value if not local_t2p_l336_38fbb941ca_0._state else local_t2p_l336_38fbb941ca_0.get()
        local_t2p_l337_e2a8cb9c5b_1 = local_t2p_l337_e2a8cb9c5b_1._value if not local_t2p_l337_e2a8cb9c5b_1._state else local_t2p_l337_e2a8cb9c5b_1.get()
        local_t2p_l338_73e917c1d2_2 = local_t2p_l338_73e917c1d2_2._value if not local_t2p_l338_73e917c1d2_2._state else local_t2p_l338_73e917c1d2_2.get()
        local_t2p_l339_697156627f_3 = local_t2p_l339_697156627f_3._value if not local_t2p_l339_697156627f_3._state else local_t2p_l339_697156627f_3.get()
    try:
        local_t2p_l340_8671252379_4 = 0.0
        value_6 = local_t2p_l338_73e917c1d2_2
        local_t2p_l341_e05c5baa67_6 = value_6
        while True:
            value_8 = local_t2p_l340_8671252379_4
            value_9 = local_t2p_l341_e05c5baa67_6
            value_10 = value_8 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l340_8671252379_4
                value_13 = local_t2p_l341_e05c5baa67_6
                value_14 = local_t2p_l340_8671252379_4
                value_15 = value_13 - value_14
                value_16 = local_t2p_l341_e05c5baa67_6
                value_17 = local_t2p_l340_8671252379_4
                value_18 = value_16 - value_17
                if 2.0 == 0.0:
                    value_19 = float('nan')
                else:
                    try:
                        value_19 = math.fmod(value_18, 2.0)
                    except ValueError:
                        value_19 = float('nan')
                value_20 = value_15 - value_19
                if 2.0 == 0.0:
                    value_21 = float('nan') if value_20 == 0.0 or math.isnan(value_20) else math.copysign(float('inf'), value_20 * math.copysign(1.0, 2.0))
                else:
                    value_21 = value_20 / 2.0
                value_22 = value_12 + value_21
                local_t2p_l342_b343c6b969_22 = value_22
                value_24 = local_t2p_l339_697156627f_3
                value_25 = local_t2p_l336_38fbb941ca_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l337_e2a8cb9c5b_1
                value_28 = value_27 + 3.0
                value_29 = local_t2p_l342_b343c6b969_22
                value_30 = 2.0 * value_29
                value_31 = value_28 + value_30
                value_32 = value_31
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_34 = value_26.cells[value_33]
                value_34 = value_34._value if not value_34._state else value_34.get()
                value_35 = value_24 < value_34
                if value_35:
                    value_36 = local_t2p_l342_b343c6b969_22
                    local_t2p_l341_e05c5baa67_6 = value_36
                else:
                    value_37 = local_t2p_l339_697156627f_3
                    value_38 = local_t2p_l336_38fbb941ca_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l337_e2a8cb9c5b_1
                    value_41 = value_40 + 4.0
                    value_42 = local_t2p_l342_b343c6b969_22
                    value_43 = 2.0 * value_42
                    value_44 = value_41 + value_43
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_47 = value_39.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    value_48 = value_37 > value_47
                    if value_48:
                        value_49 = local_t2p_l342_b343c6b969_22
                        value_50 = value_49 + 1.0
                        local_t2p_l340_8671252379_4 = value_50
                    else:
                        return True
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf = False
def fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf, unit_232313f05355, unit_5a6dc32cde16, unit_881de94e997a, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "matchAll", True)
        def value_3():
            def invoke(argument0, argument1):
                return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.matchAll]", 1.0, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_1, value_2, value_5, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e = False
def fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_2037_done___ini_2209ca734e = True
    try:
        value_1 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e = False
def fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69529_done___in_878c6cbb5e = True
    try:
        value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd = False
def fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69917_done___in_e80ed6f3bd = True
    try:
        value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674 = False
def fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70339_done___in_2f3671b674 = True
    try:
        value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e = False
def fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e = True
    try:
        value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_70828____ada6dd75f3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
