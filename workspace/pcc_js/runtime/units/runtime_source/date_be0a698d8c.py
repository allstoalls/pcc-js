# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6 = False
def fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_slots_1153____bc8abb92e6"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
        local_t2p_l4_683efe3e44_2 = local_t2p_l4_683efe3e44_2._value if not local_t2p_l4_683efe3e44_2._state else local_t2p_l4_683efe3e44_2.get()
    global _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_slots_1153____bc8abb92e6 = True
    try:
        value_4 = local_t2p_l2_2f5406a576_0
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = local_t2p_l2_2f5406a576_0
            if value_7.tag != 7:
                raise PortableFault(1, None)
            value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
            value_11 = _storage._copy_f170232bf178d6(value_10, False)
            local_t2p_l5_b0cb50bf84_11 = value_11
            value_13 = local_t2p_l5_b0cb50bf84_11
            value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
            value_15 = value_14 == 2
            if value_15:
                value_16 = local_t2p_l5_b0cb50bf84_11
                if value_16.tag != 2:
                    raise PortableFault(1, None)
                value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                return value_17
            else:
                pass
        else:
            pass
        value_18 = local_t2p_l4_683efe3e44_2
        if value_18:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "this is not a Date object.", True)
        else:
            value_20 = local_t2p_l3_4724bf89c3_1
            value_21 = local_t2p_l2_2f5406a576_0
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, "Date", value_20, value_21, True)
        if 0.0 == 0.0:
            value_23 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_23 = 0.0 / 0.0
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(value_23)
        local_t2p_l6_67104717c4_24 = _Cell(value_24)
        value_26 = local_t2p_l6_67104717c4_24
        value_27 = value_26
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9 = False
def fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9 = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        value_4 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_3, "valueOf", True, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a = False
def fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    global _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a = True
    try:
        value_3 = local_t2p_l9_48b1474cb7_0
        value_4 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_3, "setTime", False, True)
        local_t2p_l11_3de17e38ad_4 = value_4
        value_6 = local_t2p_l10_bfb1783f2d_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_7, True)
        value_9 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_8, True)
        local_t2p_l12_ce5cecb714_9 = value_9
        value_11 = None
        try:
            value_13 = local_t2p_l11_3de17e38ad_4
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = local_t2p_l12_ce5cecb714_9
        if value_11 is not None:
            raise value_11
        value_12._cell(0).value = value_16
        value_17 = local_t2p_l12_ce5cecb714_9
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178 = False
def fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_ts_localOffset_1815____dceba3e178"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    global _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178, unit_302496467c1c, unit_978244ecfe9e, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_date_ts_localOffset_1815____dceba3e178 = True
    try:
        value_2 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_b003bb3c2d(state, "TZ", True)
        value_3 = not (value_2)
        if value_3:
            value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date local time after source TZ changes needs a named-zone provider", True)
            return 0.0
        else:
            pass
        value_5 = local_t2p_l13_7c5e0b83ce_0
        value_6 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad(state, value_5, True)
        local_t2p_l14_1e0578a88a_6 = value_6
        value_8 = local_t2p_l14_1e0578a88a_6
        value_9 = -(86400.0)
        value_10 = value_8 < value_9
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l14_1e0578a88a_6
            value_13 = value_12 > 86400.0
            value_11 = value_13
        if value_11:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date local offset exceeds the admitted one-day profile", True)
            return 0.0
        else:
            pass
        value_15 = local_t2p_l14_1e0578a88a_6
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba = False
def fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba:
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba = True
    try:
        value_3 = local_t2p_l16_0ee134e0ea_1
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l15_c11a0aeb31_0
            value_7 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_6, True)
            value_8 = not (value_7)
            value_5 = value_8
        if value_5:
            value_9 = local_t2p_l15_c11a0aeb31_0
            value_10 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_9, True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l15_c11a0aeb31_0
        value_12 = local_t2p_l15_c11a0aeb31_0
        value_13 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_12, True)
        value_14 = value_13 * 1000.0
        value_15 = value_11 + value_14
        value_16 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f = False
def fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    global _linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f:
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f = True
    try:
        value_2 = local_t2p_l17_abcbcd630c_0
        value_3 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l17_abcbcd630c_0
            value_7 = -(8640000086400000.0)
            value_8 = value_6 < value_7
            value_5 = value_8
        value_9 = value_5
        if not value_5:
            value_10 = local_t2p_l17_abcbcd630c_0
            value_11 = value_10 > 8640000086400000.0
            value_9 = value_11
        if value_9:
            if 0.0 == 0.0:
                value_12 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_12 = 0.0 / 0.0
            return value_12
        else:
            pass
        value_13 = local_t2p_l17_abcbcd630c_0
        value_14 = value_13 - 86400000.0
        value_15 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_14, True)
        local_t2p_l18_8601e4b9fd_15 = value_15
        value_17 = local_t2p_l17_abcbcd630c_0
        value_18 = local_t2p_l18_8601e4b9fd_15
        value_19 = value_18 * 1000.0
        value_20 = value_17 - value_19
        local_t2p_l19_4c1a73dcb3_20 = value_20
        value_22 = local_t2p_l19_4c1a73dcb3_20
        value_23 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_22, True)
        value_24 = local_t2p_l18_8601e4b9fd_15
        value_25 = value_23 == value_24
        if value_25:
            value_26 = local_t2p_l19_4c1a73dcb3_20
            return value_26
        else:
            pass
        value_27 = local_t2p_l17_abcbcd630c_0
        value_28 = value_27 + 86400000.0
        value_29 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_28, True)
        local_t2p_l20_414de710bd_29 = value_29
        value_31 = local_t2p_l17_abcbcd630c_0
        value_32 = local_t2p_l20_414de710bd_29
        value_33 = value_32 * 1000.0
        value_34 = value_31 - value_33
        local_t2p_l21_5df930dc86_34 = value_34
        value_36 = local_t2p_l21_5df930dc86_34
        value_37 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_36, True)
        value_38 = local_t2p_l20_414de710bd_29
        value_39 = value_37 == value_38
        if value_39:
            value_41 = local_t2p_l21_5df930dc86_34
            value_40 = value_41
        else:
            value_42 = local_t2p_l19_4c1a73dcb3_20
            value_40 = value_42
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf = False
def fn_t2p_rt_date_ts_setClock_3014____2057165acf(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_setClock_3014____2057165acf"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
        local_t2p_l25_e68f9c066f_3 = local_t2p_l25_e68f9c066f_3._value if not local_t2p_l25_e68f9c066f_3._state else local_t2p_l25_e68f9c066f_3.get()
    global _linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_setClock_3014____2057165acf = True
    try:
        value_5 = local_t2p_l22_ac72df1520_0
        value_6 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_5, "", True, True)
        local_t2p_l26_3953cfda15_6 = value_6
        value_8 = local_t2p_l26_3953cfda15_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        local_t2p_l27_bbe1d21ecf_10 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l28_fa5f01525c_12 = _Cell(value_12)
        value_14 = local_t2p_l28_fa5f01525c_12
        value_15 = value_14
        local_t2p_l29_4c5d1997b2_15 = value_15
        local_t2p_l30_f4b3324412_16 = 0.0
        while True:
            value_18 = local_t2p_l30_f4b3324412_16
            value_19 = local_t2p_l24_80c640f929_2
            value_20 = 4.0 - value_19
            value_21 = value_18 < value_20
            value_22 = value_21
            if value_21:
                value_23 = local_t2p_l30_f4b3324412_16
                value_24 = value_23 == 0.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l30_f4b3324412_16
                    value_27 = local_t2p_l23_70c7383ef8_1
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = len(value_28.cells)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    value_31 = float(value_30)
                    value_32 = value_26 < value_31
                    value_25 = value_32
                value_22 = value_25
            value_33 = value_22
            if not value_33:
                break
            try:
                value_34 = local_t2p_l29_4c5d1997b2_15
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l23_70c7383ef8_1
                value_37 = local_t2p_l30_f4b3324412_16
                value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_36, value_37, True)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_38, True)
                value_40 = value_35.capacity
                try:
                    value_35.cells.append(_Cell(value_39))
                    value_41 = len(value_35.cells)
                    value_35.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                    if value_35.capacity != value_40:
                        value_35.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l30_f4b3324412_16
                value_43 = value_42 + 1.0
                local_t2p_l30_f4b3324412_16 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = local_t2p_l27_bbe1d21ecf_10
        value_45 = local_t2p_l25_e68f9c066f_3
        value_46 = fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, value_44, value_45, True)
        local_t2p_l31_c45a39a612_46 = value_46
        value_48 = local_t2p_l31_c45a39a612_46
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l31_c45a39a612_46
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[5].get() if value_53._addressed & (1 << 5) else value_53._fields[5])
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l31_c45a39a612_46
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[6].get() if value_57._addressed & (1 << 6) else value_57._fields[6])
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l31_c45a39a612_46
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[7].get() if value_61._addressed & (1 << 7) else value_61._fields[7])
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_51, value_55, value_59, value_63], 4)
        local_t2p_l32_adacdc6612_64 = _Cell(value_64)
        value_66 = local_t2p_l32_adacdc6612_64
        value_67 = value_66
        local_t2p_l33_2273933e52_67 = value_67
        local_t2p_l34_ff37ecc8ca_68 = 0.0
        while True:
            value_70 = local_t2p_l34_ff37ecc8ca_68
            value_71 = local_t2p_l29_4c5d1997b2_15
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = len(value_72.cells)
            value_74 = int(value_73) & ((1 << 64) - 1)
            value_75 = float(value_74)
            value_76 = value_70 < value_75
            value_77 = value_76
            if not value_77:
                break
            try:
                value_78 = None
                try:
                    value_80 = local_t2p_l33_2273933e52_67
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l24_80c640f929_2
                value_84 = local_t2p_l34_ff37ecc8ca_68
                value_85 = value_83 + value_84
                value_86 = value_85
                if math.isnan(value_86):
                    value_86 = 0
                elif math.isinf(value_86):
                    value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                else:
                    value_86 = int(value_86)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = local_t2p_l29_4c5d1997b2_15
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = local_t2p_l34_ff37ecc8ca_68
                value_91 = value_90
                if math.isnan(value_91):
                    value_91 = 0
                elif math.isinf(value_91):
                    value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                else:
                    value_91 = int(value_91)
                value_92 = int(value_91) & ((1 << 64) - 1)
                if value_92 < 0 or value_92 >= len(value_89.cells):
                    raise PortableFault(1, None)
                value_93 = value_89.cells[value_92]
                value_93 = value_93._value if not value_93._state else value_93.get()
                if value_78 is not None:
                    raise value_78
                if value_87 < 0 or value_87 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_79.cells[value_87].value = value_93
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_94 = local_t2p_l34_ff37ecc8ca_68
                value_95 = value_94 + 1.0
                local_t2p_l34_ff37ecc8ca_68 = value_95
            except _Continue:
                continue
            except _Break:
                break
        value_96 = local_t2p_l31_c45a39a612_46
        if value_96 is None:
            raise PortableFault(1, None)
        value_97 = value_96._value if not value_96._state else value_96.get()
        value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
        value_99 = local_t2p_l31_c45a39a612_46
        if value_99 is None:
            raise PortableFault(1, None)
        value_100 = value_99._value if not value_99._state else value_99.get()
        value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
        value_102 = local_t2p_l31_c45a39a612_46
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
        value_105 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, value_98, value_101, value_104, True)
        value_106 = value_105 * 86400000.0
        value_107 = local_t2p_l33_2273933e52_67
        if value_107 is None:
            raise PortableFault(1, None)
        value_108 = value_107._value if not value_107._state else value_107.get()
        value_109 = 0.0
        if math.isnan(value_109):
            value_109 = 0
        elif math.isinf(value_109):
            value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
        else:
            value_109 = int(value_109)
        value_110 = int(value_109) & ((1 << 64) - 1)
        if value_110 < 0 or value_110 >= len(value_108.cells):
            raise PortableFault(1, None)
        value_111 = value_108.cells[value_110]
        value_111 = value_111._value if not value_111._state else value_111.get()
        value_112 = local_t2p_l33_2273933e52_67
        if value_112 is None:
            raise PortableFault(1, None)
        value_113 = value_112._value if not value_112._state else value_112.get()
        value_114 = 1.0
        if math.isnan(value_114):
            value_114 = 0
        elif math.isinf(value_114):
            value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
        else:
            value_114 = int(value_114)
        value_115 = int(value_114) & ((1 << 64) - 1)
        if value_115 < 0 or value_115 >= len(value_113.cells):
            raise PortableFault(1, None)
        value_116 = value_113.cells[value_115]
        value_116 = value_116._value if not value_116._state else value_116.get()
        value_117 = local_t2p_l33_2273933e52_67
        if value_117 is None:
            raise PortableFault(1, None)
        value_118 = value_117._value if not value_117._state else value_117.get()
        value_119 = 2.0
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
        value_122 = local_t2p_l33_2273933e52_67
        if value_122 is None:
            raise PortableFault(1, None)
        value_123 = value_122._value if not value_122._state else value_122.get()
        value_124 = 3.0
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
        value_127 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_111, value_116, value_121, value_126, True)
        value_128 = value_106 + value_127
        local_t2p_l35_b2aa569bbd_128 = value_128
        value_130 = None
        try:
            value_132 = local_t2p_l26_3953cfda15_6
            if value_132 is None:
                raise PortableFault(1, None)
            value_133 = value_132._value if not value_132._state else value_132.get()
            value_131 = value_133
        except PortableFault as value_134:
            value_130 = value_134
            value_131 = None
        value_135 = local_t2p_l25_e68f9c066f_3
        if value_135:
            value_137 = local_t2p_l35_b2aa569bbd_128
            value_138 = fn_t2p_rt_date_ts_localInstant_2602____68b1b9030f(state, value_137, True)
            value_136 = value_138
        else:
            value_139 = local_t2p_l35_b2aa569bbd_128
            value_136 = value_139
        value_140 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_136, True)
        if value_130 is not None:
            raise value_130
        value_131._cell(0).value = value_140
        value_141 = local_t2p_l26_3953cfda15_6
        if value_141 is None:
            raise PortableFault(1, None)
        value_142 = value_141._value if not value_141._state else value_141.get()
        value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
        value_144 = value_143
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_144,))
        return value_145
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4 = False
def fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
    global _linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4, unit_192377749bcf, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4 = True
    try:
        value_3 = local_t2p_l36_817f2a98e4_0
        value_4 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_3, "", True, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l38_1ba6fabe56_6 = value_6
        value_8 = local_t2p_l38_1ba6fabe56_6
        value_9 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_8, True)
        value_10 = not (value_9)
        if value_10:
            if 0.0 == 0.0:
                value_11 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_11 = 0.0 / 0.0
            value_12 = value_11
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
            return value_13
        else:
            pass
        value_14 = local_t2p_l38_1ba6fabe56_6
        value_15 = fn_t2p_rt_date_ts_localOffset_1815____dceba3e178(state, value_14, True)
        value_16 = -(value_15)
        if 60.0 == 0.0:
            value_17 = float('nan') if value_16 == 0.0 or math.isnan(value_16) else math.copysign(float('inf'), value_16 * math.copysign(1.0, 60.0))
        else:
            value_17 = value_16 / 60.0
        value_18 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_17, True)
        local_t2p_l39_f5e4bdac94_18 = value_18
        value_20 = local_t2p_l39_f5e4bdac94_18
        value_21 = value_20 == 0.0
        if value_21:
            value_22 = 0.0
        else:
            value_23 = local_t2p_l39_f5e4bdac94_18
            value_22 = value_23
        value_24 = value_22
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b = False
def fn_t2p_rt_date_ts_readField_4007____518ffa331b(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_readField_4007____518ffa331b"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
        local_t2p_l42_cf6373f4d7_2 = local_t2p_l42_cf6373f4d7_2._value if not local_t2p_l42_cf6373f4d7_2._state else local_t2p_l42_cf6373f4d7_2.get()
    global _linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_readField_4007____518ffa331b = True
    try:
        value_4 = local_t2p_l40_8779ef86a9_0
        value_5 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_4, "", True, True)
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l42_cf6373f4d7_2
        value_9 = fn_t2p_rt_date_ts_readFields_2208____3171b1d3ba(state, value_7, value_8, True)
        local_t2p_l43_afdf41e8b9_9 = value_9
        value_11 = local_t2p_l41_2e65edf862_1
        value_12 = value_11 == 0.0
        if value_12:
            value_13 = local_t2p_l43_afdf41e8b9_9
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            value_16 = value_15
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            return value_17
        else:
            pass
        value_18 = local_t2p_l41_2e65edf862_1
        value_19 = value_18 == 1.0
        if value_19:
            value_20 = local_t2p_l43_afdf41e8b9_9
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            return value_24
        else:
            pass
        value_25 = local_t2p_l41_2e65edf862_1
        value_26 = value_25 == 2.0
        if value_26:
            value_27 = local_t2p_l43_afdf41e8b9_9
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
            value_30 = value_29
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
            return value_31
        else:
            pass
        value_32 = local_t2p_l41_2e65edf862_1
        value_33 = value_32 == 3.0
        if value_33:
            value_34 = local_t2p_l43_afdf41e8b9_9
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
            return value_38
        else:
            pass
        value_39 = local_t2p_l41_2e65edf862_1
        value_40 = value_39 == 4.0
        if value_40:
            value_41 = local_t2p_l43_afdf41e8b9_9
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[4].get() if value_42._addressed & (1 << 4) else value_42._fields[4])
            value_44 = value_43
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
            return value_45
        else:
            pass
        value_46 = local_t2p_l41_2e65edf862_1
        value_47 = value_46 == 5.0
        if value_47:
            value_48 = local_t2p_l43_afdf41e8b9_9
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[5].get() if value_49._addressed & (1 << 5) else value_49._fields[5])
            value_51 = value_50
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
            return value_52
        else:
            pass
        value_53 = local_t2p_l41_2e65edf862_1
        value_54 = value_53 == 6.0
        if value_54:
            value_55 = local_t2p_l43_afdf41e8b9_9
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[6].get() if value_56._addressed & (1 << 6) else value_56._fields[6])
            value_58 = value_57
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
            return value_59
        else:
            pass
        value_60 = local_t2p_l43_afdf41e8b9_9
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[7].get() if value_61._addressed & (1 << 7) else value_61._fields[7])
        value_63 = value_62
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
        return value_64
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121 = False
def fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_date_ts_digits_4485____26a5eec121"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
    global _linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_digits_4485____26a5eec121 = True
    try:
        value_3 = local_t2p_l44_98e87f3811_0
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_5, True)
        local_t2p_l46_1d7e83e9bb_6 = value_6
        while True:
            value_8 = local_t2p_l46_1d7e83e9bb_6
            value_9 = len(value_8.encode('utf-16-le')) // 2
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = local_t2p_l45_43479e4ff3_1
            value_13 = value_11 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l46_1d7e83e9bb_6
                value_16 = "0" + value_15
                local_t2p_l46_1d7e83e9bb_6 = value_16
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
        value_17 = local_t2p_l46_1d7e83e9bb_6
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_iso_4646____154834105b = False
def fn_t2p_rt_date_ts_iso_4646____154834105b(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_iso_4646____154834105b"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
    global _linked_fn_t2p_rt_date_ts_iso_4646____154834105b, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_iso_4646____154834105b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_iso_4646____154834105b = True
    try:
        value_3 = local_t2p_l47_e24738c294_0
        value_4 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_3, "toISOString", False, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l49_dfa465f779_6 = value_6
        value_8 = local_t2p_l49_dfa465f779_6
        value_9 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_11, "Invalid time value", True)
            value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l49_dfa465f779_6
        value_15 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_14, True)
        local_t2p_l50_a93244f920_15 = value_15
        value_17 = local_t2p_l50_a93244f920_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = value_19 < 0.0
        if value_20:
            value_22 = local_t2p_l50_a93244f920_15
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
            value_25 = -(value_24)
            value_26 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_25, 6.0, True)
            value_27 = "-" + value_26
            value_21 = value_27
        else:
            value_28 = local_t2p_l50_a93244f920_15
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
            value_31 = value_30 > 9999.0
            if value_31:
                value_33 = local_t2p_l50_a93244f920_15
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_35, 6.0, True)
                value_37 = "+" + value_36
                value_32 = value_37
            else:
                value_38 = local_t2p_l50_a93244f920_15
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                value_41 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_40, 4.0, True)
                value_32 = value_41
            value_21 = value_32
        local_t2p_l51_495981ac44_41 = value_21
        value_43 = local_t2p_l51_495981ac44_41
        value_44 = value_43 + "-"
        value_45 = local_t2p_l50_a93244f920_15
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
        value_48 = value_47 + 1.0
        value_49 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_48, 2.0, True)
        value_50 = value_44 + value_49
        value_51 = value_50 + "-"
        value_52 = local_t2p_l50_a93244f920_15
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
        value_55 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_54, 2.0, True)
        value_56 = value_51 + value_55
        value_57 = value_56 + "T"
        value_58 = local_t2p_l50_a93244f920_15
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
        value_61 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_60, 2.0, True)
        value_62 = value_57 + value_61
        value_63 = value_62 + ":"
        value_64 = local_t2p_l50_a93244f920_15
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = (value_65._fields[5].get() if value_65._addressed & (1 << 5) else value_65._fields[5])
        value_67 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_66, 2.0, True)
        value_68 = value_63 + value_67
        value_69 = value_68 + ":"
        value_70 = local_t2p_l50_a93244f920_15
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[6].get() if value_71._addressed & (1 << 6) else value_71._fields[6])
        value_73 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_72, 2.0, True)
        value_74 = value_69 + value_73
        value_75 = value_74 + "."
        value_76 = local_t2p_l50_a93244f920_15
        if value_76 is None:
            raise PortableFault(1, None)
        value_77 = value_76._value if not value_76._state else value_76.get()
        value_78 = (value_77._fields[7].get() if value_77._addressed & (1 << 7) else value_77._fields[7])
        value_79 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_78, 3.0, True)
        value_80 = value_75 + value_79
        value_81 = value_80 + "Z"
        value_82 = value_81
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6 = False
def fn_t2p_rt_date_ts_utc_5381____f7124880e6(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_utc_5381____f7124880e6"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
    global _linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_utc_5381____f7124880e6 = True
    try:
        value_3 = local_t2p_l52_4223434bf1_0
        value_4 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_3, "toUTCString", False, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l54_0591951947_6 = value_6
        value_8 = local_t2p_l54_0591951947_6
        value_9 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = "Invalid Date"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            return value_12
        else:
            pass
        value_13 = local_t2p_l54_0591951947_6
        value_14 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_13, True)
        local_t2p_l55_88de113ff7_14 = value_14
        value_16 = local_t2p_l55_88de113ff7_14
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        value_19 = value_18 < 0.0
        if value_19:
            value_21 = local_t2p_l55_88de113ff7_14
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
            value_24 = -(value_23)
            value_25 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_24, 4.0, True)
            value_26 = "-" + value_25
            value_20 = value_26
        else:
            value_27 = local_t2p_l55_88de113ff7_14
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
            value_30 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_29, 4.0, True)
            value_20 = value_30
        local_t2p_l56_3eec12e389_30 = value_20
        value_32 = state.global_t2p_rt_date_ts_weekdays_5208____91c2a1f733
        value_32 = value_32._value if not value_32._state else value_32.get()
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = local_t2p_l55_88de113ff7_14
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
        value_37 = value_36
        if math.isnan(value_37):
            value_37 = 0
        elif math.isinf(value_37):
            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
        else:
            value_37 = int(value_37)
        value_38 = int(value_37) & ((1 << 64) - 1)
        if value_38 < 0 or value_38 >= len(value_33.cells):
            raise PortableFault(1, None)
        value_39 = value_33.cells[value_38]
        value_39 = value_39._value if not value_39._state else value_39.get()
        value_40 = value_39 + ", "
        value_41 = local_t2p_l55_88de113ff7_14
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
        value_44 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_43, 2.0, True)
        value_45 = value_40 + value_44
        value_46 = value_45 + " "
        value_47 = state.global_t2p_rt_date_ts_months_5279____d7548975c8
        value_47 = value_47._value if not value_47._state else value_47.get()
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = local_t2p_l55_88de113ff7_14
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
        value_52 = value_51
        if math.isnan(value_52):
            value_52 = 0
        elif math.isinf(value_52):
            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
        else:
            value_52 = int(value_52)
        value_53 = int(value_52) & ((1 << 64) - 1)
        if value_53 < 0 or value_53 >= len(value_48.cells):
            raise PortableFault(1, None)
        value_54 = value_48.cells[value_53]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = value_46 + value_54
        value_56 = value_55 + " "
        value_57 = local_t2p_l56_3eec12e389_30
        value_58 = value_56 + value_57
        value_59 = value_58 + " "
        value_60 = local_t2p_l55_88de113ff7_14
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
        value_63 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_62, 2.0, True)
        value_64 = value_59 + value_63
        value_65 = value_64 + ":"
        value_66 = local_t2p_l55_88de113ff7_14
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = (value_67._fields[5].get() if value_67._addressed & (1 << 5) else value_67._fields[5])
        value_69 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_68, 2.0, True)
        value_70 = value_65 + value_69
        value_71 = value_70 + ":"
        value_72 = local_t2p_l55_88de113ff7_14
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
        value_75 = fn_t2p_rt_date_ts_digits_4485____26a5eec121(state, value_74, 2.0, True)
        value_76 = value_71 + value_75
        value_77 = value_76 + " GMT"
        value_78 = value_77
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        return value_79
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88 = False
def fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
    global _linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88, unit_0a6bd290a948, unit_192377749bcf, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88:
        from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88 = True
    try:
        value_3 = local_t2p_l57_b6d032597d_0
        value_4 = fn_t2p_rt_date_ts_slots_1153____bc8abb92e6(state, value_3, "toLocaleDateString", True, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l59_1390630493_6 = value_6
        value_8 = local_t2p_l58_6c79e4146d_1
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        local_t2p_l60_9f8a8b22eb_9 = value_9
        value_11 = local_t2p_l59_1390630493_6
        value_12 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_11, True)
        value_13 = not (value_12)
        if value_13:
            value_14 = "Invalid Date"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            return value_15
        else:
            pass
        value_16 = local_t2p_l60_9f8a8b22eb_9
        value_17 = value_16.tag
        value_18 = value_17 != 4
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l60_9f8a8b22eb_9
            if value_20.tag != 4:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = value_21 != "en-US-u-ca-indian"
            value_19 = value_22
        if value_19:
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date.prototype.toLocaleDateString in this locale is not translated yet", True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l58_6c79e4146d_1
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 1.0, True)
        value_26 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75(state, value_25, True)
        value_27 = value_26 != "UTC"
        if value_27:
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date.prototype.toLocaleDateString outside UTC is not translated yet", True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l59_1390630493_6
        value_30 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, value_29, True)
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
        local_t2p_l61_2f58a2b6a6_32 = value_32
        value_34 = local_t2p_l59_1390630493_6
        if 86400000.0 == 0.0:
            value_35 = float('nan') if value_34 == 0.0 or math.isnan(value_34) else math.copysign(float('inf'), value_34 * math.copysign(1.0, 86400000.0))
        else:
            value_35 = value_34 / 86400000.0
        value_36 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_35, True)
        value_37 = local_t2p_l61_2f58a2b6a6_32
        value_38 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_37, True)
        value_39 = value_36 - value_38
        value_40 = value_39 - 80.0
        local_t2p_l62_b3013a9588_40 = value_40
        value_42 = local_t2p_l62_b3013a9588_40
        value_43 = value_42 < 0.0
        if value_43:
            value_44 = local_t2p_l61_2f58a2b6a6_32
            value_45 = value_44 - 1.0
            local_t2p_l61_2f58a2b6a6_32 = value_45
            value_46 = local_t2p_l62_b3013a9588_40
            value_47 = local_t2p_l61_2f58a2b6a6_32
            value_48 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_47, True)
            if value_48:
                value_49 = 366.0
            else:
                value_49 = 365.0
            value_50 = value_46 + value_49
            local_t2p_l62_b3013a9588_40 = value_50
        else:
            pass
        value_51 = local_t2p_l61_2f58a2b6a6_32
        value_52 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_51, True)
        if value_52:
            value_53 = 31.0
        else:
            value_53 = 30.0
        local_t2p_l63_db453540ac_53 = value_53
        local_t2p_l64_adcd6ff785_54 = 1.0
        value_56 = local_t2p_l62_b3013a9588_40
        value_57 = local_t2p_l63_db453540ac_53
        value_58 = value_56 >= value_57
        if value_58:
            value_59 = local_t2p_l62_b3013a9588_40
            value_60 = local_t2p_l63_db453540ac_53
            value_61 = value_59 - value_60
            local_t2p_l62_b3013a9588_40 = value_61
            value_62 = local_t2p_l62_b3013a9588_40
            value_63 = value_62 < 155.0
            if value_63:
                value_65 = local_t2p_l62_b3013a9588_40
                if 31.0 == 0.0:
                    value_66 = float('nan') if value_65 == 0.0 or math.isnan(value_65) else math.copysign(float('inf'), value_65 * math.copysign(1.0, 31.0))
                else:
                    value_66 = value_65 / 31.0
                value_67 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_66, True)
                value_68 = 2.0 + value_67
                value_64 = value_68
            else:
                value_69 = local_t2p_l62_b3013a9588_40
                value_70 = value_69 - 155.0
                if 30.0 == 0.0:
                    value_71 = float('nan') if value_70 == 0.0 or math.isnan(value_70) else math.copysign(float('inf'), value_70 * math.copysign(1.0, 30.0))
                else:
                    value_71 = value_70 / 30.0
                value_72 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_71, True)
                value_73 = 7.0 + value_72
                value_64 = value_73
            local_t2p_l64_adcd6ff785_54 = value_64
            value_74 = local_t2p_l62_b3013a9588_40
            value_75 = value_74 < 155.0
            if value_75:
                value_77 = local_t2p_l62_b3013a9588_40
                if 31.0 == 0.0:
                    value_78 = float('nan')
                else:
                    try:
                        value_78 = math.fmod(value_77, 31.0)
                    except ValueError:
                        value_78 = float('nan')
                value_76 = value_78
            else:
                value_79 = local_t2p_l62_b3013a9588_40
                value_80 = value_79 - 155.0
                if 30.0 == 0.0:
                    value_81 = float('nan')
                else:
                    try:
                        value_81 = math.fmod(value_80, 30.0)
                    except ValueError:
                        value_81 = float('nan')
                value_76 = value_81
            local_t2p_l62_b3013a9588_40 = value_76
        else:
            pass
        value_82 = local_t2p_l64_adcd6ff785_54
        local_t2p_l65_f9c133897b_82 = value_82
        value_84 = local_t2p_l65_f9c133897b_82
        value_85 = value_84 == 0.0
        if value_85:
            value_86 = "0"
        else:
            value_87 = local_t2p_l65_f9c133897b_82
            value_88 = _t2p_float_text(value_87, 64, "Decimal")
            value_86 = value_88
        value_89 = value_86
        value_90 = value_89 + "/"
        value_91 = local_t2p_l62_b3013a9588_40
        value_92 = value_91 + 1.0
        local_t2p_l66_5e235f308e_92 = value_92
        value_94 = local_t2p_l66_5e235f308e_92
        value_95 = value_94 == 0.0
        if value_95:
            value_96 = "0"
        else:
            value_97 = local_t2p_l66_5e235f308e_92
            value_98 = _t2p_float_text(value_97, 64, "Decimal")
            value_96 = value_98
        value_99 = value_96
        value_100 = value_90 + value_99
        value_101 = value_100 + "/"
        value_102 = local_t2p_l61_2f58a2b6a6_32
        value_103 = value_102 - 78.0
        local_t2p_l67_c324e1f797_103 = value_103
        value_105 = local_t2p_l67_c324e1f797_103
        value_106 = value_105 == 0.0
        if value_106:
            value_107 = "0"
        else:
            value_108 = local_t2p_l67_c324e1f797_103
            value_109 = _t2p_float_text(value_108, 64, "Decimal")
            value_107 = value_109
        value_110 = value_107
        value_111 = value_101 + value_110
        value_112 = value_111 + " Śaka"
        value_113 = value_112
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        return value_114
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76 = False
def fn_t2p_rt_date_ts_toJSON_7128____251db4eb76(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_toJSON_7128____251db4eb76"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
    global _linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e9780ac52faa, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_date_ts_toJSON_7128____251db4eb76 = True
    try:
        value_3 = local_t2p_l68_7c1e8a52bd_0
        value_4 = value_3.tag
        value_5 = value_4 == 1
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l68_7c1e8a52bd_0
            value_8 = value_7.tag
            value_9 = value_8 == 0
            value_6 = value_9
        if value_6:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert undefined or null to object", True)
            return value_10
        else:
            pass
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l68_7c1e8a52bd_0
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l70_df915044d4_15 = _Cell(value_15)
        value_17 = local_t2p_l70_df915044d4_15
        value_18 = value_17
        value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_11, value_12, value_18, True)
        local_t2p_l71_410ee583b3_19 = value_19
        value_21 = local_t2p_l71_410ee583b3_19
        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_21, "number", True)
        local_t2p_l72_8a8b358134_22 = value_22
        value_24 = local_t2p_l72_8a8b358134_22
        value_25 = value_24.tag
        value_26 = value_25 == 3
        value_27 = value_26
        if value_26:
            value_28 = local_t2p_l72_8a8b358134_22
            if value_28.tag != 3:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            value_30 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_29, True)
            value_31 = not (value_30)
            value_27 = value_31
        if value_27:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_32
        else:
            pass
        value_33 = local_t2p_l71_410ee583b3_19
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "toISOString", True)
        local_t2p_l73_0c46b7f83c_34 = value_34
        value_36 = local_t2p_l73_0c46b7f83c_34
        value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_36, True)
        value_38 = not (value_37)
        if value_38:
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "toISOString is not a function", True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l73_0c46b7f83c_34
        value_41 = local_t2p_l71_410ee583b3_19
        value_42 = _Vector([], 0)
        local_t2p_l74_dfd2936577_42 = _Cell(value_42)
        value_44 = local_t2p_l74_dfd2936577_42
        value_45 = value_44
        value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_41, value_45, True)
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a = False
def fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
    global _linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a = True
    try:
        value_3 = local_t2p_l75_8904cfc5f1_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l75_8904cfc5f1_0
            value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, value_6, True)
            value_8 = "Method Date.prototype [ @@toPrimitive ] called on incompatible receiver " + value_7
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8, True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l76_7abea40ec6_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l77_93acd82ba8_11 = value_11
        value_13 = local_t2p_l77_93acd82ba8_11
        value_14 = value_13.tag
        value_15 = value_14 == 4
        if value_15:
            value_16 = local_t2p_l77_93acd82ba8_11
            if value_16.tag != 4:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = value_17 == "number"
            if value_18:
                value_19 = local_t2p_l75_8904cfc5f1_0
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee(state, value_19, False, True)
                return value_20
            else:
                pass
            value_21 = local_t2p_l77_93acd82ba8_11
            if value_21.tag != 4:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = value_22 == "string"
            value_24 = value_23
            if not value_23:
                value_25 = local_t2p_l77_93acd82ba8_11
                if value_25.tag != 4:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                value_27 = value_26 == "default"
                value_24 = value_27
            if value_24:
                value_28 = local_t2p_l75_8904cfc5f1_0
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee(state, value_28, True, True)
                return value_29
            else:
                pass
            value_30 = local_t2p_l77_93acd82ba8_11
            if value_30.tag != 4:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = "Invalid hint: " + value_31
            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_32, True)
            return value_33
        else:
            pass
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date toPrimitive non-string hint diagnostics need native inspection", True)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_ts_number_8369____d496368153(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_ts_number_8369____d496368153"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
        local_t2p_l80_57d75c6e32_2 = local_t2p_l80_57d75c6e32_2._value if not local_t2p_l80_57d75c6e32_2._state else local_t2p_l80_57d75c6e32_2.get()
    try:
        value_4 = local_t2p_l79_e582939d8a_1
        value_5 = local_t2p_l80_57d75c6e32_2
        value_6 = value_4 + value_5
        value_7 = local_t2p_l78_74f2c69a00_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = value_6 > value_11
        if value_12:
            value_13 = -(1.0)
            return value_13
        else:
            pass
        local_t2p_l81_ac80d6242e_13 = 0.0
        value_15 = local_t2p_l79_e582939d8a_1
        local_t2p_l82_620cd159b2_15 = value_15
        while True:
            value_17 = local_t2p_l82_620cd159b2_15
            value_18 = local_t2p_l79_e582939d8a_1
            value_19 = local_t2p_l80_57d75c6e32_2
            value_20 = value_18 + value_19
            value_21 = value_17 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l78_74f2c69a00_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l82_620cd159b2_15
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
                value_29 = value_28 < 48.0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l78_74f2c69a00_0
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l82_620cd159b2_15
                    value_34 = value_33
                    if math.isnan(value_34):
                        value_34 = 0
                    elif math.isinf(value_34):
                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                    else:
                        value_34 = int(value_34)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    if value_35 < 0 or value_35 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_36 = value_32.cells[value_35]
                    value_36 = value_36._value if not value_36._state else value_36.get()
                    value_37 = value_36 > 57.0
                    value_30 = value_37
                if value_30:
                    value_38 = -(1.0)
                    return value_38
                else:
                    pass
                value_39 = local_t2p_l81_ac80d6242e_13
                value_40 = value_39 * 10.0
                value_41 = local_t2p_l78_74f2c69a00_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l82_620cd159b2_15
                value_44 = value_43
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_46 = value_42.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                value_47 = value_40 + value_46
                value_48 = value_47 - 48.0
                local_t2p_l81_ac80d6242e_13 = value_48
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l82_620cd159b2_15
                value_50 = value_49 + 1.0
                local_t2p_l82_620cd159b2_15 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = local_t2p_l81_ac80d6242e_13
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183 = False
def fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state) -> float:
    "Generated function: fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183"
    global _linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date parsing outside the ECMAScript date-time format needs V8's legacy parser", True)
        if 0.0 == 0.0:
            value_2 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_2 = 0.0 / 0.0
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_parse_9105____047421f359 = False
def fn_t2p_rt_date_ts_parse_9105____047421f359(state, local_t2p_l83_8862fa430a_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_ts_parse_9105____047421f359"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
    global _linked_fn_t2p_rt_date_ts_parse_9105____047421f359, unit_978244ecfe9e, unit_e9780ac52faa
    if not _linked_fn_t2p_rt_date_ts_parse_9105____047421f359:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        _linked_fn_t2p_rt_date_ts_parse_9105____047421f359 = True
    try:
        value_2 = local_t2p_l83_8862fa430a_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l84_b80febd6a6_5 = _Cell(value_5)
        value_7 = local_t2p_l84_b80febd6a6_5
        value_8 = value_7
        local_t2p_l85_d19e62c43f_8 = value_8
        value_10 = local_t2p_l85_d19e62c43f_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        local_t2p_l86_e42fdd540d_14 = value_14
        value_16 = local_t2p_l86_e42fdd540d_14
        value_17 = value_16 == 0.0
        if value_17:
            if 0.0 == 0.0:
                value_18 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_18 = 0.0 / 0.0
            return value_18
        else:
            pass
        local_t2p_l87_b8501ed3b0_18 = 0.0
        local_t2p_l88_53a4f681e3_19 = 1.0
        local_t2p_l89_8ab40717a2_20 = 4.0
        value_22 = local_t2p_l85_d19e62c43f_8
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = 0.0
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        if value_25 < 0 or value_25 >= len(value_23.cells):
            raise PortableFault(1, None)
        value_26 = value_23.cells[value_25]
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = value_26 == 43.0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l85_d19e62c43f_8
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = 0.0
            if math.isnan(value_31):
                value_31 = 0
            elif math.isinf(value_31):
                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
            else:
                value_31 = int(value_31)
            value_32 = int(value_31) & ((1 << 64) - 1)
            if value_32 < 0 or value_32 >= len(value_30.cells):
                raise PortableFault(1, None)
            value_33 = value_30.cells[value_32]
            value_33 = value_33._value if not value_33._state else value_33.get()
            value_34 = value_33 == 45.0
            value_28 = value_34
        if value_28:
            value_35 = local_t2p_l85_d19e62c43f_8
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
            value_40 = value_39 == 45.0
            if value_40:
                value_42 = -(1.0)
                value_41 = value_42
            else:
                value_41 = 1.0
            local_t2p_l88_53a4f681e3_19 = value_41
            local_t2p_l87_b8501ed3b0_18 = 1.0
            local_t2p_l89_8ab40717a2_20 = 6.0
        else:
            pass
        value_43 = local_t2p_l85_d19e62c43f_8
        value_44 = local_t2p_l87_b8501ed3b0_18
        value_45 = local_t2p_l89_8ab40717a2_20
        value_46 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_43, value_44, value_45, True)
        local_t2p_l90_7eadb0def4_46 = value_46
        value_48 = local_t2p_l90_7eadb0def4_46
        value_49 = value_48 < 0.0
        value_50 = value_49
        if not value_49:
            value_51 = local_t2p_l88_53a4f681e3_19
            value_52 = value_51 < 0.0
            value_53 = value_52
            if value_52:
                value_54 = local_t2p_l90_7eadb0def4_46
                value_55 = value_54 == 0.0
                value_53 = value_55
            value_50 = value_53
        if value_50:
            value_56 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
            return value_56
        else:
            pass
        value_57 = local_t2p_l87_b8501ed3b0_18
        value_58 = local_t2p_l89_8ab40717a2_20
        value_59 = value_57 + value_58
        local_t2p_l87_b8501ed3b0_18 = value_59
        value_60 = _Cell(1.0)
        value_61 = _Cell(1.0)
        value_62 = _Vector([value_60, value_61], 2)
        local_t2p_l91_73f9084c56_62 = _Cell(value_62)
        value_64 = local_t2p_l91_73f9084c56_62
        value_65 = value_64
        local_t2p_l92_887e886a3b_65 = value_65
        local_t2p_l93_bae8f70828_66 = 0.0
        while True:
            value_68 = local_t2p_l93_bae8f70828_66
            value_69 = value_68 < 2.0
            value_70 = value_69
            if value_69:
                value_71 = local_t2p_l87_b8501ed3b0_18
                value_72 = local_t2p_l86_e42fdd540d_14
                value_73 = value_71 < value_72
                value_70 = value_73
            value_74 = value_70
            if value_70:
                value_75 = local_t2p_l85_d19e62c43f_8
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = local_t2p_l87_b8501ed3b0_18
                value_78 = value_77
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_76.cells):
                    raise PortableFault(1, None)
                value_80 = value_76.cells[value_79]
                value_80 = value_80._value if not value_80._state else value_80.get()
                value_81 = value_80 == 45.0
                value_74 = value_81
            value_82 = value_74
            if not value_82:
                break
            try:
                value_83 = None
                try:
                    value_85 = local_t2p_l92_887e886a3b_65
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_84 = value_86
                except PortableFault as value_87:
                    value_83 = value_87
                    value_84 = None
                value_88 = local_t2p_l93_bae8f70828_66
                value_89 = value_88
                if math.isnan(value_89):
                    value_89 = 0
                elif math.isinf(value_89):
                    value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                else:
                    value_89 = int(value_89)
                value_90 = int(value_89) & ((1 << 64) - 1)
                value_91 = local_t2p_l85_d19e62c43f_8
                value_92 = local_t2p_l87_b8501ed3b0_18
                value_93 = value_92 + 1.0
                value_94 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_91, value_93, 2.0, True)
                if value_83 is not None:
                    raise value_83
                if value_90 < 0 or value_90 >= len(value_84.cells):
                    raise PortableFault(1, None)
                value_84.cells[value_90].value = value_94
                value_95 = local_t2p_l92_887e886a3b_65
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = local_t2p_l93_bae8f70828_66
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
                value_101 = value_100 < 0.0
                if value_101:
                    value_102 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                    return value_102
                else:
                    pass
                value_103 = local_t2p_l87_b8501ed3b0_18
                value_104 = value_103 + 3.0
                local_t2p_l87_b8501ed3b0_18 = value_104
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_105 = local_t2p_l93_bae8f70828_66
                value_106 = value_105 + 1.0
                local_t2p_l93_bae8f70828_66 = value_106
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l94_457d2acd90_106 = 0.0
        local_t2p_l95_83189293b8_107 = 0.0
        value_109 = local_t2p_l92_887e886a3b_65
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = 0.0
        if math.isnan(value_111):
            value_111 = 0
        elif math.isinf(value_111):
            value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
        else:
            value_111 = int(value_111)
        value_112 = int(value_111) & ((1 << 64) - 1)
        if value_112 < 0 or value_112 >= len(value_110.cells):
            raise PortableFault(1, None)
        value_113 = value_110.cells[value_112]
        value_113 = value_113._value if not value_113._state else value_113.get()
        value_114 = value_113 >= 1.0
        value_115 = value_114
        if value_114:
            value_116 = local_t2p_l92_887e886a3b_65
            if value_116 is None:
                raise PortableFault(1, None)
            value_117 = value_116._value if not value_116._state else value_116.get()
            value_118 = 0.0
            if math.isnan(value_118):
                value_118 = 0
            elif math.isinf(value_118):
                value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
            else:
                value_118 = int(value_118)
            value_119 = int(value_118) & ((1 << 64) - 1)
            if value_119 < 0 or value_119 >= len(value_117.cells):
                raise PortableFault(1, None)
            value_120 = value_117.cells[value_119]
            value_120 = value_120._value if not value_120._state else value_120.get()
            value_121 = value_120 <= 12.0
            value_115 = value_121
        value_122 = value_115
        if value_115:
            value_123 = local_t2p_l92_887e886a3b_65
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = 1.0
            if math.isnan(value_125):
                value_125 = 0
            elif math.isinf(value_125):
                value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
            else:
                value_125 = int(value_125)
            value_126 = int(value_125) & ((1 << 64) - 1)
            if value_126 < 0 or value_126 >= len(value_124.cells):
                raise PortableFault(1, None)
            value_127 = value_124.cells[value_126]
            value_127 = value_127._value if not value_127._state else value_127.get()
            value_128 = value_127 >= 1.0
            value_122 = value_128
        value_129 = value_122
        if value_122:
            value_130 = local_t2p_l92_887e886a3b_65
            if value_130 is None:
                raise PortableFault(1, None)
            value_131 = value_130._value if not value_130._state else value_130.get()
            value_132 = 1.0
            if math.isnan(value_132):
                value_132 = 0
            elif math.isinf(value_132):
                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
            else:
                value_132 = int(value_132)
            value_133 = int(value_132) & ((1 << 64) - 1)
            if value_133 < 0 or value_133 >= len(value_131.cells):
                raise PortableFault(1, None)
            value_134 = value_131.cells[value_133]
            value_134 = value_134._value if not value_134._state else value_134.get()
            value_135 = value_134 <= 31.0
            value_129 = value_135
        local_t2p_l96_15cb31a92e_135 = value_129
        value_137 = local_t2p_l87_b8501ed3b0_18
        value_138 = local_t2p_l86_e42fdd540d_14
        value_139 = value_137 < value_138
        if value_139:
            value_140 = local_t2p_l85_d19e62c43f_8
            if value_140 is None:
                raise PortableFault(1, None)
            value_141 = value_140._value if not value_140._state else value_140.get()
            value_142 = local_t2p_l87_b8501ed3b0_18
            value_143 = value_142
            if math.isnan(value_143):
                value_143 = 0
            elif math.isinf(value_143):
                value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
            else:
                value_143 = int(value_143)
            value_144 = int(value_143) & ((1 << 64) - 1)
            if value_144 < 0 or value_144 >= len(value_141.cells):
                raise PortableFault(1, None)
            value_145 = value_141.cells[value_144]
            value_145 = value_145._value if not value_145._state else value_145.get()
            value_146 = value_145 != 84.0
            if value_146:
                value_147 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                return value_147
            else:
                pass
            value_148 = local_t2p_l85_d19e62c43f_8
            value_149 = local_t2p_l87_b8501ed3b0_18
            value_150 = value_149 + 1.0
            value_151 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_148, value_150, 2.0, True)
            local_t2p_l97_710aa6b62f_151 = value_151
            value_153 = local_t2p_l85_d19e62c43f_8
            value_154 = local_t2p_l87_b8501ed3b0_18
            value_155 = value_154 + 4.0
            value_156 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_153, value_155, 2.0, True)
            local_t2p_l98_fb80d8a83a_156 = value_156
            value_158 = local_t2p_l97_710aa6b62f_151
            value_159 = value_158 < 0.0
            value_160 = value_159
            if not value_159:
                value_161 = local_t2p_l98_fb80d8a83a_156
                value_162 = value_161 < 0.0
                value_160 = value_162
            value_163 = value_160
            if not value_160:
                value_164 = local_t2p_l85_d19e62c43f_8
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = local_t2p_l87_b8501ed3b0_18
                value_167 = value_166 + 3.0
                value_168 = value_167
                if math.isnan(value_168):
                    value_168 = 0
                elif math.isinf(value_168):
                    value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                else:
                    value_168 = int(value_168)
                value_169 = int(value_168) & ((1 << 64) - 1)
                if value_169 < 0 or value_169 >= len(value_165.cells):
                    raise PortableFault(1, None)
                value_170 = value_165.cells[value_169]
                value_170 = value_170._value if not value_170._state else value_170.get()
                value_171 = value_170 != 58.0
                value_163 = value_171
            if value_163:
                value_172 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                return value_172
            else:
                pass
            value_173 = local_t2p_l87_b8501ed3b0_18
            value_174 = value_173 + 6.0
            local_t2p_l87_b8501ed3b0_18 = value_174
            local_t2p_l99_92f082e013_174 = 0.0
            local_t2p_l100_b145b592de_175 = 0.0
            value_177 = local_t2p_l87_b8501ed3b0_18
            value_178 = local_t2p_l86_e42fdd540d_14
            value_179 = value_177 < value_178
            value_180 = value_179
            if value_179:
                value_181 = local_t2p_l85_d19e62c43f_8
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181._value if not value_181._state else value_181.get()
                value_183 = local_t2p_l87_b8501ed3b0_18
                value_184 = value_183
                if math.isnan(value_184):
                    value_184 = 0
                elif math.isinf(value_184):
                    value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                else:
                    value_184 = int(value_184)
                value_185 = int(value_184) & ((1 << 64) - 1)
                if value_185 < 0 or value_185 >= len(value_182.cells):
                    raise PortableFault(1, None)
                value_186 = value_182.cells[value_185]
                value_186 = value_186._value if not value_186._state else value_186.get()
                value_187 = value_186 == 58.0
                value_180 = value_187
            if value_180:
                value_188 = local_t2p_l85_d19e62c43f_8
                value_189 = local_t2p_l87_b8501ed3b0_18
                value_190 = value_189 + 1.0
                value_191 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_188, value_190, 2.0, True)
                local_t2p_l99_92f082e013_174 = value_191
                value_192 = local_t2p_l99_92f082e013_174
                value_193 = value_192 < 0.0
                if value_193:
                    value_194 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                    return value_194
                else:
                    pass
                value_195 = local_t2p_l87_b8501ed3b0_18
                value_196 = value_195 + 3.0
                local_t2p_l87_b8501ed3b0_18 = value_196
                value_197 = local_t2p_l87_b8501ed3b0_18
                value_198 = local_t2p_l86_e42fdd540d_14
                value_199 = value_197 < value_198
                value_200 = value_199
                if value_199:
                    value_201 = local_t2p_l85_d19e62c43f_8
                    if value_201 is None:
                        raise PortableFault(1, None)
                    value_202 = value_201._value if not value_201._state else value_201.get()
                    value_203 = local_t2p_l87_b8501ed3b0_18
                    value_204 = value_203
                    if math.isnan(value_204):
                        value_204 = 0
                    elif math.isinf(value_204):
                        value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                    else:
                        value_204 = int(value_204)
                    value_205 = int(value_204) & ((1 << 64) - 1)
                    if value_205 < 0 or value_205 >= len(value_202.cells):
                        raise PortableFault(1, None)
                    value_206 = value_202.cells[value_205]
                    value_206 = value_206._value if not value_206._state else value_206.get()
                    value_207 = value_206 == 46.0
                    value_200 = value_207
                if value_200:
                    value_208 = local_t2p_l87_b8501ed3b0_18
                    value_209 = value_208 + 1.0
                    local_t2p_l87_b8501ed3b0_18 = value_209
                    local_t2p_l101_11840e347f_209 = 100.0
                    local_t2p_l102_cfdbf1cea5_210 = 0.0
                    while True:
                        value_212 = local_t2p_l85_d19e62c43f_8
                        value_213 = local_t2p_l87_b8501ed3b0_18
                        value_214 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_212, value_213, 1.0, True)
                        value_215 = value_214 >= 0.0
                        value_216 = value_215
                        if not value_216:
                            break
                        try:
                            value_217 = local_t2p_l100_b145b592de_175
                            value_218 = local_t2p_l85_d19e62c43f_8
                            value_219 = local_t2p_l87_b8501ed3b0_18
                            value_220 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_218, value_219, 1.0, True)
                            value_221 = local_t2p_l101_11840e347f_209
                            value_222 = value_220 * value_221
                            value_223 = value_217 + value_222
                            local_t2p_l100_b145b592de_175 = value_223
                            value_224 = local_t2p_l102_cfdbf1cea5_210
                            value_225 = value_224 < 2.0
                            if value_225:
                                value_227 = local_t2p_l101_11840e347f_209
                                if 10.0 == 0.0:
                                    value_228 = float('nan') if value_227 == 0.0 or math.isnan(value_227) else math.copysign(float('inf'), value_227 * math.copysign(1.0, 10.0))
                                else:
                                    value_228 = value_227 / 10.0
                                value_226 = value_228
                            else:
                                value_226 = 0.0
                            local_t2p_l101_11840e347f_209 = value_226
                            value_229 = local_t2p_l102_cfdbf1cea5_210
                            value_230 = value_229 + 1.0
                            local_t2p_l102_cfdbf1cea5_210 = value_230
                            value_231 = local_t2p_l87_b8501ed3b0_18
                            value_232 = value_231 + 1.0
                            local_t2p_l87_b8501ed3b0_18 = value_232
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
                    value_233 = local_t2p_l102_cfdbf1cea5_210
                    value_234 = value_233 == 0.0
                    if value_234:
                        value_235 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                        return value_235
                    else:
                        pass
                else:
                    pass
            else:
                pass
            value_236 = local_t2p_l87_b8501ed3b0_18
            value_237 = local_t2p_l86_e42fdd540d_14
            value_238 = value_236 >= value_237
            if value_238:
                value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date parsing of a local date-time needs local timezone conversion", True)
                if 0.0 == 0.0:
                    value_240 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_240 = 0.0 / 0.0
                return value_240
            else:
                pass
            value_241 = local_t2p_l85_d19e62c43f_8
            if value_241 is None:
                raise PortableFault(1, None)
            value_242 = value_241._value if not value_241._state else value_241.get()
            value_243 = local_t2p_l87_b8501ed3b0_18
            value_244 = value_243
            if math.isnan(value_244):
                value_244 = 0
            elif math.isinf(value_244):
                value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
            else:
                value_244 = int(value_244)
            value_245 = int(value_244) & ((1 << 64) - 1)
            if value_245 < 0 or value_245 >= len(value_242.cells):
                raise PortableFault(1, None)
            value_246 = value_242.cells[value_245]
            value_246 = value_246._value if not value_246._state else value_246.get()
            value_247 = value_246 == 90.0
            if value_247:
                value_248 = local_t2p_l87_b8501ed3b0_18
                value_249 = value_248 + 1.0
                local_t2p_l87_b8501ed3b0_18 = value_249
            else:
                value_250 = local_t2p_l85_d19e62c43f_8
                value_251 = local_t2p_l87_b8501ed3b0_18
                value_252 = value_251 + 1.0
                value_253 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_250, value_252, 2.0, True)
                local_t2p_l103_c6600a5705_253 = value_253
                value_255 = local_t2p_l85_d19e62c43f_8
                value_256 = local_t2p_l87_b8501ed3b0_18
                value_257 = value_256 + 4.0
                value_258 = fn_t2p_rt_date_ts_number_8369____d496368153(state, value_255, value_257, 2.0, True)
                local_t2p_l104_7e36effbcb_258 = value_258
                value_260 = local_t2p_l85_d19e62c43f_8
                if value_260 is None:
                    raise PortableFault(1, None)
                value_261 = value_260._value if not value_260._state else value_260.get()
                value_262 = local_t2p_l87_b8501ed3b0_18
                value_263 = value_262
                if math.isnan(value_263):
                    value_263 = 0
                elif math.isinf(value_263):
                    value_263 = ((1 << 64) - 1) if value_263 > 0 else 0
                else:
                    value_263 = int(value_263)
                value_264 = int(value_263) & ((1 << 64) - 1)
                if value_264 < 0 or value_264 >= len(value_261.cells):
                    raise PortableFault(1, None)
                value_265 = value_261.cells[value_264]
                value_265 = value_265._value if not value_265._state else value_265.get()
                value_266 = value_265 != 43.0
                value_267 = value_266
                if value_266:
                    value_268 = local_t2p_l85_d19e62c43f_8
                    if value_268 is None:
                        raise PortableFault(1, None)
                    value_269 = value_268._value if not value_268._state else value_268.get()
                    value_270 = local_t2p_l87_b8501ed3b0_18
                    value_271 = value_270
                    if math.isnan(value_271):
                        value_271 = 0
                    elif math.isinf(value_271):
                        value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                    else:
                        value_271 = int(value_271)
                    value_272 = int(value_271) & ((1 << 64) - 1)
                    if value_272 < 0 or value_272 >= len(value_269.cells):
                        raise PortableFault(1, None)
                    value_273 = value_269.cells[value_272]
                    value_273 = value_273._value if not value_273._state else value_273.get()
                    value_274 = value_273 != 45.0
                    value_267 = value_274
                value_275 = value_267
                if not value_267:
                    value_276 = local_t2p_l103_c6600a5705_253
                    value_277 = value_276 < 0.0
                    value_275 = value_277
                value_278 = value_275
                if not value_275:
                    value_279 = local_t2p_l104_7e36effbcb_258
                    value_280 = value_279 < 0.0
                    value_278 = value_280
                value_281 = value_278
                if not value_278:
                    value_282 = local_t2p_l85_d19e62c43f_8
                    if value_282 is None:
                        raise PortableFault(1, None)
                    value_283 = value_282._value if not value_282._state else value_282.get()
                    value_284 = local_t2p_l87_b8501ed3b0_18
                    value_285 = value_284 + 3.0
                    value_286 = value_285
                    if math.isnan(value_286):
                        value_286 = 0
                    elif math.isinf(value_286):
                        value_286 = ((1 << 64) - 1) if value_286 > 0 else 0
                    else:
                        value_286 = int(value_286)
                    value_287 = int(value_286) & ((1 << 64) - 1)
                    if value_287 < 0 or value_287 >= len(value_283.cells):
                        raise PortableFault(1, None)
                    value_288 = value_283.cells[value_287]
                    value_288 = value_288._value if not value_288._state else value_288.get()
                    value_289 = value_288 != 58.0
                    value_281 = value_289
                if value_281:
                    value_290 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                    return value_290
                else:
                    pass
                value_291 = local_t2p_l85_d19e62c43f_8
                if value_291 is None:
                    raise PortableFault(1, None)
                value_292 = value_291._value if not value_291._state else value_291.get()
                value_293 = local_t2p_l87_b8501ed3b0_18
                value_294 = value_293
                if math.isnan(value_294):
                    value_294 = 0
                elif math.isinf(value_294):
                    value_294 = ((1 << 64) - 1) if value_294 > 0 else 0
                else:
                    value_294 = int(value_294)
                value_295 = int(value_294) & ((1 << 64) - 1)
                if value_295 < 0 or value_295 >= len(value_292.cells):
                    raise PortableFault(1, None)
                value_296 = value_292.cells[value_295]
                value_296 = value_296._value if not value_296._state else value_296.get()
                value_297 = value_296 == 45.0
                if value_297:
                    value_299 = -(1.0)
                    value_298 = value_299
                else:
                    value_298 = 1.0
                value_300 = local_t2p_l103_c6600a5705_253
                value_301 = value_300 * 60.0
                value_302 = local_t2p_l104_7e36effbcb_258
                value_303 = value_301 + value_302
                value_304 = value_298 * value_303
                value_305 = value_304 * 60000.0
                local_t2p_l95_83189293b8_107 = value_305
                value_306 = local_t2p_l103_c6600a5705_253
                value_307 = value_306 > 23.0
                value_308 = value_307
                if not value_307:
                    value_309 = local_t2p_l104_7e36effbcb_258
                    value_310 = value_309 > 59.0
                    value_308 = value_310
                if value_308:
                    local_t2p_l96_15cb31a92e_135 = False
                else:
                    pass
                value_311 = local_t2p_l87_b8501ed3b0_18
                value_312 = value_311 + 6.0
                local_t2p_l87_b8501ed3b0_18 = value_312
            value_313 = local_t2p_l87_b8501ed3b0_18
            value_314 = local_t2p_l86_e42fdd540d_14
            value_315 = value_313 != value_314
            if value_315:
                value_316 = fn_t2p_rt_date_ts_outsideIso_8650____0b6489e183(state)
                return value_316
            else:
                pass
            value_317 = local_t2p_l97_710aa6b62f_151
            value_318 = value_317 > 24.0
            value_319 = value_318
            if not value_318:
                value_320 = local_t2p_l98_fb80d8a83a_156
                value_321 = value_320 > 59.0
                value_319 = value_321
            value_322 = value_319
            if not value_319:
                value_323 = local_t2p_l99_92f082e013_174
                value_324 = value_323 > 59.0
                value_322 = value_324
            value_325 = value_322
            if not value_322:
                value_326 = local_t2p_l97_710aa6b62f_151
                value_327 = value_326 == 24.0
                value_328 = value_327
                if value_327:
                    value_329 = local_t2p_l98_fb80d8a83a_156
                    value_330 = value_329 != 0.0
                    value_331 = value_330
                    if not value_330:
                        value_332 = local_t2p_l99_92f082e013_174
                        value_333 = value_332 != 0.0
                        value_331 = value_333
                    value_334 = value_331
                    if not value_331:
                        value_335 = local_t2p_l100_b145b592de_175
                        value_336 = value_335 != 0.0
                        value_334 = value_336
                    value_328 = value_334
                value_325 = value_328
            if value_325:
                local_t2p_l96_15cb31a92e_135 = False
            else:
                pass
            value_337 = local_t2p_l97_710aa6b62f_151
            value_338 = local_t2p_l98_fb80d8a83a_156
            value_339 = local_t2p_l99_92f082e013_174
            value_340 = local_t2p_l100_b145b592de_175
            value_341 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_337, value_338, value_339, value_340, True)
            local_t2p_l94_457d2acd90_106 = value_341
        else:
            pass
        value_342 = local_t2p_l96_15cb31a92e_135
        if value_342:
            value_344 = local_t2p_l88_53a4f681e3_19
            value_345 = local_t2p_l90_7eadb0def4_46
            value_346 = value_344 * value_345
            value_347 = local_t2p_l92_887e886a3b_65
            if value_347 is None:
                raise PortableFault(1, None)
            value_348 = value_347._value if not value_347._state else value_347.get()
            value_349 = 0.0
            if math.isnan(value_349):
                value_349 = 0
            elif math.isinf(value_349):
                value_349 = ((1 << 64) - 1) if value_349 > 0 else 0
            else:
                value_349 = int(value_349)
            value_350 = int(value_349) & ((1 << 64) - 1)
            if value_350 < 0 or value_350 >= len(value_348.cells):
                raise PortableFault(1, None)
            value_351 = value_348.cells[value_350]
            value_351 = value_351._value if not value_351._state else value_351.get()
            value_352 = value_351 - 1.0
            value_353 = local_t2p_l92_887e886a3b_65
            if value_353 is None:
                raise PortableFault(1, None)
            value_354 = value_353._value if not value_353._state else value_353.get()
            value_355 = 1.0
            if math.isnan(value_355):
                value_355 = 0
            elif math.isinf(value_355):
                value_355 = ((1 << 64) - 1) if value_355 > 0 else 0
            else:
                value_355 = int(value_355)
            value_356 = int(value_355) & ((1 << 64) - 1)
            if value_356 < 0 or value_356 >= len(value_354.cells):
                raise PortableFault(1, None)
            value_357 = value_354.cells[value_356]
            value_357 = value_357._value if not value_357._state else value_357.get()
            value_358 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, value_346, value_352, value_357, True)
            value_359 = value_358 * 86400000.0
            value_360 = local_t2p_l94_457d2acd90_106
            value_361 = value_359 + value_360
            value_362 = local_t2p_l95_83189293b8_107
            value_363 = value_361 - value_362
            value_364 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_363, True)
            value_343 = value_364
        else:
            if 0.0 == 0.0:
                value_365 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_365 = 0.0 / 0.0
            value_343 = value_365
        return value_343
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7 = False
def fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7"
    if not _by_value:
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
    global _linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7 = True
    try:
        value_3 = local_t2p_l106_ce297db04e_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4, True)
        value_6 = fn_t2p_rt_date_ts_parse_9105____047421f359(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87 = False
def fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87(state, local_t2p_l107_4e12ac27c8_0, local_t2p_l108_d9cd7b3475_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_1 = local_t2p_l108_d9cd7b3475_1._value if not local_t2p_l108_d9cd7b3475_1._state else local_t2p_l108_d9cd7b3475_1.get()
    global _linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87, unit_192377749bcf, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87 = True
    try:
        if 0.0 == 0.0:
            value_3 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_3 = 0.0 / 0.0
        value_4 = _Cell(value_3)
        value_5 = _Cell(0.0)
        value_6 = _Cell(1.0)
        value_7 = _Cell(0.0)
        value_8 = _Cell(0.0)
        value_9 = _Cell(0.0)
        value_10 = _Cell(0.0)
        value_11 = _Vector([value_4, value_5, value_6, value_7, value_8, value_9, value_10], 7)
        local_t2p_l109_9cb708f1bd_11 = _Cell(value_11)
        value_13 = local_t2p_l109_9cb708f1bd_11
        value_14 = value_13
        local_t2p_l110_ea352cdc7a_14 = value_14
        local_t2p_l111_90fcc95819_15 = 0.0
        while True:
            value_17 = local_t2p_l111_90fcc95819_15
            value_18 = local_t2p_l110_ea352cdc7a_14
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l111_90fcc95819_15
                value_26 = local_t2p_l108_d9cd7b3475_1
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = value_25 < value_30
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l111_90fcc95819_15
                    value_34 = value_33 == 0.0
                    value_32 = value_34
                if value_32:
                    value_35 = None
                    try:
                        value_37 = local_t2p_l110_ea352cdc7a_14
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_36 = value_38
                    except PortableFault as value_39:
                        value_35 = value_39
                        value_36 = None
                    value_40 = local_t2p_l111_90fcc95819_15
                    value_41 = value_40
                    if math.isnan(value_41):
                        value_41 = 0
                    elif math.isinf(value_41):
                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                    else:
                        value_41 = int(value_41)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    value_43 = local_t2p_l108_d9cd7b3475_1
                    value_44 = local_t2p_l111_90fcc95819_15
                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_43, value_44, True)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_45, True)
                    if value_35 is not None:
                        raise value_35
                    if value_42 < 0 or value_42 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_36.cells[value_42].value = value_46
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l111_90fcc95819_15
                value_48 = value_47 + 1.0
                local_t2p_l111_90fcc95819_15 = value_48
            except _Continue:
                continue
            except _Break:
                break
        value_49 = local_t2p_l110_ea352cdc7a_14
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = 0.0
        if math.isnan(value_51):
            value_51 = 0
        elif math.isinf(value_51):
            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
        else:
            value_51 = int(value_51)
        value_52 = int(value_51) & ((1 << 64) - 1)
        if value_52 < 0 or value_52 >= len(value_50.cells):
            raise PortableFault(1, None)
        value_53 = value_50.cells[value_52]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_53, True)
        local_t2p_l112_d2555c70f0_54 = value_54
        value_56 = local_t2p_l112_d2555c70f0_54
        value_57 = value_56 >= 0.0
        value_58 = value_57
        if value_57:
            value_59 = local_t2p_l112_d2555c70f0_54
            value_60 = value_59 <= 99.0
            value_58 = value_60
        if value_58:
            value_62 = local_t2p_l112_d2555c70f0_54
            value_63 = 1900.0 + value_62
            value_61 = value_63
        else:
            value_64 = local_t2p_l110_ea352cdc7a_14
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_66 = 0.0
            if math.isnan(value_66):
                value_66 = 0
            elif math.isinf(value_66):
                value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
            else:
                value_66 = int(value_66)
            value_67 = int(value_66) & ((1 << 64) - 1)
            if value_67 < 0 or value_67 >= len(value_65.cells):
                raise PortableFault(1, None)
            value_68 = value_65.cells[value_67]
            value_68 = value_68._value if not value_68._state else value_68.get()
            value_61 = value_68
        value_69 = local_t2p_l110_ea352cdc7a_14
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = 1.0
        if math.isnan(value_71):
            value_71 = 0
        elif math.isinf(value_71):
            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
        else:
            value_71 = int(value_71)
        value_72 = int(value_71) & ((1 << 64) - 1)
        if value_72 < 0 or value_72 >= len(value_70.cells):
            raise PortableFault(1, None)
        value_73 = value_70.cells[value_72]
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = local_t2p_l110_ea352cdc7a_14
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = 2.0
        if math.isnan(value_76):
            value_76 = 0
        elif math.isinf(value_76):
            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
        else:
            value_76 = int(value_76)
        value_77 = int(value_76) & ((1 << 64) - 1)
        if value_77 < 0 or value_77 >= len(value_75.cells):
            raise PortableFault(1, None)
        value_78 = value_75.cells[value_77]
        value_78 = value_78._value if not value_78._state else value_78.get()
        value_79 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, value_61, value_73, value_78, True)
        local_t2p_l113_2af19f2002_79 = value_79
        value_81 = local_t2p_l113_2af19f2002_79
        value_82 = value_81 * 86400000.0
        value_83 = local_t2p_l110_ea352cdc7a_14
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = 3.0
        if math.isnan(value_85):
            value_85 = 0
        elif math.isinf(value_85):
            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
        else:
            value_85 = int(value_85)
        value_86 = int(value_85) & ((1 << 64) - 1)
        if value_86 < 0 or value_86 >= len(value_84.cells):
            raise PortableFault(1, None)
        value_87 = value_84.cells[value_86]
        value_87 = value_87._value if not value_87._state else value_87.get()
        value_88 = local_t2p_l110_ea352cdc7a_14
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = 4.0
        if math.isnan(value_90):
            value_90 = 0
        elif math.isinf(value_90):
            value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
        else:
            value_90 = int(value_90)
        value_91 = int(value_90) & ((1 << 64) - 1)
        if value_91 < 0 or value_91 >= len(value_89.cells):
            raise PortableFault(1, None)
        value_92 = value_89.cells[value_91]
        value_92 = value_92._value if not value_92._state else value_92.get()
        value_93 = local_t2p_l110_ea352cdc7a_14
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = 5.0
        if math.isnan(value_95):
            value_95 = 0
        elif math.isinf(value_95):
            value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
        else:
            value_95 = int(value_95)
        value_96 = int(value_95) & ((1 << 64) - 1)
        if value_96 < 0 or value_96 >= len(value_94.cells):
            raise PortableFault(1, None)
        value_97 = value_94.cells[value_96]
        value_97 = value_97._value if not value_97._state else value_97.get()
        value_98 = local_t2p_l110_ea352cdc7a_14
        if value_98 is None:
            raise PortableFault(1, None)
        value_99 = value_98._value if not value_98._state else value_98.get()
        value_100 = 6.0
        if math.isnan(value_100):
            value_100 = 0
        elif math.isinf(value_100):
            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
        else:
            value_100 = int(value_100)
        value_101 = int(value_100) & ((1 << 64) - 1)
        if value_101 < 0 or value_101 >= len(value_99.cells):
            raise PortableFault(1, None)
        value_102 = value_99.cells[value_101]
        value_102 = value_102._value if not value_102._state else value_102.get()
        value_103 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, value_87, value_92, value_97, value_102, True)
        value_104 = value_82 + value_103
        value_105 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_104, True)
        value_106 = value_105
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_106,))
        return value_107
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8 = False
def fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1):
    "Generated function: fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8"
    global _linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date function calls need the native current-time string profile", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4 = False
