# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, local_t2p_l15_c11a0aeb31_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
    try:
        value_2 = local_t2p_l15_c11a0aeb31_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = local_t2p_l15_c11a0aeb31_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_4 < value_11
        if value_12:
            value_14 = local_t2p_l15_c11a0aeb31_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = local_t2p_l15_c11a0aeb31_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
            value_21 = value_20
            if math.isnan(value_21):
                value_21 = 0
            elif math.isinf(value_21):
                value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
            else:
                value_21 = int(value_21)
            value_22 = int(value_21) & ((1 << 64) - 1)
            if value_22 < 0 or value_22 >= len(value_17.cells):
                raise PortableFault(1, None)
            value_23 = value_17.cells[value_22]
            value_23 = value_23._value if not value_23._state else value_23.get()
            value_13 = value_23
        else:
            value_24 = -(1.0)
            value_13 = value_24
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_isSyntaxChar_4357____1e1ea969b6(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isSyntaxChar_4357____1e1ea969b6"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    _leaf_result = None
    value_2 = local_t2p_l23_70c7383ef8_0
    value_3 = value_2 == 94.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l23_70c7383ef8_0
        value_6 = value_5 == 36.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l23_70c7383ef8_0
        value_9 = value_8 == 92.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l23_70c7383ef8_0
        value_12 = value_11 == 46.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l23_70c7383ef8_0
        value_15 = value_14 == 42.0
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l23_70c7383ef8_0
        value_18 = value_17 == 43.0
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l23_70c7383ef8_0
        value_21 = value_20 == 63.0
        value_19 = value_21
    value_22 = value_19
    if not value_19:
        value_23 = local_t2p_l23_70c7383ef8_0
        value_24 = value_23 == 40.0
        value_22 = value_24
    value_25 = value_22
    if not value_22:
        value_26 = local_t2p_l23_70c7383ef8_0
        value_27 = value_26 == 41.0
        value_25 = value_27
    value_28 = value_25
    if not value_25:
        value_29 = local_t2p_l23_70c7383ef8_0
        value_30 = value_29 == 91.0
        value_28 = value_30
    value_31 = value_28
    if not value_28:
        value_32 = local_t2p_l23_70c7383ef8_0
        value_33 = value_32 == 93.0
        value_31 = value_33
    value_34 = value_31
    if not value_31:
        value_35 = local_t2p_l23_70c7383ef8_0
        value_36 = value_35 == 123.0
        value_34 = value_36
    value_37 = value_34
    if not value_34:
        value_38 = local_t2p_l23_70c7383ef8_0
        value_39 = value_38 == 125.0
        value_37 = value_39
    value_40 = value_37
    if not value_37:
        value_41 = local_t2p_l23_70c7383ef8_0
        value_42 = value_41 == 124.0
        value_40 = value_42
    value_43 = value_40
    if not value_40:
        value_44 = local_t2p_l23_70c7383ef8_0
        value_45 = value_44 == 47.0
        value_43 = value_45
    _leaf_result = value_43
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677 = False
def fn_t2p_rt_regexp_ts_counted_13850____5612539677(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4, local_t2p_l114_c1b047f1d0_5, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_counted_13850____5612539677"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l111_90fcc95819_2 = local_t2p_l111_90fcc95819_2._value if not local_t2p_l111_90fcc95819_2._state else local_t2p_l111_90fcc95819_2.get()
        local_t2p_l112_d2555c70f0_3 = local_t2p_l112_d2555c70f0_3._value if not local_t2p_l112_d2555c70f0_3._state else local_t2p_l112_d2555c70f0_3.get()
        local_t2p_l113_2af19f2002_4 = local_t2p_l113_2af19f2002_4._value if not local_t2p_l113_2af19f2002_4._state else local_t2p_l113_2af19f2002_4.get()
        local_t2p_l114_c1b047f1d0_5 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
    global _linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677, unit_ea7d341df42a, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_counted_13850____5612539677 = True
    try:
        value_7 = local_t2p_l109_9cb708f1bd_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
        local_t2p_l115_7d3eede67d_9 = value_9
        value_11 = local_t2p_l109_9cb708f1bd_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[9].get() if value_12._addressed & (1 << 9) else value_12._fields[9])
        value_14 = value_13 + 1.0
        local_t2p_l116_1b5eaeac14_14 = value_14
        value_16 = None
        try:
            value_18 = local_t2p_l109_9cb708f1bd_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = local_t2p_l109_9cb708f1bd_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[9].get() if value_22._addressed & (1 << 9) else value_22._fields[9])
        value_24 = value_23 + 2.0
        if value_16 is not None:
            raise value_16
        value_17._cell(9).value = value_24
        value_25 = local_t2p_l111_90fcc95819_2
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = len(value_26.cells)
        value_28 = int(value_27) & ((1 << 64) - 1)
        value_29 = float(value_28)
        value_30 = local_t2p_l110_ea352cdc7a_1
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = len(value_31.cells)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = float(value_33)
        value_35 = value_29 + value_34
        local_t2p_l117_eddef7ff3e_35 = value_35
        value_37 = _Cell(19.0)
        value_38 = local_t2p_l115_7d3eede67d_9
        value_39 = _Cell(value_38)
        value_40 = _Cell(20.0)
        value_41 = local_t2p_l115_7d3eede67d_9
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l112_d2555c70f0_3
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l113_2af19f2002_4
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l114_c1b047f1d0_5
        if value_47:
            value_48 = 1.0
        else:
            value_48 = 0.0
        value_49 = _Cell(value_48)
        value_50 = 6.0 + 2.0
        value_51 = local_t2p_l117_eddef7ff3e_35
        value_52 = value_50 + value_51
        value_53 = value_52 + 5.0
        value_54 = _Cell(value_53)
        value_55 = _Cell(13.0)
        value_56 = local_t2p_l116_1b5eaeac14_14
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_37, value_39, value_40, value_42, value_44, value_46, value_49, value_54, value_55, value_57], 10)
        local_t2p_l118_0f6ac37989_58 = _Cell(value_58)
        value_60 = local_t2p_l118_0f6ac37989_58
        value_61 = value_60
        local_t2p_l119_ee62bc8e3f_61 = value_61
        value_63 = local_t2p_l119_ee62bc8e3f_61
        value_64 = local_t2p_l111_90fcc95819_2
        value_65 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_63, value_64, True)
        value_66 = local_t2p_l119_ee62bc8e3f_61
        value_67 = local_t2p_l110_ea352cdc7a_1
        value_68 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_66, value_67, True)
        value_69 = local_t2p_l119_ee62bc8e3f_61
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = value_70.capacity
        try:
            value_70.cells.append(_Cell(21.0))
            value_72 = len(value_70.cells)
            value_70.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
            if value_70.capacity != value_71:
                value_70.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_73 = local_t2p_l119_ee62bc8e3f_61
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = local_t2p_l115_7d3eede67d_9
        value_76 = value_74.capacity
        try:
            value_74.cells.append(_Cell(value_75))
            value_77 = len(value_74.cells)
            value_74.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
            if value_74.capacity != value_76:
                value_74.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_78 = local_t2p_l119_ee62bc8e3f_61
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = local_t2p_l112_d2555c70f0_3
        value_81 = value_79.capacity
        try:
            value_79.cells.append(_Cell(value_80))
            value_82 = len(value_79.cells)
            value_79.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
            if value_79.capacity != value_81:
                value_79.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_83 = local_t2p_l119_ee62bc8e3f_61
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = local_t2p_l116_1b5eaeac14_14
        value_86 = value_84.capacity
        try:
            value_84.cells.append(_Cell(value_85))
            value_87 = len(value_84.cells)
            value_84.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
            if value_84.capacity != value_86:
                value_84.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_88 = local_t2p_l119_ee62bc8e3f_61
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = 6.0 + 2.0
        value_91 = local_t2p_l117_eddef7ff3e_35
        value_92 = value_90 + value_91
        value_93 = -(value_92)
        value_94 = value_89.capacity
        try:
            value_89.cells.append(_Cell(value_93))
            value_95 = len(value_89.cells)
            value_89.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
            if value_89.capacity != value_94:
                value_89.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_96 = local_t2p_l109_9cb708f1bd_0
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l119_ee62bc8e3f_61
        value_99 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_97, value_98, True)
        return value_99
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169 = False
def fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169(state, local_t2p_l123_b768544202_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
    global _linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169 = True
    try:
        value_2 = local_t2p_l123_b768544202_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        local_t2p_l124_90f030d837_4 = value_4
        value_6 = local_t2p_l123_b768544202_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
        local_t2p_l125_dfc203f750_8 = value_8
        value_10 = local_t2p_l123_b768544202_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
        local_t2p_l126_a538c967b7_12 = value_12
        local_t2p_l127_ca7e0756c7_13 = True
        local_t2p_l128_3a025aedb1_14 = False
        local_t2p_l129_56603719a4_15 = False
        local_t2p_l130_57da4bd172_16 = False
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                value_19 = local_t2p_l127_ca7e0756c7_13
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l123_b768544202_0
                    value_22 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_21, 45.0, True)
                    value_20 = value_22
                if value_20:
                    local_t2p_l127_ca7e0756c7_13 = False
                    raise _Continue()
                else:
                    pass
                value_23 = local_t2p_l123_b768544202_0
                value_24 = fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_23, True)
                local_t2p_l131_8161343142_24 = value_24
                value_26 = local_t2p_l131_8161343142_24
                value_27 = value_26 != 105.0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l131_8161343142_24
                    value_30 = value_29 != 109.0
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l131_8161343142_24
                    value_33 = value_32 != 115.0
                    value_31 = value_33
                if value_31:
                    raise _Break()
                else:
                    pass
                value_34 = local_t2p_l131_8161343142_24
                value_35 = value_34 == 105.0
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l128_3a025aedb1_14
                    value_36 = value_37
                value_38 = value_36
                if not value_36:
                    value_39 = local_t2p_l131_8161343142_24
                    value_40 = value_39 == 109.0
                    value_41 = value_40
                    if value_40:
                        value_42 = local_t2p_l129_56603719a4_15
                        value_41 = value_42
                    value_38 = value_41
                value_43 = value_38
                if not value_38:
                    value_44 = local_t2p_l131_8161343142_24
                    value_45 = value_44 == 115.0
                    value_46 = value_45
                    if value_45:
                        value_47 = local_t2p_l130_57da4bd172_16
                        value_46 = value_47
                    value_43 = value_46
                if value_43:
                    value_48 = local_t2p_l123_b768544202_0
                    value_49 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_48, "Repeated flag in flag group", True)
                    return value_49
                else:
                    pass
                value_50 = None
                try:
                    value_52 = local_t2p_l123_b768544202_0
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_51 = value_53
                except PortableFault as value_54:
                    value_50 = value_54
                    value_51 = None
                value_55 = local_t2p_l123_b768544202_0
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                value_58 = value_57 + 1.0
                if value_50 is not None:
                    raise value_50
                value_51._cell(1).value = value_58
                value_59 = local_t2p_l131_8161343142_24
                value_60 = value_59 == 105.0
                if value_60:
                    local_t2p_l128_3a025aedb1_14 = True
                    value_61 = None
                    try:
                        value_63 = local_t2p_l123_b768544202_0
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_62 = value_64
                    except PortableFault as value_65:
                        value_61 = value_65
                        value_62 = None
                    value_66 = local_t2p_l127_ca7e0756c7_13
                    if value_61 is not None:
                        raise value_61
                    value_62._cell(4).value = value_66
                else:
                    value_67 = local_t2p_l131_8161343142_24
                    value_68 = value_67 == 109.0
                    if value_68:
                        local_t2p_l129_56603719a4_15 = True
                        value_69 = None
                        try:
                            value_71 = local_t2p_l123_b768544202_0
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71._value if not value_71._state else value_71.get()
                            value_70 = value_72
                        except PortableFault as value_73:
                            value_69 = value_73
                            value_70 = None
                        value_74 = local_t2p_l127_ca7e0756c7_13
                        if value_69 is not None:
                            raise value_69
                        value_70._cell(6).value = value_74
                    else:
                        local_t2p_l130_57da4bd172_16 = True
                        value_75 = None
                        try:
                            value_77 = local_t2p_l123_b768544202_0
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77._value if not value_77._state else value_77.get()
                            value_76 = value_78
                        except PortableFault as value_79:
                            value_75 = value_79
                            value_76 = None
                        value_80 = local_t2p_l127_ca7e0756c7_13
                        if value_75 is not None:
                            raise value_75
                        value_76._cell(5).value = value_80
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
        value_81 = local_t2p_l128_3a025aedb1_14
        value_82 = not (value_81)
        value_83 = value_82
        if value_82:
            value_84 = local_t2p_l129_56603719a4_15
            value_85 = not (value_84)
            value_83 = value_85
        value_86 = value_83
        if value_83:
            value_87 = local_t2p_l130_57da4bd172_16
            value_88 = not (value_87)
            value_86 = value_88
        if value_86:
            value_89 = local_t2p_l123_b768544202_0
            value_90 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_89, "Invalid flag group", True)
            return value_90
        else:
            pass
        value_91 = local_t2p_l123_b768544202_0
        value_92 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_91, 58.0, True)
        value_93 = not (value_92)
        if value_93:
            value_94 = local_t2p_l123_b768544202_0
            value_95 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_94, "Invalid group", True)
            return value_95
        else:
            pass
        value_96 = local_t2p_l123_b768544202_0
        value_97 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_96, True)
        local_t2p_l132_5f21fb8a24_97 = value_97
        value_99 = local_t2p_l123_b768544202_0
        value_100 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_99, 41.0, True)
        value_101 = not (value_100)
        if value_101:
            value_102 = local_t2p_l123_b768544202_0
            value_103 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_102, "Unterminated group", True)
            return value_103
        else:
            pass
        value_104 = None
        try:
            value_106 = local_t2p_l123_b768544202_0
            if value_106 is None:
                raise PortableFault(1, None)
            value_107 = value_106._value if not value_106._state else value_106.get()
            value_105 = value_107
        except PortableFault as value_108:
            value_104 = value_108
            value_105 = None
        value_109 = local_t2p_l124_90f030d837_4
        if value_104 is not None:
            raise value_104
        value_105._cell(4).value = value_109
        value_110 = None
        try:
            value_112 = local_t2p_l123_b768544202_0
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_111 = value_113
        except PortableFault as value_114:
            value_110 = value_114
            value_111 = None
        value_115 = local_t2p_l125_dfc203f750_8
        if value_110 is not None:
            raise value_110
        value_111._cell(5).value = value_115
        value_116 = None
        try:
            value_118 = local_t2p_l123_b768544202_0
            if value_118 is None:
                raise PortableFault(1, None)
            value_119 = value_118._value if not value_118._state else value_118.get()
            value_117 = value_119
        except PortableFault as value_120:
            value_116 = value_120
            value_117 = None
        value_121 = local_t2p_l126_a538c967b7_12
        if value_116 is not None:
            raise value_116
        value_117._cell(6).value = value_121
        value_122 = local_t2p_l132_5f21fb8a24_97
        return value_122
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, local_t2p_l265_b22032509d_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
    try:
        local_t2p_l266_fee92970db_1 = True
        local_t2p_l267_652bd99482_2 = 2.0
        while True:
            value_4 = local_t2p_l267_652bd99482_2
            value_5 = local_t2p_l265_b22032509d_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if value_10:
                value_12 = local_t2p_l266_fee92970db_1
                value_11 = value_12
            value_13 = value_11
            if not value_13:
                break
            try:
                value_14 = local_t2p_l265_b22032509d_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l267_652bd99482_2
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
                value_20 = local_t2p_l265_b22032509d_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l267_652bd99482_2
                value_23 = value_22 - 1.0
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_26 = value_21.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = value_26 + 1.0
                value_28 = value_19 > value_27
                local_t2p_l266_fee92970db_1 = value_28
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l267_652bd99482_2
                value_30 = value_29 + 2.0
                local_t2p_l267_652bd99482_2 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l266_fee92970db_1
        if value_31:
            value_32 = local_t2p_l265_b22032509d_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l265_b22032509d_0
        local_t2p_l268_7121389634_33 = _Cell(value_33)
        while True:
            value_35 = True
            if not value_35:
                break
            try:
                value_36 = _Cell(0.0)
                value_37 = _Vector([value_36], 1)
                local_t2p_l269_2fffba3d24_37 = _Cell(value_37)
                value_39 = local_t2p_l269_2fffba3d24_37
                value_40 = value_39
                local_t2p_l270_e75ef8568a_40 = value_40
                local_t2p_l271_bf8de92c10_41 = 2.0
                while True:
                    value_43 = local_t2p_l271_bf8de92c10_41
                    value_44 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = len(value_45.cells)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    value_48 = float(value_47)
                    value_49 = value_43 < value_48
                    value_50 = value_49
                    if not value_50:
                        break
                    try:
                        value_51 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = local_t2p_l271_bf8de92c10_41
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
                        value_57 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57._value if not value_57._state else value_57.get()
                        value_59 = local_t2p_l271_bf8de92c10_41
                        value_60 = value_59 - 2.0
                        value_61 = value_60
                        if math.isnan(value_61):
                            value_61 = 0
                        elif math.isinf(value_61):
                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                        else:
                            value_61 = int(value_61)
                        value_62 = int(value_61) & ((1 << 64) - 1)
                        if value_62 < 0 or value_62 >= len(value_58.cells):
                            raise PortableFault(1, None)
                        value_63 = value_58.cells[value_62]
                        value_63 = value_63._value if not value_63._state else value_63.get()
                        value_64 = value_56 < value_63
                        if value_64:
                            value_65 = local_t2p_l270_e75ef8568a_40
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65._value if not value_65._state else value_65.get()
                            value_67 = local_t2p_l271_bf8de92c10_41
                            value_68 = value_66.capacity
                            try:
                                value_66.cells.append(_Cell(value_67))
                                value_69 = len(value_66.cells)
                                value_66.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                if value_66.capacity != value_68:
                                    value_66.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_70 = local_t2p_l271_bf8de92c10_41
                        value_71 = value_70 + 2.0
                        local_t2p_l271_bf8de92c10_41 = value_71
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_72 = local_t2p_l270_e75ef8568a_40
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                value_77 = value_76 == 1.0
                if value_77:
                    raise _Break()
                else:
                    pass
                value_78 = local_t2p_l270_e75ef8568a_40
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = len(value_81.cells)
                value_83 = int(value_82) & ((1 << 64) - 1)
                value_84 = float(value_83)
                value_85 = value_79.capacity
                try:
                    value_79.cells.append(_Cell(value_84))
                    value_86 = len(value_79.cells)
                    value_79.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                    if value_79.capacity != value_85:
                        value_79.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_87 = _Vector([], 0)
                local_t2p_l272_de3e04135b_87 = _Cell(value_87)
                value_89 = local_t2p_l272_de3e04135b_87
                value_90 = value_89
                local_t2p_l273_599ca134c8_90 = value_90
                local_t2p_l274_814c01004e_91 = 0.0
                while True:
                    value_93 = local_t2p_l274_814c01004e_91
                    value_94 = value_93 + 1.0
                    value_95 = local_t2p_l270_e75ef8568a_40
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = len(value_96.cells)
                    value_98 = int(value_97) & ((1 << 64) - 1)
                    value_99 = float(value_98)
                    value_100 = value_94 < value_99
                    value_101 = value_100
                    if not value_101:
                        break
                    try:
                        value_102 = local_t2p_l270_e75ef8568a_40
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102._value if not value_102._state else value_102.get()
                        value_104 = local_t2p_l274_814c01004e_91
                        value_105 = value_104 + 1.0
                        value_106 = value_105
                        if math.isnan(value_106):
                            value_106 = 0
                        elif math.isinf(value_106):
                            value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                        else:
                            value_106 = int(value_106)
                        value_107 = int(value_106) & ((1 << 64) - 1)
                        if value_107 < 0 or value_107 >= len(value_103.cells):
                            raise PortableFault(1, None)
                        value_108 = value_103.cells[value_107]
                        value_108 = value_108._value if not value_108._state else value_108.get()
                        local_t2p_l275_13f950b6f8_108 = value_108
                        value_110 = local_t2p_l274_814c01004e_91
                        value_111 = value_110 + 2.0
                        value_112 = local_t2p_l270_e75ef8568a_40
                        if value_112 is None:
                            raise PortableFault(1, None)
                        value_113 = value_112._value if not value_112._state else value_112.get()
                        value_114 = len(value_113.cells)
                        value_115 = int(value_114) & ((1 << 64) - 1)
                        value_116 = float(value_115)
                        value_117 = value_111 < value_116
                        if value_117:
                            value_119 = local_t2p_l270_e75ef8568a_40
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119._value if not value_119._state else value_119.get()
                            value_121 = local_t2p_l274_814c01004e_91
                            value_122 = value_121 + 2.0
                            value_123 = value_122
                            if math.isnan(value_123):
                                value_123 = 0
                            elif math.isinf(value_123):
                                value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                            else:
                                value_123 = int(value_123)
                            value_124 = int(value_123) & ((1 << 64) - 1)
                            if value_124 < 0 or value_124 >= len(value_120.cells):
                                raise PortableFault(1, None)
                            value_125 = value_120.cells[value_124]
                            value_125 = value_125._value if not value_125._state else value_125.get()
                            value_118 = value_125
                        else:
                            value_126 = local_t2p_l275_13f950b6f8_108
                            value_118 = value_126
                        local_t2p_l276_55f02fefb6_126 = value_118
                        value_128 = local_t2p_l270_e75ef8568a_40
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_129 = value_128._value if not value_128._state else value_128.get()
                        value_130 = local_t2p_l274_814c01004e_91
                        value_131 = value_130
                        if math.isnan(value_131):
                            value_131 = 0
                        elif math.isinf(value_131):
                            value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                        else:
                            value_131 = int(value_131)
                        value_132 = int(value_131) & ((1 << 64) - 1)
                        if value_132 < 0 or value_132 >= len(value_129.cells):
                            raise PortableFault(1, None)
                        value_133 = value_129.cells[value_132]
                        value_133 = value_133._value if not value_133._state else value_133.get()
                        local_t2p_l277_0aa4415d08_133 = value_133
                        value_135 = local_t2p_l275_13f950b6f8_108
                        local_t2p_l278_ed361bf816_135 = value_135
                        while True:
                            value_137 = local_t2p_l277_0aa4415d08_133
                            value_138 = local_t2p_l275_13f950b6f8_108
                            value_139 = value_137 < value_138
                            value_140 = value_139
                            if not value_139:
                                value_141 = local_t2p_l278_ed361bf816_135
                                value_142 = local_t2p_l276_55f02fefb6_126
                                value_143 = value_141 < value_142
                                value_140 = value_143
                            value_144 = value_140
                            if not value_144:
                                break
                            try:
                                value_145 = local_t2p_l278_ed361bf816_135
                                value_146 = local_t2p_l276_55f02fefb6_126
                                value_147 = value_145 >= value_146
                                value_148 = value_147
                                if not value_147:
                                    value_149 = local_t2p_l277_0aa4415d08_133
                                    value_150 = local_t2p_l275_13f950b6f8_108
                                    value_151 = value_149 < value_150
                                    value_152 = value_151
                                    if value_151:
                                        value_153 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                                        if value_153 is None:
                                            raise PortableFault(1, None)
                                        value_154 = value_153._value if not value_153._state else value_153.get()
                                        value_155 = local_t2p_l277_0aa4415d08_133
                                        value_156 = value_155
                                        if math.isnan(value_156):
                                            value_156 = 0
                                        elif math.isinf(value_156):
                                            value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                        else:
                                            value_156 = int(value_156)
                                        value_157 = int(value_156) & ((1 << 64) - 1)
                                        if value_157 < 0 or value_157 >= len(value_154.cells):
                                            raise PortableFault(1, None)
                                        value_158 = value_154.cells[value_157]
                                        value_158 = value_158._value if not value_158._state else value_158.get()
                                        value_159 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                                        if value_159 is None:
                                            raise PortableFault(1, None)
                                        value_160 = value_159._value if not value_159._state else value_159.get()
                                        value_161 = local_t2p_l278_ed361bf816_135
                                        value_162 = value_161
                                        if math.isnan(value_162):
                                            value_162 = 0
                                        elif math.isinf(value_162):
                                            value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                        else:
                                            value_162 = int(value_162)
                                        value_163 = int(value_162) & ((1 << 64) - 1)
                                        if value_163 < 0 or value_163 >= len(value_160.cells):
                                            raise PortableFault(1, None)
                                        value_164 = value_160.cells[value_163]
                                        value_164 = value_164._value if not value_164._state else value_164.get()
                                        value_165 = value_158 <= value_164
                                        value_152 = value_165
                                    value_148 = value_152
                                local_t2p_l279_6d31a1df08_165 = value_148
                                value_167 = local_t2p_l279_6d31a1df08_165
                                if value_167:
                                    value_169 = local_t2p_l277_0aa4415d08_133
                                    value_168 = value_169
                                else:
                                    value_170 = local_t2p_l278_ed361bf816_135
                                    value_168 = value_170
                                local_t2p_l280_ccb2842d97_170 = value_168
                                value_172 = local_t2p_l273_599ca134c8_90
                                if value_172 is None:
                                    raise PortableFault(1, None)
                                value_173 = value_172._value if not value_172._state else value_172.get()
                                value_174 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                                if value_174 is None:
                                    raise PortableFault(1, None)
                                value_175 = value_174._value if not value_174._state else value_174.get()
                                value_176 = local_t2p_l280_ccb2842d97_170
                                value_177 = value_176
                                if math.isnan(value_177):
                                    value_177 = 0
                                elif math.isinf(value_177):
                                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                                else:
                                    value_177 = int(value_177)
                                value_178 = int(value_177) & ((1 << 64) - 1)
                                if value_178 < 0 or value_178 >= len(value_175.cells):
                                    raise PortableFault(1, None)
                                value_179 = value_175.cells[value_178]
                                value_179 = value_179._value if not value_179._state else value_179.get()
                                value_180 = value_173.capacity
                                try:
                                    value_173.cells.append(_Cell(value_179))
                                    value_181 = len(value_173.cells)
                                    value_173.capacity = value_180 if value_181 <= value_180 else max(value_181, max(1, value_180 * 2))
                                    if value_173.capacity != value_180:
                                        value_173.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                                value_182 = local_t2p_l273_599ca134c8_90
                                if value_182 is None:
                                    raise PortableFault(1, None)
                                value_183 = value_182._value if not value_182._state else value_182.get()
                                value_184 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184._value if not value_184._state else value_184.get()
                                value_186 = local_t2p_l280_ccb2842d97_170
                                value_187 = value_186 + 1.0
                                value_188 = value_187
                                if math.isnan(value_188):
                                    value_188 = 0
                                elif math.isinf(value_188):
                                    value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                                else:
                                    value_188 = int(value_188)
                                value_189 = int(value_188) & ((1 << 64) - 1)
                                if value_189 < 0 or value_189 >= len(value_185.cells):
                                    raise PortableFault(1, None)
                                value_190 = value_185.cells[value_189]
                                value_190 = value_190._value if not value_190._state else value_190.get()
                                value_191 = value_183.capacity
                                try:
                                    value_183.cells.append(_Cell(value_190))
                                    value_192 = len(value_183.cells)
                                    value_183.capacity = value_191 if value_192 <= value_191 else max(value_192, max(1, value_191 * 2))
                                    if value_183.capacity != value_191:
                                        value_183.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                                value_193 = local_t2p_l279_6d31a1df08_165
                                if value_193:
                                    def value_194():
                                        nonlocal local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l274_814c01004e_91, local_t2p_l275_13f950b6f8_108, local_t2p_l276_55f02fefb6_126, local_t2p_l277_0aa4415d08_133, local_t2p_l278_ed361bf816_135, local_t2p_l279_6d31a1df08_165, local_t2p_l280_ccb2842d97_170
                                        value_195 = local_t2p_l277_0aa4415d08_133
                                        value_196 = value_195 + 2.0
                                        local_t2p_l277_0aa4415d08_133 = value_196
                                    value_194()
                                else:
                                    def value_197():
                                        nonlocal local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l274_814c01004e_91, local_t2p_l275_13f950b6f8_108, local_t2p_l276_55f02fefb6_126, local_t2p_l277_0aa4415d08_133, local_t2p_l278_ed361bf816_135, local_t2p_l279_6d31a1df08_165, local_t2p_l280_ccb2842d97_170
                                        value_198 = local_t2p_l278_ed361bf816_135
                                        value_199 = value_198 + 2.0
                                        local_t2p_l278_ed361bf816_135 = value_199
                                    value_197()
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_200 = local_t2p_l274_814c01004e_91
                        value_201 = value_200 + 2.0
                        local_t2p_l274_814c01004e_91 = value_201
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_202 = local_t2p_l273_599ca134c8_90
                local_t2p_l268_7121389634_33._value = value_202
                local_t2p_l268_7121389634_33._state = 0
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
        value_203 = _Vector([], 0)
        local_t2p_l281_864fd093f5_203 = _Cell(value_203)
        value_205 = local_t2p_l281_864fd093f5_203
        value_206 = value_205
        local_t2p_l282_eccd916f33_206 = value_206
        local_t2p_l283_a60f7df81f_207 = 0.0
        while True:
            value_209 = local_t2p_l283_a60f7df81f_207
            value_210 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
            if value_210 is None:
                raise PortableFault(1, None)
            value_211 = value_210._value if not value_210._state else value_210.get()
            value_212 = len(value_211.cells)
            value_213 = int(value_212) & ((1 << 64) - 1)
            value_214 = float(value_213)
            value_215 = value_209 < value_214
            value_216 = value_215
            if not value_216:
                break
            try:
                value_217 = local_t2p_l282_eccd916f33_206
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217._value if not value_217._state else value_217.get()
                value_219 = len(value_218.cells)
                value_220 = int(value_219) & ((1 << 64) - 1)
                value_221 = float(value_220)
                value_222 = value_221 > 0.0
                value_223 = value_222
                if value_222:
                    value_224 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                    if value_224 is None:
                        raise PortableFault(1, None)
                    value_225 = value_224._value if not value_224._state else value_224.get()
                    value_226 = local_t2p_l283_a60f7df81f_207
                    value_227 = value_226
                    if math.isnan(value_227):
                        value_227 = 0
                    elif math.isinf(value_227):
                        value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                    else:
                        value_227 = int(value_227)
                    value_228 = int(value_227) & ((1 << 64) - 1)
                    if value_228 < 0 or value_228 >= len(value_225.cells):
                        raise PortableFault(1, None)
                    value_229 = value_225.cells[value_228]
                    value_229 = value_229._value if not value_229._state else value_229.get()
                    value_230 = local_t2p_l282_eccd916f33_206
                    if value_230 is None:
                        raise PortableFault(1, None)
                    value_231 = value_230._value if not value_230._state else value_230.get()
                    value_232 = local_t2p_l282_eccd916f33_206
                    if value_232 is None:
                        raise PortableFault(1, None)
                    value_233 = value_232._value if not value_232._state else value_232.get()
                    value_234 = len(value_233.cells)
                    value_235 = int(value_234) & ((1 << 64) - 1)
                    value_236 = float(value_235)
                    value_237 = value_236 - 1.0
                    value_238 = value_237
                    if math.isnan(value_238):
                        value_238 = 0
                    elif math.isinf(value_238):
                        value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                    else:
                        value_238 = int(value_238)
                    value_239 = int(value_238) & ((1 << 64) - 1)
                    if value_239 < 0 or value_239 >= len(value_231.cells):
                        raise PortableFault(1, None)
                    value_240 = value_231.cells[value_239]
                    value_240 = value_240._value if not value_240._state else value_240.get()
                    value_241 = value_240 + 1.0
                    value_242 = value_229 <= value_241
                    value_223 = value_242
                if value_223:
                    value_243 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                    if value_243 is None:
                        raise PortableFault(1, None)
                    value_244 = value_243._value if not value_243._state else value_243.get()
                    value_245 = local_t2p_l283_a60f7df81f_207
                    value_246 = value_245 + 1.0
                    value_247 = value_246
                    if math.isnan(value_247):
                        value_247 = 0
                    elif math.isinf(value_247):
                        value_247 = ((1 << 64) - 1) if value_247 > 0 else 0
                    else:
                        value_247 = int(value_247)
                    value_248 = int(value_247) & ((1 << 64) - 1)
                    if value_248 < 0 or value_248 >= len(value_244.cells):
                        raise PortableFault(1, None)
                    value_249 = value_244.cells[value_248]
                    value_249 = value_249._value if not value_249._state else value_249.get()
                    value_250 = local_t2p_l282_eccd916f33_206
                    if value_250 is None:
                        raise PortableFault(1, None)
                    value_251 = value_250._value if not value_250._state else value_250.get()
                    value_252 = local_t2p_l282_eccd916f33_206
                    if value_252 is None:
                        raise PortableFault(1, None)
                    value_253 = value_252._value if not value_252._state else value_252.get()
                    value_254 = len(value_253.cells)
                    value_255 = int(value_254) & ((1 << 64) - 1)
                    value_256 = float(value_255)
                    value_257 = value_256 - 1.0
                    value_258 = value_257
                    if math.isnan(value_258):
                        value_258 = 0
                    elif math.isinf(value_258):
                        value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                    else:
                        value_258 = int(value_258)
                    value_259 = int(value_258) & ((1 << 64) - 1)
                    if value_259 < 0 or value_259 >= len(value_251.cells):
                        raise PortableFault(1, None)
                    value_260 = value_251.cells[value_259]
                    value_260 = value_260._value if not value_260._state else value_260.get()
                    value_261 = value_249 > value_260
                    if value_261:
                        value_262 = None
                        try:
                            value_264 = local_t2p_l282_eccd916f33_206
                            if value_264 is None:
                                raise PortableFault(1, None)
                            value_265 = value_264._value if not value_264._state else value_264.get()
                            value_263 = value_265
                        except PortableFault as value_266:
                            value_262 = value_266
                            value_263 = None
                        value_267 = local_t2p_l282_eccd916f33_206
                        if value_267 is None:
                            raise PortableFault(1, None)
                        value_268 = value_267._value if not value_267._state else value_267.get()
                        value_269 = len(value_268.cells)
                        value_270 = int(value_269) & ((1 << 64) - 1)
                        value_271 = float(value_270)
                        value_272 = value_271 - 1.0
                        value_273 = value_272
                        if math.isnan(value_273):
                            value_273 = 0
                        elif math.isinf(value_273):
                            value_273 = ((1 << 64) - 1) if value_273 > 0 else 0
                        else:
                            value_273 = int(value_273)
                        value_274 = int(value_273) & ((1 << 64) - 1)
                        value_275 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                        if value_275 is None:
                            raise PortableFault(1, None)
                        value_276 = value_275._value if not value_275._state else value_275.get()
                        value_277 = local_t2p_l283_a60f7df81f_207
                        value_278 = value_277 + 1.0
                        value_279 = value_278
                        if math.isnan(value_279):
                            value_279 = 0
                        elif math.isinf(value_279):
                            value_279 = ((1 << 64) - 1) if value_279 > 0 else 0
                        else:
                            value_279 = int(value_279)
                        value_280 = int(value_279) & ((1 << 64) - 1)
                        if value_280 < 0 or value_280 >= len(value_276.cells):
                            raise PortableFault(1, None)
                        value_281 = value_276.cells[value_280]
                        value_281 = value_281._value if not value_281._state else value_281.get()
                        if value_262 is not None:
                            raise value_262
                        if value_274 < 0 or value_274 >= len(value_263.cells):
                            raise PortableFault(1, None)
                        value_263.cells[value_274].value = value_281
                    else:
                        pass
                else:
                    value_282 = local_t2p_l282_eccd916f33_206
                    if value_282 is None:
                        raise PortableFault(1, None)
                    value_283 = value_282._value if not value_282._state else value_282.get()
                    value_284 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                    if value_284 is None:
                        raise PortableFault(1, None)
                    value_285 = value_284._value if not value_284._state else value_284.get()
                    value_286 = local_t2p_l283_a60f7df81f_207
                    value_287 = value_286
                    if math.isnan(value_287):
                        value_287 = 0
                    elif math.isinf(value_287):
                        value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
                    else:
                        value_287 = int(value_287)
                    value_288 = int(value_287) & ((1 << 64) - 1)
                    if value_288 < 0 or value_288 >= len(value_285.cells):
                        raise PortableFault(1, None)
                    value_289 = value_285.cells[value_288]
                    value_289 = value_289._value if not value_289._state else value_289.get()
                    value_290 = value_283.capacity
                    try:
                        value_283.cells.append(_Cell(value_289))
                        value_291 = len(value_283.cells)
                        value_283.capacity = value_290 if value_291 <= value_290 else max(value_291, max(1, value_290 * 2))
                        if value_283.capacity != value_290:
                            value_283.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_292 = local_t2p_l282_eccd916f33_206
                    if value_292 is None:
                        raise PortableFault(1, None)
                    value_293 = value_292._value if not value_292._state else value_292.get()
                    value_294 = local_t2p_l268_7121389634_33._value if not local_t2p_l268_7121389634_33._state else local_t2p_l268_7121389634_33.get()
                    if value_294 is None:
                        raise PortableFault(1, None)
                    value_295 = value_294._value if not value_294._state else value_294.get()
                    value_296 = local_t2p_l283_a60f7df81f_207
                    value_297 = value_296 + 1.0
                    value_298 = value_297
                    if math.isnan(value_298):
                        value_298 = 0
                    elif math.isinf(value_298):
                        value_298 = ((1 << 64) - 1) if value_298 > 0 else 0
                    else:
                        value_298 = int(value_298)
                    value_299 = int(value_298) & ((1 << 64) - 1)
                    if value_299 < 0 or value_299 >= len(value_295.cells):
                        raise PortableFault(1, None)
                    value_300 = value_295.cells[value_299]
                    value_300 = value_300._value if not value_300._state else value_300.get()
                    value_301 = value_293.capacity
                    try:
                        value_293.cells.append(_Cell(value_300))
                        value_302 = len(value_293.cells)
                        value_293.capacity = value_301 if value_302 <= value_301 else max(value_302, max(1, value_301 * 2))
                        if value_293.capacity != value_301:
                            value_293.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_303 = local_t2p_l283_a60f7df81f_207
                value_304 = value_303 + 2.0
                local_t2p_l283_a60f7df81f_207 = value_304
            except _Continue:
                continue
            except _Break:
                break
        value_305 = local_t2p_l282_eccd916f33_206
        return value_305
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a = False
def fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a(state, local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a"
    if not _by_value:
        local_t2p_l286_8dc26dbca8_0 = local_t2p_l286_8dc26dbca8_0._value if not local_t2p_l286_8dc26dbca8_0._state else local_t2p_l286_8dc26dbca8_0.get()
        local_t2p_l287_01dde00aec_1 = local_t2p_l287_01dde00aec_1._value if not local_t2p_l287_01dde00aec_1._state else local_t2p_l287_01dde00aec_1.get()
    global _linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a, unit_5a6dc32cde16, unit_73e301235121, unit_8bbb157562b1, unit_9770eb13ba5c, unit_ac2a4879f67a, unit_ba81cffc06f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a = True
    try:
        local_t2p_l288_8122bdc4d3_2 = 0.0
        while True:
            value_4 = local_t2p_l288_8122bdc4d3_2
            value_5 = state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691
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
                value_12 = state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691
                value_12 = value_12._value if not value_12._state else value_12.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l288_8122bdc4d3_2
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
                value_18 = local_t2p_l286_8dc26dbca8_0
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
                value_20 = value_19
                if value_19:
                    value_21 = state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa
                    value_21 = value_21._value if not value_21._state else value_21.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = local_t2p_l288_8122bdc4d3_2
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
                    value_27 = local_t2p_l287_01dde00aec_1
                    value_28 = value_26 == value_27
                    value_20 = value_28
                if value_20:
                    value_29 = state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b
                    value_29 = value_29._value if not value_29._state else value_29.get()
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l288_8122bdc4d3_2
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
                    return value_34
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l288_8122bdc4d3_2
                value_36 = value_35 + 1.0
                local_t2p_l288_8122bdc4d3_2 = value_36
            except _Continue:
                continue
            except _Break:
                break
        value_37 = local_t2p_l287_01dde00aec_1
        value_38 = value_37.encode('utf-16-le')
        def value_39(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_40 = value_39(value_38)
        local_t2p_l289_4cb4af9464_40 = _Cell(value_40)
        value_42 = local_t2p_l289_4cb4af9464_40
        value_43 = value_42
        local_t2p_l290_3751000242_43 = value_43
        local_t2p_l291_5809a249c8_44 = False
        local_t2p_l292_88a9b18506_45 = False
        local_t2p_l293_f687b2b006_46 = False
        local_t2p_l294_45012bf809_47 = False
        local_t2p_l295_2000fa4f39_48 = False
        local_t2p_l296_e9b6d1fa5b_49 = False
        local_t2p_l297_2848b409cc_50 = False
        local_t2p_l298_485020c907_51 = False
        local_t2p_l299_75376850f1_52 = 0.0
        while True:
            value_54 = local_t2p_l299_75376850f1_52
            value_55 = local_t2p_l290_3751000242_43
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = len(value_56.cells)
            value_58 = int(value_57) & ((1 << 64) - 1)
            value_59 = float(value_58)
            value_60 = value_54 < value_59
            value_61 = value_60
            if not value_61:
                break
            try:
                value_62 = local_t2p_l290_3751000242_43
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l299_75376850f1_52
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                if value_66 < 0 or value_66 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_67 = value_63.cells[value_66]
                value_67 = value_67._value if not value_67._state else value_67.get()
                local_t2p_l300_5837fcac6d_67 = value_67
                local_t2p_l301_ffbfeb1fe0_68 = False
                value_70 = local_t2p_l300_5837fcac6d_67
                value_71 = value_70 == 103.0
                if value_71:
                    value_72 = local_t2p_l292_88a9b18506_45
                    local_t2p_l301_ffbfeb1fe0_68 = value_72
                    local_t2p_l292_88a9b18506_45 = True
                else:
                    value_73 = local_t2p_l300_5837fcac6d_67
                    value_74 = value_73 == 105.0
                    if value_74:
                        value_75 = local_t2p_l293_f687b2b006_46
                        local_t2p_l301_ffbfeb1fe0_68 = value_75
                        local_t2p_l293_f687b2b006_46 = True
                    else:
                        value_76 = local_t2p_l300_5837fcac6d_67
                        value_77 = value_76 == 109.0
                        if value_77:
                            value_78 = local_t2p_l294_45012bf809_47
                            local_t2p_l301_ffbfeb1fe0_68 = value_78
                            local_t2p_l294_45012bf809_47 = True
                        else:
                            value_79 = local_t2p_l300_5837fcac6d_67
                            value_80 = value_79 == 115.0
                            if value_80:
                                value_81 = local_t2p_l295_2000fa4f39_48
                                local_t2p_l301_ffbfeb1fe0_68 = value_81
                                local_t2p_l295_2000fa4f39_48 = True
                            else:
                                value_82 = local_t2p_l300_5837fcac6d_67
                                value_83 = value_82 == 117.0
                                if value_83:
                                    def value_84():
                                        nonlocal local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, local_t2p_l291_5809a249c8_44, local_t2p_l292_88a9b18506_45, local_t2p_l293_f687b2b006_46, local_t2p_l294_45012bf809_47, local_t2p_l295_2000fa4f39_48, local_t2p_l296_e9b6d1fa5b_49, local_t2p_l297_2848b409cc_50, local_t2p_l298_485020c907_51, local_t2p_l299_75376850f1_52, local_t2p_l300_5837fcac6d_67, local_t2p_l301_ffbfeb1fe0_68
                                        value_85 = local_t2p_l296_e9b6d1fa5b_49
                                        value_86 = value_85
                                        if not value_85:
                                            value_87 = local_t2p_l297_2848b409cc_50
                                            value_86 = value_87
                                        local_t2p_l301_ffbfeb1fe0_68 = value_86
                                        local_t2p_l296_e9b6d1fa5b_49 = True
                                    value_84()
                                else:
                                    def value_88():
                                        nonlocal local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, local_t2p_l291_5809a249c8_44, local_t2p_l292_88a9b18506_45, local_t2p_l293_f687b2b006_46, local_t2p_l294_45012bf809_47, local_t2p_l295_2000fa4f39_48, local_t2p_l296_e9b6d1fa5b_49, local_t2p_l297_2848b409cc_50, local_t2p_l298_485020c907_51, local_t2p_l299_75376850f1_52, local_t2p_l300_5837fcac6d_67, local_t2p_l301_ffbfeb1fe0_68
                                        value_89 = local_t2p_l300_5837fcac6d_67
                                        value_90 = value_89 == 118.0
                                        if value_90:
                                            value_91 = local_t2p_l297_2848b409cc_50
                                            value_92 = value_91
                                            if not value_91:
                                                value_93 = local_t2p_l296_e9b6d1fa5b_49
                                                value_92 = value_93
                                            local_t2p_l301_ffbfeb1fe0_68 = value_92
                                            local_t2p_l297_2848b409cc_50 = True
                                        else:
                                            value_94 = local_t2p_l300_5837fcac6d_67
                                            value_95 = value_94 == 121.0
                                            if value_95:
                                                value_96 = local_t2p_l298_485020c907_51
                                                local_t2p_l301_ffbfeb1fe0_68 = value_96
                                                local_t2p_l298_485020c907_51 = True
                                            else:
                                                value_97 = local_t2p_l300_5837fcac6d_67
                                                value_98 = value_97 == 100.0
                                                if value_98:
                                                    value_99 = local_t2p_l291_5809a249c8_44
                                                    local_t2p_l301_ffbfeb1fe0_68 = value_99
                                                    local_t2p_l291_5809a249c8_44 = True
                                                else:
                                                    local_t2p_l301_ffbfeb1fe0_68 = True
                                    value_88()
                value_100 = local_t2p_l301_ffbfeb1fe0_68
                if value_100:
                    value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                    value_102 = local_t2p_l287_01dde00aec_1
                    value_103 = value_102 + "'"
                    value_104 = "Invalid flags supplied to RegExp constructor '" + value_103
                    value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_101, value_104, True)
                    value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_105, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_107 = local_t2p_l299_75376850f1_52
                value_108 = value_107 + 1.0
                local_t2p_l299_75376850f1_52 = value_108
            except _Continue:
                continue
            except _Break:
                break
        value_109 = local_t2p_l286_8dc26dbca8_0
        value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_109, True)
        local_t2p_l302_10e8864d93_110 = value_110
        value_112 = local_t2p_l302_10e8864d93_110
        value_113 = local_t2p_l296_e9b6d1fa5b_49
        value_114 = value_113
        if not value_113:
            value_115 = local_t2p_l297_2848b409cc_50
            value_114 = value_115
        value_116 = local_t2p_l297_2848b409cc_50
        value_117 = local_t2p_l293_f687b2b006_46
        value_118 = local_t2p_l295_2000fa4f39_48
        value_119 = local_t2p_l294_45012bf809_47
        value_120 = _Vector([], 0)
        local_t2p_l303_3e82642130_120 = _Cell(value_120)
        value_122 = local_t2p_l303_3e82642130_120
        value_123 = value_122
        value_124 = local_t2p_l286_8dc26dbca8_0
        value_125 = local_t2p_l287_01dde00aec_1
        value_126 = unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_RxParser_2783____7b5d6803a0(value_112, 0.0, value_114, value_116, value_117, value_118, value_119, 0.0, value_123, 0.0, value_124, value_125, 0.0, 0.0, False)
        local_t2p_l304_f7bf752b09_126 = _Cell(value_126)
        value_128 = local_t2p_l304_f7bf752b09_126
        value_129 = value_128
        local_t2p_l305_b60955803d_129 = value_129
        value_131 = None
        try:
            value_133 = local_t2p_l305_b60955803d_129
            if value_133 is None:
                raise PortableFault(1, None)
            value_134 = value_133._value if not value_133._state else value_133.get()
            value_132 = value_134
        except PortableFault as value_135:
            value_131 = value_135
            value_132 = None
        value_136 = local_t2p_l305_b60955803d_129
        value_137 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df(state, value_136, True)
        if value_131 is not None:
            raise value_131
        value_132._cell(8).value = value_137
        local_t2p_l306_e215249c92_137 = 1.0
        while True:
            value_139 = local_t2p_l306_e215249c92_137
            value_140 = local_t2p_l305_b60955803d_129
            if value_140 is None:
                raise PortableFault(1, None)
            value_141 = value_140._value if not value_140._state else value_140.get()
            value_142 = (value_141._fields[8].get() if value_141._addressed & (1 << 8) else value_141._fields[8])
            if value_142 is None:
                raise PortableFault(1, None)
            value_143 = value_142._value if not value_142._state else value_142.get()
            value_144 = len(value_143.cells)
            value_145 = int(value_144) & ((1 << 64) - 1)
            value_146 = float(value_145)
            value_147 = value_139 < value_146
            value_148 = value_147
            if not value_148:
                break
            try:
                local_t2p_l307_165bfd6498_148 = 1.0
                while True:
                    value_150 = local_t2p_l307_165bfd6498_148
                    value_151 = local_t2p_l306_e215249c92_137
                    value_152 = value_150 < value_151
                    value_153 = value_152
                    if not value_153:
                        break
                    try:
                        value_154 = local_t2p_l305_b60955803d_129
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154._value if not value_154._state else value_154.get()
                        value_156 = (value_155._fields[8].get() if value_155._addressed & (1 << 8) else value_155._fields[8])
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156._value if not value_156._state else value_156.get()
                        value_158 = local_t2p_l306_e215249c92_137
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
                        value_162 = value_161 != ""
                        value_163 = value_162
                        if value_162:
                            value_164 = local_t2p_l305_b60955803d_129
                            if value_164 is None:
                                raise PortableFault(1, None)
                            value_165 = value_164._value if not value_164._state else value_164.get()
                            value_166 = (value_165._fields[8].get() if value_165._addressed & (1 << 8) else value_165._fields[8])
                            if value_166 is None:
                                raise PortableFault(1, None)
                            value_167 = value_166._value if not value_166._state else value_166.get()
                            value_168 = local_t2p_l306_e215249c92_137
                            value_169 = value_168
                            if math.isnan(value_169):
                                value_169 = 0
                            elif math.isinf(value_169):
                                value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                            else:
                                value_169 = int(value_169)
                            value_170 = int(value_169) & ((1 << 64) - 1)
                            if value_170 < 0 or value_170 >= len(value_167.cells):
                                raise PortableFault(1, None)
                            value_171 = value_167.cells[value_170]
                            value_171 = value_171._value if not value_171._state else value_171.get()
                            value_172 = local_t2p_l305_b60955803d_129
                            if value_172 is None:
                                raise PortableFault(1, None)
                            value_173 = value_172._value if not value_172._state else value_172.get()
                            value_174 = (value_173._fields[8].get() if value_173._addressed & (1 << 8) else value_173._fields[8])
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174._value if not value_174._state else value_174.get()
                            value_176 = local_t2p_l307_165bfd6498_148
                            value_177 = value_176
                            if math.isnan(value_177):
                                value_177 = 0
                            elif math.isinf(value_177):
                                value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                            else:
                                value_177 = int(value_177)
                            value_178 = int(value_177) & ((1 << 64) - 1)
                            if value_178 < 0 or value_178 >= len(value_175.cells):
                                raise PortableFault(1, None)
                            value_179 = value_175.cells[value_178]
                            value_179 = value_179._value if not value_179._state else value_179.get()
                            value_180 = value_171 == value_179
                            value_163 = value_180
                        if value_163:
                            value_181 = local_t2p_l305_b60955803d_129
                            value_182 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_181, "Duplicate capture group name", True)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_183 = local_t2p_l307_165bfd6498_148
                        value_184 = value_183 + 1.0
                        local_t2p_l307_165bfd6498_148 = value_184
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_185 = local_t2p_l306_e215249c92_137
                value_186 = value_185 + 1.0
                local_t2p_l306_e215249c92_137 = value_186
            except _Continue:
                continue
            except _Break:
                break
        value_187 = local_t2p_l305_b60955803d_129
        value_188 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_187, True)
        local_t2p_l308_3e54626ab3_188 = value_188
        value_190 = local_t2p_l305_b60955803d_129
        if value_190 is None:
            raise PortableFault(1, None)
        value_191 = value_190._value if not value_190._state else value_190.get()
        value_192 = (value_191._fields[1].get() if value_191._addressed & (1 << 1) else value_191._fields[1])
        value_193 = local_t2p_l302_10e8864d93_110
        if value_193 is None:
            raise PortableFault(1, None)
        value_194 = value_193._value if not value_193._state else value_193.get()
        value_195 = len(value_194.cells)
        value_196 = int(value_195) & ((1 << 64) - 1)
        value_197 = float(value_196)
        value_198 = value_192 < value_197
        if value_198:
            value_199 = local_t2p_l305_b60955803d_129
            value_200 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_199, "Unmatched ')'", True)
        else:
            pass
        value_201 = _Cell(6.0)
        value_202 = _Cell(0.0)
        value_203 = _Vector([value_201, value_202], 2)
        local_t2p_l309_1a90556cb8_203 = _Cell(value_203)
        value_205 = local_t2p_l309_1a90556cb8_203
        value_206 = value_205
        local_t2p_l310_3975a271aa_206 = value_206
        value_208 = local_t2p_l310_3975a271aa_206
        value_209 = local_t2p_l308_3e54626ab3_188
        value_210 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_208, value_209, True)
        value_211 = local_t2p_l310_3975a271aa_206
        if value_211 is None:
            raise PortableFault(1, None)
        value_212 = value_211._value if not value_211._state else value_211.get()
        value_213 = value_212.capacity
        try:
            value_212.cells.append(_Cell(6.0))
            value_214 = len(value_212.cells)
            value_212.capacity = value_213 if value_214 <= value_213 else max(value_214, max(1, value_213 * 2))
            if value_212.capacity != value_213:
                value_212.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_215 = local_t2p_l310_3975a271aa_206
        if value_215 is None:
            raise PortableFault(1, None)
        value_216 = value_215._value if not value_215._state else value_215.get()
        value_217 = value_216.capacity
        try:
            value_216.cells.append(_Cell(1.0))
            value_218 = len(value_216.cells)
            value_216.capacity = value_217 if value_218 <= value_217 else max(value_218, max(1, value_217 * 2))
            if value_216.capacity != value_217:
                value_216.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_219 = local_t2p_l310_3975a271aa_206
        if value_219 is None:
            raise PortableFault(1, None)
        value_220 = value_219._value if not value_219._state else value_219.get()
        value_221 = value_220.capacity
        try:
            value_220.cells.append(_Cell(0.0))
            value_222 = len(value_220.cells)
            value_220.capacity = value_221 if value_222 <= value_221 else max(value_222, max(1, value_221 * 2))
            if value_220.capacity != value_221:
                value_220.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_223 = local_t2p_l310_3975a271aa_206
        value_224 = local_t2p_l291_5809a249c8_44
        value_225 = local_t2p_l305_b60955803d_129
        if value_225 is None:
            raise PortableFault(1, None)
        value_226 = value_225._value if not value_225._state else value_225.get()
        value_227 = (value_226._fields[7].get() if value_226._addressed & (1 << 7) else value_226._fields[7])
        value_228 = value_227 + 1.0
        value_229 = value_228 * 2.0
        value_230 = local_t2p_l305_b60955803d_129
        if value_230 is None:
            raise PortableFault(1, None)
        value_231 = value_230._value if not value_230._state else value_230.get()
        value_232 = (value_231._fields[9].get() if value_231._addressed & (1 << 9) else value_231._fields[9])
        value_233 = local_t2p_l296_e9b6d1fa5b_49
        value_234 = value_233
        if not value_233:
            value_235 = local_t2p_l297_2848b409cc_50
            value_234 = value_235
        value_236 = local_t2p_l293_f687b2b006_46
        value_237 = local_t2p_l305_b60955803d_129
        if value_237 is None:
            raise PortableFault(1, None)
        value_238 = value_237._value if not value_237._state else value_237.get()
        value_239 = (value_238._fields[8].get() if value_238._addressed & (1 << 8) else value_238._fields[8])
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpProgram_13728____05efd84862(value_223, value_224, value_229, value_232, value_234, value_236, value_239)
        local_t2p_l311_53ad2dc0e0_240 = _Cell(value_240)
        value_242 = local_t2p_l311_53ad2dc0e0_240
        value_243 = value_242
        local_t2p_l312_ab6f8b126c_243 = value_243
        value_245 = state.global_t2p_rt_regexp_ts_compiledSources_2105____164e9ca691
        value_245 = value_245._value if not value_245._state else value_245.get()
        if value_245 is None:
            raise PortableFault(1, None)
        value_246 = value_245._value if not value_245._state else value_245.get()
        value_247 = local_t2p_l286_8dc26dbca8_0
        value_248 = value_246.capacity
        try:
            value_246.cells.append(_Cell(value_247))
            value_249 = len(value_246.cells)
            value_246.capacity = value_248 if value_249 <= value_248 else max(value_249, max(1, value_248 * 2))
            if value_246.capacity != value_248:
                value_246.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_250 = state.global_t2p_rt_regexp_ts_compiledFlags_2188____5508a645fa
        value_250 = value_250._value if not value_250._state else value_250.get()
        if value_250 is None:
            raise PortableFault(1, None)
        value_251 = value_250._value if not value_250._state else value_250.get()
        value_252 = local_t2p_l287_01dde00aec_1
        value_253 = value_251.capacity
        try:
            value_251.cells.append(_Cell(value_252))
            value_254 = len(value_251.cells)
            value_251.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
            if value_251.capacity != value_253:
                value_251.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_255 = state.global_t2p_rt_regexp_ts_compiledPrograms_2143___ac8a41d80b
        value_255 = value_255._value if not value_255._state else value_255.get()
        if value_255 is None:
            raise PortableFault(1, None)
        value_256 = value_255._value if not value_255._state else value_255.get()
        value_257 = local_t2p_l312_ab6f8b126c_243
        value_258 = value_256.capacity
        try:
            value_256.cells.append(_Cell(value_257))
            value_259 = len(value_256.cells)
            value_256.capacity = value_258 if value_259 <= value_258 else max(value_259, max(1, value_258 * 2))
            if value_256.capacity != value_258:
                value_256.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_260 = local_t2p_l312_ab6f8b126c_243
        return value_260
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681 = False
def fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681(state, local_t2p_l428_bb839307d8_0, local_t2p_l429_566fb868c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681"
    if not _by_value:
        local_t2p_l428_bb839307d8_0 = local_t2p_l428_bb839307d8_0._value if not local_t2p_l428_bb839307d8_0._state else local_t2p_l428_bb839307d8_0.get()
        local_t2p_l429_566fb868c4_1 = local_t2p_l429_566fb868c4_1._value if not local_t2p_l429_566fb868c4_1._state else local_t2p_l429_566fb868c4_1.get()
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681, unit_74a9ef478e7d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681 = True
    try:
        value_3 = local_t2p_l428_bb839307d8_0
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = local_t2p_l429_566fb868c4_1
        value_7 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_5, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d = False
def fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d(state, local_t2p_l626_61cc1c48af_0, local_t2p_l627_ec02110cf1_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d"
    if not _by_value:
        local_t2p_l626_61cc1c48af_0 = local_t2p_l626_61cc1c48af_0._value if not local_t2p_l626_61cc1c48af_0._state else local_t2p_l626_61cc1c48af_0.get()
    global _linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d, unit_5229676a188f, unit_5a6dc32cde16, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_getSource_64363____d929a9567d = True
    try:
        value_3 = local_t2p_l626_61cc1c48af_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l626_61cc1c48af_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            value_9 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
            value_9 = value_9._value if not value_9._state else value_9.get()
            value_10 = _reference_identity(value_8) == _reference_identity(value_9)
            value_6 = value_10
        if value_6:
            value_11 = "(?:)"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            return value_12
        else:
            pass
        value_13 = local_t2p_l626_61cc1c48af_0
        value_14 = unit_5229676a188f.fn_t2p_rt_regexp_ts_sourceOf_46049____b2c8aff83f(state, value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493 = False
def fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493, unit_5a6dc32cde16, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "exec", value_2, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd = False
def fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd"
    global _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1813____6b073360bd = True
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b = False
def fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68750_done___in_9f81eb3e8b = True
    try:
        value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
