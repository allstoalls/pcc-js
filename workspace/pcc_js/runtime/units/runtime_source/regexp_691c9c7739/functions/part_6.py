# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_eat_3897____2f525d5610 = False
def fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_eat_3897____2f525d5610"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
    global _linked_fn_t2p_rt_regexp_ts_eat_3897____2f525d5610, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_eat_3897____2f525d5610:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_eat_3897____2f525d5610 = True
    try:
        value_3 = local_t2p_l18_8601e4b9fd_0
        value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3, True)
        value_5 = local_t2p_l19_4c1a73dcb3_1
        value_6 = value_4 == value_5
        if value_6:
            value_7 = None
            try:
                value_9 = local_t2p_l18_8601e4b9fd_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_8 = value_10
            except PortableFault as value_11:
                value_7 = value_11
                value_8 = None
            value_12 = local_t2p_l18_8601e4b9fd_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            value_15 = value_14 + 1.0
            if value_7 is not None:
                raise value_7
            value_8._cell(1).value = value_15
            return True
        else:
            pass
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575 = False
def fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, local_t2p_l22_ac72df1520_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575 = True
    try:
        value_2 = local_t2p_l22_ac72df1520_0
        value_3 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_2, True)
        if value_3:
            value_4 = local_t2p_l22_ac72df1520_0
            value_5 = value_4 - 48.0
            return value_5
        else:
            pass
        value_6 = local_t2p_l22_ac72df1520_0
        value_7 = value_6 >= 97.0
        value_8 = value_7
        if value_7:
            value_9 = local_t2p_l22_ac72df1520_0
            value_10 = value_9 <= 102.0
            value_8 = value_10
        if value_8:
            value_11 = local_t2p_l22_ac72df1520_0
            value_12 = value_11 - 97.0
            value_13 = value_12 + 10.0
            return value_13
        else:
            pass
        value_14 = local_t2p_l22_ac72df1520_0
        value_15 = value_14 - 65.0
        value_16 = value_15 + 10.0
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88 = False
def fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, local_t2p_l430_688a88d892_0, local_t2p_l431_a3c7a6ae7b_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88"
    if not _by_value:
        local_t2p_l430_688a88d892_0 = local_t2p_l430_688a88d892_0._value if not local_t2p_l430_688a88d892_0._state else local_t2p_l430_688a88d892_0.get()
        local_t2p_l431_a3c7a6ae7b_1 = local_t2p_l431_a3c7a6ae7b_1._value if not local_t2p_l431_a3c7a6ae7b_1._state else local_t2p_l431_a3c7a6ae7b_1.get()
    global _linked_fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88, unit_5229676a188f, unit_5a6dc32cde16, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88 = True
    try:
        value_3 = local_t2p_l430_688a88d892_0
        value_4 = local_t2p_l431_a3c7a6ae7b_1
        value_5 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a(state, value_3, value_4, True)
        local_t2p_l432_a407c87dff_5 = value_5
        value_7 = unit_5229676a188f.fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state)
        value_8 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_9,))
        value_11 = local_t2p_l430_688a88d892_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l431_a3c7a6ae7b_1
        value_14 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_canonicalFlags_48220____a718e2abb5(state, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l432_a407c87dff_5
        value_17 = _Cell(value_16)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(22, [value_12, value_15, value_17])
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_10, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_20,))
        local_t2p_l433_9754cc4ce1_21 = value_21
        value_23 = local_t2p_l433_9754cc4ce1_21
        value_24 = value_23.tag
        value_25 = value_24 == 7
        if value_25:
            value_26 = local_t2p_l433_9754cc4ce1_21
            if value_26.tag != 7:
                raise PortableFault(1, None)
            value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
            value_28 = 0.0
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_27, "lastIndex", value_29, False, True, False, True)
        else:
            pass
        value_31 = local_t2p_l433_9754cc4ce1_21
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0(state, local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_flagTextHas_54911____f57b031cf0"
    if not _by_value:
        local_t2p_l518_0660c091ee_0 = local_t2p_l518_0660c091ee_0._value if not local_t2p_l518_0660c091ee_0._state else local_t2p_l518_0660c091ee_0.get()
        local_t2p_l519_8cffd8b1b1_1 = local_t2p_l519_8cffd8b1b1_1._value if not local_t2p_l519_8cffd8b1b1_1._state else local_t2p_l519_8cffd8b1b1_1.get()
    try:
        value_3 = local_t2p_l518_0660c091ee_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l520_24a0ed1c81_6 = _Cell(value_6)
        value_8 = local_t2p_l520_24a0ed1c81_6
        value_9 = value_8
        local_t2p_l521_fb7dbd9e24_9 = value_9
        local_t2p_l522_60f1e343f3_10 = 0.0
        while True:
            value_12 = local_t2p_l522_60f1e343f3_10
            value_13 = local_t2p_l521_fb7dbd9e24_9
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l521_fb7dbd9e24_9
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l522_60f1e343f3_10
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
                value_26 = local_t2p_l519_8cffd8b1b1_1
                value_27 = value_25 == value_26
                if value_27:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l522_60f1e343f3_10
                value_29 = value_28 + 1.0
                local_t2p_l522_60f1e343f3_10 = value_29
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871 = False
def fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68400_done___in_f752ec3871 = True
    try:
        value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_68400____cb7aa55012(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
