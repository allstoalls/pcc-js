# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
    try:
        value_3 = local_t2p_l16_0ee134e0ea_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = local_t2p_l17_abcbcd630c_1
        value_7 = value_5 + value_6
        value_8 = local_t2p_l16_0ee134e0ea_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_7 < value_14
        if value_15:
            value_17 = local_t2p_l16_0ee134e0ea_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = local_t2p_l16_0ee134e0ea_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = local_t2p_l17_abcbcd630c_1
            value_25 = value_23 + value_24
            value_26 = value_25
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_20.cells):
                raise PortableFault(1, None)
            value_28 = value_20.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_16 = value_28
        else:
            value_29 = -(1.0)
            value_16 = value_29
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885 = False
def fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885(state, local_t2p_l52_4223434bf1_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
    global _linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885, unit_e9a86ac3d944, unit_efc399a19347, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_alternative_7603____129f2cb885 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l53_5fc9cb59f5_2 = _Cell(value_2)
        value_4 = local_t2p_l53_5fc9cb59f5_2
        value_5 = value_4
        local_t2p_l54_0591951947_5 = _Cell(value_5)
        while True:
            value_7 = True
            if not value_7:
                break
            try:
                value_8 = local_t2p_l52_4223434bf1_0
                value_9 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_8, True)
                local_t2p_l55_88de113ff7_9 = value_9
                value_11 = local_t2p_l55_88de113ff7_9
                value_12 = value_11 < 0.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l55_88de113ff7_9
                    value_15 = value_14 == 124.0
                    value_13 = value_15
                value_16 = value_13
                if not value_13:
                    value_17 = local_t2p_l55_88de113ff7_9
                    value_18 = value_17 == 41.0
                    value_16 = value_18
                if value_16:
                    value_19 = local_t2p_l54_0591951947_5._value if not local_t2p_l54_0591951947_5._state else local_t2p_l54_0591951947_5.get()
                    return value_19
                else:
                    pass
                value_20 = local_t2p_l52_4223434bf1_0
                value_21 = unit_efc399a19347.fn_t2p_rt_regexp_ts_term_8510____769516074d(state, value_20, True)
                local_t2p_l56_3eec12e389_21 = value_21
                value_23 = local_t2p_l54_0591951947_5._value if not local_t2p_l54_0591951947_5._state else local_t2p_l54_0591951947_5.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_27 == 0.0
                if value_28:
                    value_29 = local_t2p_l56_3eec12e389_21
                    local_t2p_l54_0591951947_5._value = value_29
                    local_t2p_l54_0591951947_5._state = 0
                else:
                    value_30 = local_t2p_l52_4223434bf1_0
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[14].get() if value_31._addressed & (1 << 14) else value_31._fields[14])
                    if value_32:
                        value_33 = local_t2p_l56_3eec12e389_21
                        value_34 = local_t2p_l54_0591951947_5._value if not local_t2p_l54_0591951947_5._state else local_t2p_l54_0591951947_5.get()
                        value_35 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_33, value_34, True)
                        value_36 = local_t2p_l56_3eec12e389_21
                        local_t2p_l54_0591951947_5._value = value_36
                        local_t2p_l54_0591951947_5._state = 0
                    else:
                        value_37 = local_t2p_l54_0591951947_5._value if not local_t2p_l54_0591951947_5._state else local_t2p_l54_0591951947_5.get()
                        value_38 = local_t2p_l56_3eec12e389_21
                        value_39 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_37, value_38, True)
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

_linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90 = False
def fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, local_t2p_l60_9f8a8b22eb_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_number_8363____fc0204bc90"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
    global _linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90, unit_4fb770ef35bb, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_number_8363____fc0204bc90 = True
    try:
        local_t2p_l61_2f58a2b6a6_1 = 0.0
        while True:
            value_3 = local_t2p_l60_9f8a8b22eb_0
            value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3, True)
            value_5 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_4, True)
            value_6 = value_5
            if not value_6:
                break
            try:
                value_7 = local_t2p_l61_2f58a2b6a6_1
                value_8 = value_7 * 10.0
                value_9 = local_t2p_l60_9f8a8b22eb_0
                value_10 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_9, True)
                value_11 = value_10 - 48.0
                value_12 = value_8 + value_11
                local_t2p_l61_2f58a2b6a6_1 = value_12
                value_13 = None
                try:
                    value_15 = local_t2p_l60_9f8a8b22eb_0
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15._value if not value_15._state else value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l60_9f8a8b22eb_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = value_20 + 1.0
                if value_13 is not None:
                    raise value_13
                value_14._cell(1).value = value_21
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
        value_22 = local_t2p_l61_2f58a2b6a6_1
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a(state, local_t2p_l224_cf6aece5de_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
    _leaf_result = None
    value_2 = local_t2p_l224_cf6aece5de_0
    value_3 = value_2 == 33.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l224_cf6aece5de_0
        value_6 = value_5 == 35.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l224_cf6aece5de_0
        value_9 = value_8 == 37.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l224_cf6aece5de_0
        value_12 = value_11 == 38.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l224_cf6aece5de_0
        value_15 = value_14 == 44.0
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l224_cf6aece5de_0
        value_18 = value_17 == 45.0
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l224_cf6aece5de_0
        value_21 = value_20 == 58.0
        value_19 = value_21
    value_22 = value_19
    if not value_19:
        value_23 = local_t2p_l224_cf6aece5de_0
        value_24 = value_23 == 59.0
        value_22 = value_24
    value_25 = value_22
    if not value_22:
        value_26 = local_t2p_l224_cf6aece5de_0
        value_27 = value_26 == 60.0
        value_25 = value_27
    value_28 = value_25
    if not value_25:
        value_29 = local_t2p_l224_cf6aece5de_0
        value_30 = value_29 == 61.0
        value_28 = value_30
    value_31 = value_28
    if not value_28:
        value_32 = local_t2p_l224_cf6aece5de_0
        value_33 = value_32 == 62.0
        value_31 = value_33
    value_34 = value_31
    if not value_31:
        value_35 = local_t2p_l224_cf6aece5de_0
        value_36 = value_35 == 64.0
        value_34 = value_36
    value_37 = value_34
    if not value_34:
        value_38 = local_t2p_l224_cf6aece5de_0
        value_39 = value_38 == 96.0
        value_37 = value_39
    value_40 = value_37
    if not value_37:
        value_41 = local_t2p_l224_cf6aece5de_0
        value_42 = value_41 == 126.0
        value_40 = value_42
    _leaf_result = value_40
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487 = False
def fn_t2p_rt_regexp_ts_setTest_27846____3be3612487(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1, local_t2p_l230_8e22a7c75d_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_setTest_27846____3be3612487"
    if not _by_value:
        local_t2p_l228_6a7fb1bc94_0 = local_t2p_l228_6a7fb1bc94_0._value if not local_t2p_l228_6a7fb1bc94_0._state else local_t2p_l228_6a7fb1bc94_0.get()
        local_t2p_l229_5aaa784563_1 = local_t2p_l229_5aaa784563_1._value if not local_t2p_l229_5aaa784563_1._state else local_t2p_l229_5aaa784563_1.get()
        local_t2p_l230_8e22a7c75d_2 = local_t2p_l230_8e22a7c75d_2._value if not local_t2p_l230_8e22a7c75d_2._state else local_t2p_l230_8e22a7c75d_2.get()
    global _linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_setTest_27846____3be3612487 = True
    try:
        value_4 = local_t2p_l228_6a7fb1bc94_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
        if value_6:
            value_7 = 15.0
        else:
            value_7 = 11.0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l230_8e22a7c75d_2
        if value_9:
            value_10 = 1.0
        else:
            value_10 = 0.0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l229_5aaa784563_1
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = value_16 + 1.0
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_8, value_11, value_18], 3)
        local_t2p_l231_a364d5672e_19 = _Cell(value_19)
        value_21 = local_t2p_l231_a364d5672e_19
        value_22 = value_21
        local_t2p_l232_30d45adcf1_22 = value_22
        value_24 = local_t2p_l232_30d45adcf1_22
        value_25 = local_t2p_l229_5aaa784563_1
        value_26 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_24, value_25, True)
        value_27 = local_t2p_l232_30d45adcf1_22
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = value_28.capacity
        try:
            value_28.cells.append(_Cell(0.0))
            value_30 = len(value_28.cells)
            value_28.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
            if value_28.capacity != value_29:
                value_28.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_31 = local_t2p_l232_30d45adcf1_22
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5 = False
def fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5(state, local_t2p_l233_e0ea624ee3_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_0 = local_t2p_l233_e0ea624ee3_0._value if not local_t2p_l233_e0ea624ee3_0._state else local_t2p_l233_e0ea624ee3_0.get()
    global _linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5, unit_74a9ef478e7d, unit_8464c6923070, unit_881de94e997a, unit_9770eb13ba5c, unit_e9a86ac3d944, unit_efc399a19347, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l233_e0ea624ee3_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l233_e0ea624ee3_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = local_t2p_l233_e0ea624ee3_0
        value_12 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_11, 94.0, True)
        local_t2p_l234_99f8724dff_12 = value_12
        value_14 = _Vector([], 0)
        local_t2p_l235_26c22d455c_14 = _Cell(value_14)
        value_16 = local_t2p_l235_26c22d455c_14
        value_17 = value_16
        local_t2p_l236_fe30b3e5b5_17 = value_17
        value_19 = _Vector([], 0)
        local_t2p_l237_c486ecb3d7_19 = _Cell(value_19)
        value_21 = local_t2p_l237_c486ecb3d7_19
        value_22 = value_21
        local_t2p_l238_82cc8a8f4f_22 = value_22
        value_24 = _Vector([], 0)
        local_t2p_l239_4a1fc9c484_24 = _Cell(value_24)
        value_26 = local_t2p_l239_4a1fc9c484_24
        value_27 = value_26
        local_t2p_l240_b2de68daa3_27 = value_27
        local_t2p_l241_ea025e53d8_28 = 0.0
        local_t2p_l242_b6edf2537f_29 = 0.0
        while True:
            value_31 = local_t2p_l233_e0ea624ee3_0
            value_32 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_31, True)
            value_33 = value_32 != 93.0
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l233_e0ea624ee3_0
                value_36 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_35, True)
                value_37 = value_36 < 0.0
                if value_37:
                    value_38 = local_t2p_l233_e0ea624ee3_0
                    value_39 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_38, "Unterminated character class", True)
                    return value_39
                else:
                    pass
                value_40 = _Vector([], 0)
                local_t2p_l243_ca8ea9adc4_40 = _Cell(value_40)
                value_42 = local_t2p_l243_ca8ea9adc4_40
                value_43 = value_42
                local_t2p_l244_a1c0e986e2_43 = _Cell(value_43)
                value_45 = _Vector([], 0)
                local_t2p_l245_2dbae27358_45 = _Cell(value_45)
                value_47 = local_t2p_l245_2dbae27358_45
                value_48 = value_47
                local_t2p_l246_0cb76d6b74_48 = value_48
                local_t2p_l247_8ba40fafca_49 = False
                value_51 = local_t2p_l233_e0ea624ee3_0
                value_52 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_51, True)
                value_53 = value_52 == 91.0
                if value_53:
                    value_54 = local_t2p_l233_e0ea624ee3_0
                    value_55 = fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5(state, value_54, True)
                    local_t2p_l244_a1c0e986e2_43._value = value_55
                    local_t2p_l244_a1c0e986e2_43._state = 0
                else:
                    value_56 = local_t2p_l233_e0ea624ee3_0
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = (value_57._fields[4].get() if value_57._addressed & (1 << 4) else value_57._fields[4])
                    value_59 = value_58
                    if value_58:
                        value_60 = local_t2p_l233_e0ea624ee3_0
                        value_61 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_60, True)
                        value_62 = value_61 == 92.0
                        value_59 = value_62
                    value_63 = value_59
                    if value_59:
                        value_64 = local_t2p_l233_e0ea624ee3_0
                        value_65 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_64, 1.0, True)
                        value_66 = value_65 == 80.0
                        value_67 = value_66
                        if not value_66:
                            value_68 = local_t2p_l233_e0ea624ee3_0
                            value_69 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_68, 1.0, True)
                            value_70 = value_69 == 112.0
                            value_67 = value_70
                        value_63 = value_67
                    if value_63:
                        value_71 = None
                        try:
                            value_73 = local_t2p_l233_e0ea624ee3_0
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73._value if not value_73._state else value_73.get()
                            value_72 = value_74
                        except PortableFault as value_75:
                            value_71 = value_75
                            value_72 = None
                        value_76 = local_t2p_l233_e0ea624ee3_0
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                        value_79 = value_78 + 1.0
                        if value_71 is not None:
                            raise value_71
                        value_72._cell(1).value = value_79
                        value_80 = local_t2p_l233_e0ea624ee3_0
                        value_81 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c(state, value_80, True, True)
                        local_t2p_l244_a1c0e986e2_43._value = value_81
                        local_t2p_l244_a1c0e986e2_43._state = 0
                    else:
                        value_82 = local_t2p_l233_e0ea624ee3_0
                        value_83 = local_t2p_l246_0cb76d6b74_48
                        value_84 = unit_881de94e997a.fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc(state, value_82, value_83, True)
                        local_t2p_l248_babe08786a_84 = value_84
                        value_86 = local_t2p_l233_e0ea624ee3_0
                        value_87 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_86, True)
                        value_88 = value_87 == 45.0
                        value_89 = value_88
                        if value_88:
                            value_90 = local_t2p_l233_e0ea624ee3_0
                            value_91 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_90, 1.0, True)
                            value_92 = value_91 != 45.0
                            value_89 = value_92
                        if value_89:
                            value_93 = None
                            try:
                                value_95 = local_t2p_l233_e0ea624ee3_0
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95._value if not value_95._state else value_95.get()
                                value_94 = value_96
                            except PortableFault as value_97:
                                value_93 = value_97
                                value_94 = None
                            value_98 = local_t2p_l233_e0ea624ee3_0
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                            value_101 = value_100 + 1.0
                            if value_93 is not None:
                                raise value_93
                            value_94._cell(1).value = value_101
                            value_102 = _Vector([], 0)
                            local_t2p_l249_fdaedc4341_102 = _Cell(value_102)
                            value_104 = local_t2p_l249_fdaedc4341_102
                            value_105 = value_104
                            local_t2p_l250_56655f14ae_105 = value_105
                            value_107 = local_t2p_l248_babe08786a_84
                            value_108 = not (value_107)
                            value_109 = value_108
                            if not value_108:
                                value_110 = local_t2p_l233_e0ea624ee3_0
                                value_111 = local_t2p_l250_56655f14ae_105
                                value_112 = unit_881de94e997a.fn_t2p_rt_regexp_ts_setAtom_26888____2ac5cb03bc(state, value_110, value_111, True)
                                value_113 = not (value_112)
                                value_109 = value_113
                            if value_109:
                                def value_114():
                                    nonlocal local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_12, local_t2p_l241_ea025e53d8_28, local_t2p_l242_b6edf2537f_29, local_t2p_l247_8ba40fafca_49, local_t2p_l248_babe08786a_84
                                    value_115 = local_t2p_l233_e0ea624ee3_0
                                    value_116 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_115, "Invalid character class", True)
                                    return (value_116,)
                                _forwarded = value_114()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_117 = local_t2p_l246_0cb76d6b74_48
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_119 = 0.0
                            if math.isnan(value_119):
                                value_119 = 0
                            elif math.isinf(value_119):
                                value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                            else:
                                value_119 = int(value_119)
                            value_120 = int(value_119) & ((1 << 64) - 1)
                            if value_120 < 0 or value_120 >= len(value_118.cells):
                                raise PortableFault(1, None)
                            value_121 = value_118.cells[value_120]
                            value_121 = value_121._value if not value_121._state else value_121.get()
                            value_122 = local_t2p_l250_56655f14ae_105
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122._value if not value_122._state else value_122.get()
                            value_124 = 0.0
                            if math.isnan(value_124):
                                value_124 = 0
                            elif math.isinf(value_124):
                                value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                            else:
                                value_124 = int(value_124)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            if value_125 < 0 or value_125 >= len(value_123.cells):
                                raise PortableFault(1, None)
                            value_126 = value_123.cells[value_125]
                            value_126 = value_126._value if not value_126._state else value_126.get()
                            value_127 = value_121 > value_126
                            if value_127:
                                def value_128():
                                    nonlocal local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_12, local_t2p_l241_ea025e53d8_28, local_t2p_l242_b6edf2537f_29, local_t2p_l247_8ba40fafca_49, local_t2p_l248_babe08786a_84
                                    value_129 = local_t2p_l233_e0ea624ee3_0
                                    value_130 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_129, "Range out of order in character class", True)
                                    return (value_130,)
                                _forwarded = value_128()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                            value_131 = None
                            try:
                                value_133 = local_t2p_l246_0cb76d6b74_48
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133._value if not value_133._state else value_133.get()
                                value_132 = value_134
                            except PortableFault as value_135:
                                value_131 = value_135
                                value_132 = None
                            value_136 = 1.0
                            if math.isnan(value_136):
                                value_136 = 0
                            elif math.isinf(value_136):
                                value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                            else:
                                value_136 = int(value_136)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            value_138 = local_t2p_l250_56655f14ae_105
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138._value if not value_138._state else value_138.get()
                            value_140 = 0.0
                            if math.isnan(value_140):
                                value_140 = 0
                            elif math.isinf(value_140):
                                value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                            else:
                                value_140 = int(value_140)
                            value_141 = int(value_140) & ((1 << 64) - 1)
                            if value_141 < 0 or value_141 >= len(value_139.cells):
                                raise PortableFault(1, None)
                            value_142 = value_139.cells[value_141]
                            value_142 = value_142._value if not value_142._state else value_142.get()
                            if value_131 is not None:
                                raise value_131
                            if value_137 < 0 or value_137 >= len(value_132.cells):
                                raise PortableFault(1, None)
                            value_132.cells[value_137].value = value_142
                            local_t2p_l247_8ba40fafca_49 = True
                        else:
                            pass
                value_143 = local_t2p_l233_e0ea624ee3_0
                value_144 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_143, True)
                local_t2p_l251_ee109d0e5e_144 = value_144
                value_146 = local_t2p_l251_ee109d0e5e_144
                value_147 = value_146 == 38.0
                value_148 = value_147
                if not value_147:
                    value_149 = local_t2p_l251_ee109d0e5e_144
                    value_150 = value_149 == 45.0
                    value_148 = value_150
                value_151 = value_148
                if value_148:
                    value_152 = local_t2p_l233_e0ea624ee3_0
                    value_153 = fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_152, 1.0, True)
                    value_154 = local_t2p_l251_ee109d0e5e_144
                    value_155 = value_153 == value_154
                    value_151 = value_155
                if value_151:
                    value_157 = local_t2p_l251_ee109d0e5e_144
                    value_156 = value_157
                else:
                    value_156 = 0.0
                local_t2p_l252_8ef0626be3_157 = value_156
                value_159 = local_t2p_l242_b6edf2537f_29
                value_160 = value_159 == 0.0
                if value_160:
                    value_161 = local_t2p_l252_8ef0626be3_157
                    local_t2p_l241_ea025e53d8_28 = value_161
                else:
                    pass
                value_162 = local_t2p_l241_ea025e53d8_28
                value_163 = value_162 != 0.0
                if value_163:
                    value_164 = local_t2p_l247_8ba40fafca_49
                    value_165 = value_164
                    if not value_164:
                        value_166 = local_t2p_l252_8ef0626be3_157
                        value_167 = local_t2p_l241_ea025e53d8_28
                        value_168 = value_166 != value_167
                        value_169 = value_168
                        if value_168:
                            value_170 = local_t2p_l251_ee109d0e5e_144
                            value_171 = value_170 != 93.0
                            value_169 = value_171
                        value_165 = value_169
                    if value_165:
                        value_172 = local_t2p_l233_e0ea624ee3_0
                        value_173 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_172, "Invalid set operation in character class", True)
                        return value_173
                    else:
                        pass
                    value_174 = local_t2p_l244_a1c0e986e2_43._value if not local_t2p_l244_a1c0e986e2_43._state else local_t2p_l244_a1c0e986e2_43.get()
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174._value if not value_174._state else value_174.get()
                    value_176 = len(value_175.cells)
                    value_177 = int(value_176) & ((1 << 64) - 1)
                    value_178 = float(value_177)
                    value_179 = value_178 == 0.0
                    if value_179:
                        value_180 = local_t2p_l233_e0ea624ee3_0
                        value_181 = local_t2p_l246_0cb76d6b74_48
                        value_182 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_181, True)
                        value_183 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_180, value_182, False, True)
                        local_t2p_l244_a1c0e986e2_43._value = value_183
                        local_t2p_l244_a1c0e986e2_43._state = 0
                    else:
                        pass
                    value_184 = local_t2p_l240_b2de68daa3_27
                    value_185 = local_t2p_l233_e0ea624ee3_0
                    value_186 = local_t2p_l244_a1c0e986e2_43._value if not local_t2p_l244_a1c0e986e2_43._state else local_t2p_l244_a1c0e986e2_43.get()
                    value_187 = local_t2p_l242_b6edf2537f_29
                    value_188 = value_187 > 0.0
                    value_189 = value_188
                    if value_188:
                        value_190 = local_t2p_l241_ea025e53d8_28
                        value_191 = value_190 == 45.0
                        value_189 = value_191
                    value_192 = fn_t2p_rt_regexp_ts_setTest_27846____3be3612487(state, value_185, value_186, value_189, True)
                    value_193 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_184, value_192, True)
                else:
                    value_194 = local_t2p_l252_8ef0626be3_157
                    value_195 = value_194 != 0.0
                    if value_195:
                        value_196 = local_t2p_l233_e0ea624ee3_0
                        value_197 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_196, "Invalid set operation in character class", True)
                        return value_197
                    else:
                        pass
                    value_198 = local_t2p_l244_a1c0e986e2_43._value if not local_t2p_l244_a1c0e986e2_43._state else local_t2p_l244_a1c0e986e2_43.get()
                    if value_198 is None:
                        raise PortableFault(1, None)
                    value_199 = value_198._value if not value_198._state else value_198.get()
                    value_200 = len(value_199.cells)
                    value_201 = int(value_200) & ((1 << 64) - 1)
                    value_202 = float(value_201)
                    value_203 = value_202 > 0.0
                    if value_203:
                        value_204 = local_t2p_l236_fe30b3e5b5_17
                        if value_204 is None:
                            raise PortableFault(1, None)
                        value_205 = value_204._value if not value_204._state else value_204.get()
                        value_206 = local_t2p_l244_a1c0e986e2_43._value if not local_t2p_l244_a1c0e986e2_43._state else local_t2p_l244_a1c0e986e2_43.get()
                        value_207 = value_205.capacity
                        try:
                            value_205.cells.append(_Cell(value_206))
                            value_208 = len(value_205.cells)
                            value_205.capacity = value_207 if value_208 <= value_207 else max(value_208, max(1, value_207 * 2))
                            if value_205.capacity != value_207:
                                value_205.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_209 = local_t2p_l238_82cc8a8f4f_22
                        value_210 = local_t2p_l246_0cb76d6b74_48
                        value_211 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_209, value_210, True)
                value_212 = local_t2p_l242_b6edf2537f_29
                value_213 = value_212 + 1.0
                local_t2p_l242_b6edf2537f_29 = value_213
                value_214 = local_t2p_l252_8ef0626be3_157
                value_215 = value_214 != 0.0
                if value_215:
                    value_216 = None
                    try:
                        value_218 = local_t2p_l233_e0ea624ee3_0
                        if value_218 is None:
                            raise PortableFault(1, None)
                        value_219 = value_218._value if not value_218._state else value_218.get()
                        value_217 = value_219
                    except PortableFault as value_220:
                        value_216 = value_220
                        value_217 = None
                    value_221 = local_t2p_l233_e0ea624ee3_0
                    if value_221 is None:
                        raise PortableFault(1, None)
                    value_222 = value_221._value if not value_221._state else value_221.get()
                    value_223 = (value_222._fields[1].get() if value_222._addressed & (1 << 1) else value_222._fields[1])
                    value_224 = value_223 + 2.0
                    if value_216 is not None:
                        raise value_216
                    value_217._cell(1).value = value_224
                    value_225 = local_t2p_l233_e0ea624ee3_0
                    value_226 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_225, True)
                    value_227 = value_226 == 93.0
                    value_228 = value_227
                    if not value_227:
                        value_229 = local_t2p_l233_e0ea624ee3_0
                        value_230 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_229, True)
                        value_231 = local_t2p_l252_8ef0626be3_157
                        value_232 = value_230 == value_231
                        value_228 = value_232
                    if value_228:
                        value_233 = local_t2p_l233_e0ea624ee3_0
                        value_234 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_233, "Invalid character in character class", True)
                        return value_234
                    else:
                        pass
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
        value_235 = None
        try:
            value_237 = local_t2p_l233_e0ea624ee3_0
            if value_237 is None:
                raise PortableFault(1, None)
            value_238 = value_237._value if not value_237._state else value_237.get()
            value_236 = value_238
        except PortableFault as value_239:
            value_235 = value_239
            value_236 = None
        value_240 = local_t2p_l233_e0ea624ee3_0
        if value_240 is None:
            raise PortableFault(1, None)
        value_241 = value_240._value if not value_240._state else value_240.get()
        value_242 = (value_241._fields[1].get() if value_241._addressed & (1 << 1) else value_241._fields[1])
        value_243 = value_242 + 1.0
        if value_235 is not None:
            raise value_235
        value_236._cell(1).value = value_243
        value_244 = local_t2p_l241_ea025e53d8_28
        value_245 = value_244 != 0.0
        if value_245:
            value_246 = local_t2p_l240_b2de68daa3_27
            if value_246 is None:
                raise PortableFault(1, None)
            value_247 = value_246._value if not value_246._state else value_246.get()
            value_248 = value_247.capacity
            try:
                value_247.cells.append(_Cell(2.0))
                value_249 = len(value_247.cells)
                value_247.capacity = value_248 if value_249 <= value_248 else max(value_249, max(1, value_248 * 2))
                if value_247.capacity != value_248:
                    value_247.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_250 = local_t2p_l240_b2de68daa3_27
            if value_250 is None:
                raise PortableFault(1, None)
            value_251 = value_250._value if not value_250._state else value_250.get()
            value_252 = value_251.capacity
            try:
                value_251.cells.append(_Cell(1.0))
                value_253 = len(value_251.cells)
                value_251.capacity = value_252 if value_253 <= value_252 else max(value_253, max(1, value_252 * 2))
                if value_251.capacity != value_252:
                    value_251.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_254 = local_t2p_l236_fe30b3e5b5_17
            if value_254 is None:
                raise PortableFault(1, None)
            value_255 = value_254._value if not value_254._state else value_254.get()
            value_256 = local_t2p_l240_b2de68daa3_27
            value_257 = value_255.capacity
            try:
                value_255.cells.append(_Cell(value_256))
                value_258 = len(value_255.cells)
                value_255.capacity = value_257 if value_258 <= value_257 else max(value_258, max(1, value_257 * 2))
                if value_255.capacity != value_257:
                    value_255.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_259 = local_t2p_l236_fe30b3e5b5_17
        if value_259 is None:
            raise PortableFault(1, None)
        value_260 = value_259._value if not value_259._state else value_259.get()
        value_261 = len(value_260.cells)
        value_262 = int(value_261) & ((1 << 64) - 1)
        value_263 = float(value_262)
        value_264 = value_263 == 0.0
        if value_264:
            value_265 = local_t2p_l233_e0ea624ee3_0
            value_266 = local_t2p_l238_82cc8a8f4f_22
            value_267 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_266, True)
            value_268 = local_t2p_l234_99f8724dff_12
            value_269 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_265, value_267, value_268, True)
            return value_269
        else:
            pass
        value_270 = local_t2p_l238_82cc8a8f4f_22
        if value_270 is None:
            raise PortableFault(1, None)
        value_271 = value_270._value if not value_270._state else value_270.get()
        value_272 = len(value_271.cells)
        value_273 = int(value_272) & ((1 << 64) - 1)
        value_274 = float(value_273)
        value_275 = value_274 > 0.0
        if value_275:
            value_276 = local_t2p_l236_fe30b3e5b5_17
            if value_276 is None:
                raise PortableFault(1, None)
            value_277 = value_276._value if not value_276._state else value_276.get()
            value_278 = local_t2p_l233_e0ea624ee3_0
            value_279 = local_t2p_l238_82cc8a8f4f_22
            value_280 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_279, True)
            value_281 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_278, value_280, False, True)
            value_282 = value_277.capacity
            try:
                value_277.cells.append(_Cell(value_281))
                value_283 = len(value_277.cells)
                value_277.capacity = value_282 if value_283 <= value_282 else max(value_283, max(1, value_282 * 2))
                if value_277.capacity != value_282:
                    value_277.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_284 = local_t2p_l236_fe30b3e5b5_17
        value_285 = unit_efc399a19347.fn_t2p_rt_regexp_ts_choices_7000____fc373ec304(state, value_284, True)
        local_t2p_l253_976a7ba71d_285 = value_285
        value_287 = local_t2p_l234_99f8724dff_12
        value_288 = not (value_287)
        if value_288:
            value_289 = local_t2p_l253_976a7ba71d_285
            return value_289
        else:
            pass
        value_290 = local_t2p_l233_e0ea624ee3_0
        value_291 = local_t2p_l253_976a7ba71d_285
        value_292 = fn_t2p_rt_regexp_ts_setTest_27846____3be3612487(state, value_290, value_291, True, True)
        local_t2p_l254_9eb1c5a67d_292 = value_292
        value_294 = local_t2p_l254_9eb1c5a67d_292
        if value_294 is None:
            raise PortableFault(1, None)
        value_295 = value_294._value if not value_294._state else value_294.get()
        value_296 = value_295.capacity
        try:
            value_295.cells.append(_Cell(2.0))
            value_297 = len(value_295.cells)
            value_295.capacity = value_296 if value_297 <= value_296 else max(value_297, max(1, value_296 * 2))
            if value_295.capacity != value_296:
                value_295.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_298 = local_t2p_l254_9eb1c5a67d_292
        if value_298 is None:
            raise PortableFault(1, None)
        value_299 = value_298._value if not value_298._state else value_298.get()
        value_300 = value_299.capacity
        try:
            value_299.cells.append(_Cell(1.0))
            value_301 = len(value_299.cells)
            value_299.capacity = value_300 if value_301 <= value_300 else max(value_301, max(1, value_300 * 2))
            if value_299.capacity != value_300:
                value_299.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_302 = local_t2p_l254_9eb1c5a67d_292
        return value_302
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352 = False
def fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "u", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get unicode", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "unicode", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790 = False
def fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790, unit_4fb770ef35bb, unit_5229676a188f, unit_8464c6923070, unit_881de94e997a, unit_8bbb157562b1, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69917____2a4dfa4790 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1):
                return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0, argument1):
                return unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e, invoke, clone, state._function_code(unit_881de94e997a.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_55_7f039aed3e), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1):
                return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_7()
            return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpSymbolSearch_5757_ab198a76ba), (state, ))
        value_8 = value_7()
        def value_9():
            def invoke(argument0, argument1):
                return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_9()
            return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6), (state, ))
        value_10 = value_9()
        def value_11():
            def invoke(argument0, argument1):
                return unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_11()
            return _Function(unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933, invoke, clone, state._function_code(unit_8464c6923070.fn_t2p_rt_regexp_ts_regExpSymbolSplit_62703_c1e5c9f933), (state, ))
        value_12 = value_11()
        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsInstallRegExpHooks_1645_f95f0d51fb(state, value_2, value_4, value_6, value_8, value_10, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb = False
def fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb, unit_232313f05355, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_e6652cdee45c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "match", True)
        def value_3():
            def invoke(argument0, argument1):
                return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.match]", 1.0, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_1, value_2, value_5, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735 = False
def fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735, unit_232313f05355, unit_4fb770ef35bb, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70339____f042c14735 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "replace", True)
        def value_3():
            def invoke(argument0, argument1):
                return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6), (state, ))
        value_4 = value_3()
        value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.replace]", 2.0, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_1, value_2, value_5, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value