def fn_t2p_rt_date_ts_constructDate_12132____549a090af4(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_constructDate_12132____549a090af4"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
    global _linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4, unit_302496467c1c, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e9780ac52faa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import date_math_cf94dca1ac as unit_e9780ac52faa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_date_ts_constructDate_12132____549a090af4 = True
    try:
        value_3 = local_t2p_l117_eddef7ff3e_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 1.0
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date component construction needs local timezone conversion", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l117_eddef7ff3e_1
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        local_t2p_l118_0f6ac37989_11 = value_11
        if 0.0 == 0.0:
            value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
        else:
            value_13 = 0.0 / 0.0
        local_t2p_l119_ee62bc8e3f_13 = value_13
        value_15 = local_t2p_l117_eddef7ff3e_1
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 == 0.0
        if value_20:
            value_21 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b(state)
            value_22 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_21, True)
            local_t2p_l119_ee62bc8e3f_13 = value_22
        else:
            value_23 = local_t2p_l118_0f6ac37989_11
            value_24 = value_23.tag
            value_25 = value_24 == 7
            value_26 = value_25
            if value_25:
                value_27 = local_t2p_l118_0f6ac37989_11
                if value_27.tag != 7:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[6].get() if value_29._addressed & (1 << 6) else value_29._fields[6])
                value_31 = _storage._read_tag_f170232bf178d6(value_30, None)
                value_32 = value_31 == 2
                value_26 = value_32
            if value_26:
                value_33 = local_t2p_l118_0f6ac37989_11
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                value_37 = _storage._copy_f170232bf178d6(value_36, False)
                local_t2p_l120_83e9545801_37 = value_37
                value_39 = local_t2p_l120_83e9545801_37
                value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
                value_41 = value_40 == 2
                if value_41:
                    value_42 = local_t2p_l120_83e9545801_37
                    if value_42.tag != 2:
                        raise PortableFault(1, None)
                    value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                    local_t2p_l119_ee62bc8e3f_13 = value_45
                else:
                    pass
            else:
                value_46 = local_t2p_l118_0f6ac37989_11
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_46, "default", True)
                local_t2p_l121_e79894b9e9_47 = value_47
                value_49 = local_t2p_l121_e79894b9e9_47
                value_50 = value_49.tag
                value_51 = value_50 == 4
                if value_51:
                    value_53 = local_t2p_l121_e79894b9e9_47
                    if value_53.tag != 4:
                        raise PortableFault(1, None)
                    value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
                    value_55 = fn_t2p_rt_date_ts_parse_9105____047421f359(state, value_54, True)
                    value_52 = value_55
                else:
                    value_56 = local_t2p_l121_e79894b9e9_47
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_56, True)
                    value_58 = unit_e9780ac52faa.fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, value_57, True)
                    value_52 = value_58
                local_t2p_l119_ee62bc8e3f_13 = value_52
        value_59 = local_t2p_l116_1b5eaeac14_0
        value_60 = fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070(state)
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "prototype", True)
        value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8(state, value_59, value_61, True)
        local_t2p_l122_6062ad4e09_62 = value_62
        value_64 = local_t2p_l122_6062ad4e09_62
        value_65 = value_64.tag
        value_66 = value_65 != 7
        if value_66:
            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Date constructor lost its receiver", True)
            return value_67
        else:
            pass
        value_68 = None
        try:
            value_70 = local_t2p_l122_6062ad4e09_62
            if value_70.tag != 7:
                raise PortableFault(1, None)
            value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_69 = value_72
        except PortableFault as value_73:
            value_68 = value_73
            value_69 = None
        value_74 = local_t2p_l119_ee62bc8e3f_13
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDateState_9350____f725904481(value_74)
        local_t2p_l123_b768544202_75 = _Cell(value_75)
        value_77 = local_t2p_l123_b768544202_75
        value_78 = value_77
        value_79 = value_78
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(2, (value_79,))
        if value_68 is not None:
            raise value_68
        value_69._cell(6).value = _storage._store_f170232bf178d6(value_69._cell(6).value, value_80)
        value_81 = local_t2p_l122_6062ad4e09_62
        return value_81
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c = False
def fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, local_t2p_l127_ca7e0756c7_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_date_ts_install_13012____8f7bb0b43c"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
        local_t2p_l126_a538c967b7_2 = local_t2p_l126_a538c967b7_2._value if not local_t2p_l126_a538c967b7_2._state else local_t2p_l126_a538c967b7_2.get()
        local_t2p_l127_ca7e0756c7_3 = local_t2p_l127_ca7e0756c7_3._value if not local_t2p_l127_ca7e0756c7_3._state else local_t2p_l127_ca7e0756c7_3.get()
    global _linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_date_ts_install_13012____8f7bb0b43c = True
    try:
        value_5 = local_t2p_l124_90f030d837_0
        value_6 = local_t2p_l125_dfc203f750_1
        value_7 = local_t2p_l125_dfc203f750_1
        value_8 = local_t2p_l126_a538c967b7_2
        value_9 = local_t2p_l127_ca7e0756c7_3
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_7, value_8, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_5, value_6, value_10, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070 = False
def fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070(state):
    "Generated function: fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070"
    global _linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_date_ts_jsDateGlobal_13240____4070d58070 = True
    try:
        value_1 = state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        def value_5():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8, invoke, clone, state._function_code(fn_t2p_rt_date_ts_callDate_11980____ceb93b69b8), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_constructDate_12132____549a090af4(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_date_ts_constructDate_12132____549a090af4, invoke, clone, state._function_code(fn_t2p_rt_date_ts_constructDate_12132____549a090af4), (state, ))
        value_8 = value_7()
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6(state, "Date", 7.0, value_6, value_8, True)
        local_t2p_l128_3a025aedb1_9 = value_9
        value_11 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_12, value_13, True)
        local_t2p_l129_56603719a4_14 = value_14
        value_16 = local_t2p_l128_3a025aedb1_9
        state.global_t2p_rt_date_ts_constructorCache_1096____86bc13c7b7.value = value_16
        value_17 = local_t2p_l129_56603719a4_14
        value_18 = local_t2p_l128_3a025aedb1_9
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, "constructor", value_18, False, True, True, True)
        value_20 = local_t2p_l129_56603719a4_14
        def value_21():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_21()
            return _Function(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, invoke, clone, state._function_code(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9), (state, ))
        value_22 = value_21()
        value_23 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_20, "valueOf", 0.0, value_22, True)
        value_24 = local_t2p_l129_56603719a4_14
        def value_25():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_25()
            return _Function(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9, invoke, clone, state._function_code(fn_t2p_rt_date_ts_valueOf_1496____ae0840ceb9), (state, ))
        value_26 = value_25()
        value_27 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_24, "getTime", 0.0, value_26, True)
        value_28 = local_t2p_l129_56603719a4_14
        def value_29():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_29()
            return _Function(fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_setTime_1611____5acce6bd6a), (state, ))
        value_30 = value_29()
        value_31 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_28, "setTime", 1.0, value_30, True)
        value_32 = [_Cell(item) for item in ("Hours", "Minutes", "Seconds", "Milliseconds",)]
        value_33 = _Vector(value_32, 4)
        local_t2p_l130_57da4bd172_33 = _Cell(value_33)
        value_35 = local_t2p_l130_57da4bd172_33
        value_36 = value_35
        local_t2p_l131_8161343142_36 = value_36
        local_t2p_l132_5f21fb8a24_37 = 0.0
        while True:
            value_39 = local_t2p_l132_5f21fb8a24_37
            value_40 = local_t2p_l131_8161343142_36
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = float(value_43)
            value_45 = value_39 < value_44
            value_46 = value_45
            if not value_46:
                break
            try:
                value_47 = local_t2p_l132_5f21fb8a24_37
                local_t2p_l133_93c8fd8dd5_47 = value_47
                value_49 = local_t2p_l129_56603719a4_14
                value_50 = local_t2p_l131_8161343142_36
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = local_t2p_l133_93c8fd8dd5_47
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_54 < 0 or value_54 >= len(value_51.cells):
                    raise PortableFault(1, None)
                value_55 = value_51.cells[value_54]
                value_55 = value_55._value if not value_55._state else value_55.get()
                value_56 = "set" + value_55
                value_57 = local_t2p_l133_93c8fd8dd5_47
                value_58 = 4.0 - value_57
                value_59 = local_t2p_l133_93c8fd8dd5_47
                value_60 = _Cell(value_59)
                def value_61(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_62 = capture0._value if not capture0._state else capture0.get()
                        value_63 = _Cell(value_62)
                        return value_61(value_63)
                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136), (state, capture0,))
                value_64 = value_61(value_60)
                value_65 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_49, value_56, value_58, value_64, True)
                value_66 = local_t2p_l129_56603719a4_14
                value_67 = local_t2p_l131_8161343142_36
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = local_t2p_l133_93c8fd8dd5_47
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
                value_73 = "setUTC" + value_72
                value_74 = local_t2p_l133_93c8fd8dd5_47
                value_75 = 4.0 - value_74
                value_76 = local_t2p_l133_93c8fd8dd5_47
                value_77 = _Cell(value_76)
                def value_78(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_79 = capture0._value if not capture0._state else capture0.get()
                        value_80 = _Cell(value_79)
                        return value_78(value_80)
                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938), (state, capture0,))
                value_81 = value_78(value_77)
                value_82 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_66, value_73, value_75, value_81, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_83 = local_t2p_l132_5f21fb8a24_37
                value_84 = value_83 + 1.0
                local_t2p_l132_5f21fb8a24_37 = value_84
            except _Continue:
                continue
            except _Break:
                break
        value_85 = local_t2p_l129_56603719a4_14
        def value_86():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_86()
            return _Function(fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4, invoke, clone, state._function_code(fn_t2p_rt_date_ts_timezoneOffset_3748____91fa603fd4), (state, ))
        value_87 = value_86()
        value_88 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_85, "getTimezoneOffset", 0.0, value_87, True)
        value_89 = local_t2p_l129_56603719a4_14
        def value_90():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_iso_4646____154834105b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_90()
            return _Function(fn_t2p_rt_date_ts_iso_4646____154834105b, invoke, clone, state._function_code(fn_t2p_rt_date_ts_iso_4646____154834105b), (state, ))
        value_91 = value_90()
        value_92 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_89, "toISOString", 0.0, value_91, True)
        value_93 = local_t2p_l129_56603719a4_14
        def value_94():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_utc_5381____f7124880e6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_94()
            return _Function(fn_t2p_rt_date_ts_utc_5381____f7124880e6, invoke, clone, state._function_code(fn_t2p_rt_date_ts_utc_5381____f7124880e6), (state, ))
        value_95 = value_94()
        value_96 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_93, "toUTCString", 0.0, value_95, True)
        value_97 = local_t2p_l129_56603719a4_14
        value_98 = local_t2p_l129_56603719a4_14
        value_99 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_98, True)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, "toUTCString", True)
        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_97, "toGMTString", value_100, False, True, True, True)
        value_102 = local_t2p_l129_56603719a4_14
        def value_103():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_103()
            return _Function(fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88, invoke, clone, state._function_code(fn_t2p_rt_date_ts_localeDate_6143____e4f128ce88), (state, ))
        value_104 = value_103()
        value_105 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_102, "toLocaleDateString", 0.0, value_104, True)
        value_106 = local_t2p_l129_56603719a4_14
        def value_107():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_toJSON_7128____251db4eb76(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_107()
            return _Function(fn_t2p_rt_date_ts_toJSON_7128____251db4eb76, invoke, clone, state._function_code(fn_t2p_rt_date_ts_toJSON_7128____251db4eb76), (state, ))
        value_108 = value_107()
        value_109 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_106, "toJSON", 1.0, value_108, True)
        value_110 = [_Cell(item) for item in ("getUTCFullYear", "getUTCMonth", "getUTCDate", "getUTCDay", "getUTCHours", "getUTCMinutes", "getUTCSeconds", "getUTCMilliseconds",)]
        value_111 = _Vector(value_110, 8)
        local_t2p_l134_a802cd0be7_111 = _Cell(value_111)
        value_113 = local_t2p_l134_a802cd0be7_111
        value_114 = value_113
        local_t2p_l135_096085a258_114 = value_114
        local_t2p_l136_ae846fa7aa_115 = 0.0
        while True:
            value_117 = local_t2p_l136_ae846fa7aa_115
            value_118 = local_t2p_l135_096085a258_114
            if value_118 is None:
                raise PortableFault(1, None)
            value_119 = value_118._value if not value_118._state else value_118.get()
            value_120 = len(value_119.cells)
            value_121 = int(value_120) & ((1 << 64) - 1)
            value_122 = float(value_121)
            value_123 = value_117 < value_122
            value_124 = value_123
            if not value_124:
                break
            try:
                value_125 = local_t2p_l136_ae846fa7aa_115
                local_t2p_l137_81d478ef98_125 = value_125
                value_127 = local_t2p_l129_56603719a4_14
                value_128 = local_t2p_l135_096085a258_114
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = local_t2p_l136_ae846fa7aa_115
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
                value_134 = local_t2p_l137_81d478ef98_125
                value_135 = _Cell(value_134)
                def value_136(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_137 = capture0._value if not capture0._state else capture0.get()
                        value_138 = _Cell(value_137)
                        return value_136(value_138)
                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a), (state, capture0,))
                value_139 = value_136(value_135)
                value_140 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_127, value_133, 0.0, value_139, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_141 = local_t2p_l136_ae846fa7aa_115
                value_142 = value_141 + 1.0
                local_t2p_l136_ae846fa7aa_115 = value_142
            except _Continue:
                continue
            except _Break:
                break
        value_143 = [_Cell(item) for item in ("getFullYear", "getMonth", "getDate", "getDay", "getHours", "getMinutes", "getSeconds", "getMilliseconds",)]
        value_144 = _Vector(value_143, 8)
        local_t2p_l138_ca7e7b6362_144 = _Cell(value_144)
        value_146 = local_t2p_l138_ca7e7b6362_144
        value_147 = value_146
        local_t2p_l139_5521bc3a57_147 = value_147
        local_t2p_l140_e536a2cffc_148 = 0.0
        while True:
            value_150 = local_t2p_l140_e536a2cffc_148
            value_151 = local_t2p_l139_5521bc3a57_147
            if value_151 is None:
                raise PortableFault(1, None)
            value_152 = value_151._value if not value_151._state else value_151.get()
            value_153 = len(value_152.cells)
            value_154 = int(value_153) & ((1 << 64) - 1)
            value_155 = float(value_154)
            value_156 = value_150 < value_155
            value_157 = value_156
            if not value_157:
                break
            try:
                value_158 = local_t2p_l140_e536a2cffc_148
                local_t2p_l141_870182163f_158 = value_158
                value_160 = local_t2p_l129_56603719a4_14
                value_161 = local_t2p_l139_5521bc3a57_147
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = local_t2p_l140_e536a2cffc_148
                value_164 = value_163
                if math.isnan(value_164):
                    value_164 = 0
                elif math.isinf(value_164):
                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                else:
                    value_164 = int(value_164)
                value_165 = int(value_164) & ((1 << 64) - 1)
                if value_165 < 0 or value_165 >= len(value_162.cells):
                    raise PortableFault(1, None)
                value_166 = value_162.cells[value_165]
                value_166 = value_166._value if not value_166._state else value_166.get()
                value_167 = local_t2p_l141_870182163f_158
                value_168 = _Cell(value_167)
                def value_169(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_170 = capture0._value if not capture0._state else capture0.get()
                        value_171 = _Cell(value_170)
                        return value_169(value_171)
                    return _Function(fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252), (state, capture0,))
                value_172 = value_169(value_168)
                value_173 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_160, value_166, 0.0, value_172, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_174 = local_t2p_l140_e536a2cffc_148
                value_175 = value_174 + 1.0
                local_t2p_l140_e536a2cffc_148 = value_175
            except _Continue:
                continue
            except _Break:
                break
        value_176 = local_t2p_l129_56603719a4_14
        value_177 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        def value_178():
            def invoke(argument0, argument1):
                return fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_178()
            return _Function(fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a, invoke, clone, state._function_code(fn_t2p_rt_date_ts_toPrimitive_7689____4ad46d6a7a), (state, ))
        value_179 = value_178()
        value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.toPrimitive]", 1.0, value_179, True)
        value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_176, value_177, value_180, False, False, True, True)
        value_182 = local_t2p_l129_56603719a4_14
        value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_182, "Date.prototype", True)
        value_184 = local_t2p_l128_3a025aedb1_9
        value_185 = value_184.tag
        value_186 = value_185 == 7
        if value_186:
            value_187 = local_t2p_l128_3a025aedb1_9
            if value_187.tag != 7:
                raise PortableFault(1, None)
            value_188 = (value_187._payload[0] if type(value_187._payload) is tuple else value_187._payload[0].get())
            value_189 = local_t2p_l129_56603719a4_14
            value_190 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_189, True)
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_188, "prototype", value_190, False, False, False, True)
            value_192 = local_t2p_l128_3a025aedb1_9
            if value_192.tag != 7:
                raise PortableFault(1, None)
            value_193 = (value_192._payload[0] if type(value_192._payload) is tuple else value_192._payload[0].get())
            def value_194():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_194()
                return _Function(fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5, invoke, clone, state._function_code(fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5), (state, ))
            value_195 = value_194()
            value_196 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_193, "now", 0.0, value_195, True)
            value_197 = local_t2p_l128_3a025aedb1_9
            if value_197.tag != 7:
                raise PortableFault(1, None)
            value_198 = (value_197._payload[0] if type(value_197._payload) is tuple else value_197._payload[0].get())
            def value_199():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_199()
                return _Function(fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7, invoke, clone, state._function_code(fn_t2p_rt_date_ts_dateParse_11331____97beff6fc7), (state, ))
            value_200 = value_199()
            value_201 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_198, "parse", 1.0, value_200, True)
            value_202 = local_t2p_l128_3a025aedb1_9
            if value_202.tag != 7:
                raise PortableFault(1, None)
            value_203 = (value_202._payload[0] if type(value_202._payload) is tuple else value_202._payload[0].get())
            def value_204():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_204()
                return _Function(fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87, invoke, clone, state._function_code(fn_t2p_rt_date_ts_dateUtc_11512____7a63ea6a87), (state, ))
            value_205 = value_204()
            value_206 = fn_t2p_rt_date_ts_install_13012____8f7bb0b43c(state, value_203, "UTC", 7.0, value_205, True)
            value_207 = local_t2p_l128_3a025aedb1_9
            if value_207.tag != 7:
                raise PortableFault(1, None)
            value_208 = (value_207._payload[0] if type(value_207._payload) is tuple else value_207._payload[0].get())
            value_209 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_208, "Date", True)
        else:
            pass
        value_210 = local_t2p_l128_3a025aedb1_9
        return value_210
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_13970____4a0bb01136"
    if not _by_value:
        local_t2p_l142_7614050236_0 = local_t2p_l142_7614050236_0._value if not local_t2p_l142_7614050236_0._state else local_t2p_l142_7614050236_0.get()
        local_t2p_l143_6d81c35155_1 = local_t2p_l143_6d81c35155_1._value if not local_t2p_l143_6d81c35155_1._state else local_t2p_l143_6d81c35155_1.get()
        local_t2p_l144_afba9a0f90_2 = local_t2p_l144_afba9a0f90_2._value if not local_t2p_l144_afba9a0f90_2._state else local_t2p_l144_afba9a0f90_2.get()
    try:
        value_4 = local_t2p_l143_6d81c35155_1
        value_5 = local_t2p_l144_afba9a0f90_2
        value_6 = local_t2p_l142_7614050236_0
        value_7 = fn_t2p_rt_date_ts_setClock_3014____2057165acf(state, value_4, value_5, value_6, True, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_14120____2e39a32938"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
        local_t2p_l146_e0c98ecf34_1 = local_t2p_l146_e0c98ecf34_1._value if not local_t2p_l146_e0c98ecf34_1._state else local_t2p_l146_e0c98ecf34_1.get()
        local_t2p_l147_f90dc91665_2 = local_t2p_l147_f90dc91665_2._value if not local_t2p_l147_f90dc91665_2._state else local_t2p_l147_f90dc91665_2.get()
    try:
        value_4 = local_t2p_l146_e0c98ecf34_1
        value_5 = local_t2p_l147_f90dc91665_2
        value_6 = local_t2p_l145_0cd52f4c23_0
        value_7 = fn_t2p_rt_date_ts_setClock_3014____2057165acf(state, value_4, value_5, value_6, False, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_14832____fd8c7aa48a"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
    try:
        value_4 = local_t2p_l149_a3697c3e83_1
        value_5 = local_t2p_l148_6d4368a803_0
        value_6 = fn_t2p_rt_date_ts_readField_4007____518ffa331b(state, value_4, value_5, False, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1, local_t2p_l153_32630c5be0_2, _by_value=False):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_15174____06e0150252"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_0 = local_t2p_l151_9fc4f6207a_0._value if not local_t2p_l151_9fc4f6207a_0._state else local_t2p_l151_9fc4f6207a_0.get()
        local_t2p_l152_3241db987f_1 = local_t2p_l152_3241db987f_1._value if not local_t2p_l152_3241db987f_1._state else local_t2p_l152_3241db987f_1.get()
    try:
        value_4 = local_t2p_l152_3241db987f_1
        value_5 = local_t2p_l151_9fc4f6207a_0
        value_6 = local_t2p_l151_9fc4f6207a_0
        value_7 = value_6 != 7.0
        value_8 = fn_t2p_rt_date_ts_readField_4007____518ffa331b(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5 = False
def fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1):
    "Generated function: fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5"
    global _linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5, unit_302496467c1c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_t2p_static_fn_15631____9e18dba6c5 = True
    try:
        value_3 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b(state)
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082 = False
def fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082(state):
    "Generated function: fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082"
    global _linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_date_ts_constructorCache_1096___i_c58efd8082 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_date_ts_weekdays_5208___initializ_35313facf0(state):
    "Generated function: fn_t2p_rt_date_ts_weekdays_5208___initializ_35313facf0"
    try:
        value_1 = [_Cell(item) for item in ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat",)]
        value_2 = _Vector(value_1, 7)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_ts_months_5279___initializer_893c2e6ccc(state):
    "Generated function: fn_t2p_rt_date_ts_months_5279___initializer_893c2e6ccc"
    try:
        value_1 = [_Cell(item) for item in ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",)]
        value_2 = _Vector(value_1, 12)
        local_t2p_l1_135d58562b_2 = _Cell(value_2)
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value
