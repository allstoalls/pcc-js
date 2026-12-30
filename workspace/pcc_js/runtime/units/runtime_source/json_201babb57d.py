# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_json_ts_JsonState_1028____e1581794af(_RecordFields):
    "Source record: t2p_u7432705f72745f6a736f6e5f7473_s4a736f6e53746174655f31303238"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(0)

    @property
    def _slot_pos_7160f86880(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

class Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(_RecordFields):
    "Source record: t2p_u7432705f72745f6a736f6e5f7473_s4a736f6e5772697465725f3130333035"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_out_762069bc07(self):
        return self._cell(0)

    @property
    def _slot_indent_7f113a182c(self):
        return self._cell(1)

    @property
    def _slot_gap_54d5dbf012(self):
        return self._cell(2)

    @property
    def _slot_replacer_40ae9502c2(self):
        return self._cell(3)

    @property
    def _slot_keys_48a53f0774(self):
        return self._cell(4)

    @property
    def _slot_hasKeys_26b47f1f02(self):
        return self._cell(5)

    @property
    def _slot_stack_6ee08e6eb3(self):
        return self._cell(6)

    @property
    def _slot_stackKeys_3e38d43381(self):
        return self._cell(7)

def fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_json_ts_text_1101____b3b300fb7b"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    try:
        value_4 = local_t2p_l0_f2d30b3280_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l1_135d58562b_1
        value_9 = value_8
        if math.isnan(value_9):
            value_9 = 0
        elif math.isinf(value_9):
            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
        else:
            value_9 = int(value_9)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = local_t2p_l2_2f5406a576_2
        value_12 = value_11
        if math.isnan(value_12):
            value_12 = 0
        elif math.isinf(value_12):
            value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
        else:
            value_12 = int(value_12)
        value_13 = int(value_12) & ((1 << 64) - 1)
        if value_10 < 0 or value_13 < value_10 or value_13 > len(value_7.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_14 = bytearray()
        for value_15 in range(value_10, value_13):
            value_16 = value_7.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            if not (0 <= value_16 <= 65535) or int(value_16) != value_16:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_17 = int(value_16)
            value_14.append(value_17 & 255)
            value_14.append(value_17 >> 8)
        try:
            value_18 = value_14.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_isJsonSpace_1219____70ff60858c(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isJsonSpace_1219____70ff60858c"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    _leaf_result = None
    value_2 = local_t2p_l3_4724bf89c3_0
    value_3 = value_2 == 32.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l3_4724bf89c3_0
        value_6 = value_5 == 9.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l3_4724bf89c3_0
        value_9 = value_8 == 10.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l3_4724bf89c3_0
        value_12 = value_11 == 13.0
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, local_t2p_l4_683efe3e44_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
    try:
        while True:
            value_2 = local_t2p_l4_683efe3e44_0
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2._value if not value_2._state else value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            value_5 = local_t2p_l4_683efe3e44_0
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
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l4_683efe3e44_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l4_683efe3e44_0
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
                value_24 = fn_t2p_rt_json_ts_isJsonSpace_1219____70ff60858c(state, value_23, True)
                value_13 = value_24
            value_25 = value_13
            if not value_25:
                break
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l4_683efe3e44_0
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = local_t2p_l4_683efe3e44_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = value_33 + 1.0
                if value_26 is not None:
                    raise value_26
                value_27._cell(1).value = value_34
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
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_location_1515____e017b904db(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_json_ts_location_1515____e017b904db"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    try:
        local_t2p_l7_cf2c831fd4_2 = 1.0
        local_t2p_l8_73d7c64049_3 = 0.0
        local_t2p_l9_48b1474cb7_4 = 0.0
        while True:
            value_6 = local_t2p_l9_48b1474cb7_4
            value_7 = local_t2p_l6_67104717c4_1
            value_8 = value_6 < value_7
            value_9 = value_8
            if value_8:
                value_10 = local_t2p_l9_48b1474cb7_4
                value_11 = local_t2p_l5_b0cb50bf84_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_10 < value_17
                value_9 = value_18
            value_19 = value_9
            if not value_19:
                break
            try:
                value_20 = local_t2p_l5_b0cb50bf84_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l9_48b1474cb7_4
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l10_bfb1783f2d_27 = value_27
                value_29 = local_t2p_l10_bfb1783f2d_27
                value_30 = value_29 == 13.0
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l9_48b1474cb7_4
                    value_33 = value_32 + 1.0
                    value_34 = local_t2p_l6_67104717c4_1
                    value_35 = value_33 < value_34
                    value_31 = value_35
                value_36 = value_31
                if value_31:
                    value_37 = local_t2p_l5_b0cb50bf84_0
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l9_48b1474cb7_4
                    value_42 = value_41 + 1.0
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_45 = value_40.cells[value_44]
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    value_46 = value_45 == 10.0
                    value_36 = value_46
                if value_36:
                    value_47 = local_t2p_l9_48b1474cb7_4
                    value_48 = value_47 + 1.0
                    local_t2p_l9_48b1474cb7_4 = value_48
                else:
                    pass
                value_49 = local_t2p_l10_bfb1783f2d_27
                value_50 = value_49 == 13.0
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l10_bfb1783f2d_27
                    value_53 = value_52 == 10.0
                    value_51 = value_53
                if value_51:
                    value_54 = local_t2p_l7_cf2c831fd4_2
                    value_55 = value_54 + 1.0
                    local_t2p_l7_cf2c831fd4_2 = value_55
                    value_56 = local_t2p_l9_48b1474cb7_4
                    value_57 = value_56 + 1.0
                    local_t2p_l8_73d7c64049_3 = value_57
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l9_48b1474cb7_4
                value_59 = value_58 + 1.0
                local_t2p_l9_48b1474cb7_4 = value_59
            except _Continue:
                continue
            except _Break:
                break
        value_60 = local_t2p_l7_cf2c831fd4_2
        local_t2p_l11_3de17e38ad_60 = value_60
        value_62 = local_t2p_l11_3de17e38ad_60
        value_63 = value_62 == 0.0
        if value_63:
            value_64 = "0"
        else:
            value_65 = local_t2p_l11_3de17e38ad_60
            value_66 = _t2p_float_text(value_65, 64, "Decimal")
            value_64 = value_66
        value_67 = value_64
        value_68 = "(line " + value_67
        value_69 = local_t2p_l6_67104717c4_1
        value_70 = local_t2p_l8_73d7c64049_3
        value_71 = value_69 - value_70
        value_72 = value_71 + 1.0
        local_t2p_l12_ce5cecb714_72 = value_72
        value_74 = local_t2p_l12_ce5cecb714_72
        value_75 = value_74 == 0.0
        if value_75:
            value_76 = "0"
        else:
            value_77 = local_t2p_l12_ce5cecb714_72
            value_78 = _t2p_float_text(value_77, 64, "Decimal")
            value_76 = value_78
        value_79 = value_76
        value_80 = value_79 + ")"
        value_81 = " column " + value_80
        value_82 = value_68 + value_81
        return value_82
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_fail_1898____d300831b24 = False
def fn_t2p_rt_json_ts_fail_1898____d300831b24(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_fail_1898____d300831b24"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    global _linked_fn_t2p_rt_json_ts_fail_1898____d300831b24, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_json_ts_fail_1898____d300831b24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_json_ts_fail_1898____d300831b24 = True
    try:
        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
        value_3 = local_t2p_l13_7c5e0b83ce_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_failPos_2093____a878f17abf"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
        local_t2p_l16_0ee134e0ea_2 = local_t2p_l16_0ee134e0ea_2._value if not local_t2p_l16_0ee134e0ea_2._state else local_t2p_l16_0ee134e0ea_2.get()
    try:
        value_4 = local_t2p_l15_c11a0aeb31_1
        value_5 = value_4 + " in JSON at position "
        value_6 = "" + value_5
        value_7 = local_t2p_l16_0ee134e0ea_2
        local_t2p_l17_abcbcd630c_7 = value_7
        value_9 = local_t2p_l17_abcbcd630c_7
        value_10 = value_9 == 0.0
        if value_10:
            value_11 = "0"
        else:
            value_12 = local_t2p_l17_abcbcd630c_7
            value_13 = _t2p_float_text(value_12, 64, "Decimal")
            value_11 = value_13
        value_14 = value_11
        value_15 = value_14 + " "
        value_16 = local_t2p_l14_1e0578a88a_0
        value_17 = local_t2p_l16_0ee134e0ea_2
        value_18 = fn_t2p_rt_json_ts_location_1515____e017b904db(state, value_16, value_17, True)
        value_19 = value_18 + ""
        value_20 = value_15 + value_19
        value_21 = value_6 + value_20
        value_22 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_21, True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_isSpecialSource_2239____f5b718d8c1(state, local_t2p_l18_8601e4b9fd_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isSpecialSource_2239____f5b718d8c1"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    _leaf_result = None
    value_2 = local_t2p_l18_8601e4b9fd_0
    value_3 = value_2 == "undefined"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l18_8601e4b9fd_0
        value_6 = value_5 == "NaN"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l18_8601e4b9fd_0
        value_9 = value_8 == "Infinity"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l18_8601e4b9fd_0
        value_12 = value_11 == "[object Object]"
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_unexpected_2468____b67e19737d"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
        local_t2p_l21_5df930dc86_2 = local_t2p_l21_5df930dc86_2._value if not local_t2p_l21_5df930dc86_2._state else local_t2p_l21_5df930dc86_2.get()
    try:
        value_4 = local_t2p_l21_5df930dc86_2
        value_5 = value_4 == "after JSON"
        if value_5:
            value_6 = local_t2p_l20_414de710bd_1
            local_t2p_l22_ac72df1520_6 = value_6
            value_8 = local_t2p_l22_ac72df1520_6
            value_9 = value_8 == 0.0
            if value_9:
                value_10 = "0"
            else:
                value_11 = local_t2p_l22_ac72df1520_6
                value_12 = _t2p_float_text(value_11, 64, "Decimal")
                value_10 = value_12
            value_13 = value_10
            value_14 = "Unexpected non-whitespace character after JSON at position " + value_13
            value_15 = local_t2p_l19_4c1a73dcb3_0
            value_16 = local_t2p_l20_414de710bd_1
            value_17 = fn_t2p_rt_json_ts_location_1515____e017b904db(state, value_15, value_16, True)
            value_18 = value_17 + ""
            value_19 = " " + value_18
            value_20 = value_14 + value_19
            value_21 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l21_5df930dc86_2
        value_23 = value_22 != ""
        if value_23:
            value_24 = local_t2p_l19_4c1a73dcb3_0
            value_25 = local_t2p_l21_5df930dc86_2
            value_26 = local_t2p_l20_414de710bd_1
            value_27 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_24, value_25, value_26, True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l20_414de710bd_1
        value_29 = local_t2p_l19_4c1a73dcb3_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = len(value_32.cells)
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = value_28 >= value_35
        if value_36:
            value_37 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, "Unexpected end of JSON input", True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l19_4c1a73dcb3_0
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = local_t2p_l20_414de710bd_1
        value_43 = value_42
        if math.isnan(value_43):
            value_43 = 0
        elif math.isinf(value_43):
            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
        else:
            value_43 = int(value_43)
        value_44 = int(value_43) & ((1 << 64) - 1)
        if value_44 < 0 or value_44 >= len(value_41.cells):
            raise PortableFault(1, None)
        value_45 = value_41.cells[value_44]
        value_45 = value_45._value if not value_45._state else value_45.get()
        local_t2p_l23_70c7383ef8_45 = value_45
        value_47 = local_t2p_l23_70c7383ef8_45
        value_48 = value_47 == 34.0
        if value_48:
            value_49 = local_t2p_l19_4c1a73dcb3_0
            value_50 = local_t2p_l20_414de710bd_1
            value_51 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_49, "Unexpected string", value_50, True)
            return value_51
        else:
            pass
        value_52 = local_t2p_l23_70c7383ef8_45
        value_53 = value_52 == 45.0
        value_54 = value_53
        if not value_53:
            value_55 = local_t2p_l23_70c7383ef8_45
            value_56 = value_55 >= 48.0
            value_57 = value_56
            if value_56:
                value_58 = local_t2p_l23_70c7383ef8_45
                value_59 = value_58 <= 57.0
                value_57 = value_59
            value_54 = value_57
        if value_54:
            value_60 = local_t2p_l19_4c1a73dcb3_0
            value_61 = local_t2p_l20_414de710bd_1
            value_62 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_60, "Unexpected number", value_61, True)
            return value_62
        else:
            pass
        value_63 = local_t2p_l19_4c1a73dcb3_0
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
        value_66 = fn_t2p_rt_json_ts_isSpecialSource_2239____f5b718d8c1(state, value_65, True)
        if value_66:
            value_67 = local_t2p_l19_4c1a73dcb3_0
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
            value_70 = value_69 + "\" is not valid JSON"
            value_71 = "\"" + value_70
            value_72 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_71, True)
            return value_72
        else:
            pass
        value_73 = local_t2p_l19_4c1a73dcb3_0
        value_74 = local_t2p_l20_414de710bd_1
        value_75 = local_t2p_l20_414de710bd_1
        value_76 = value_75 + 1.0
        value_77 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_73, value_74, value_76, True)
        local_t2p_l24_80c640f929_77 = value_77
        value_79 = local_t2p_l19_4c1a73dcb3_0
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = len(value_82.cells)
        value_84 = int(value_83) & ((1 << 64) - 1)
        value_85 = float(value_84)
        local_t2p_l25_e68f9c066f_85 = value_85
        value_87 = local_t2p_l25_e68f9c066f_85
        value_88 = value_87 <= 21.0
        if value_88:
            value_89 = local_t2p_l24_80c640f929_77
            value_90 = "Unexpected token '" + value_89
            value_91 = local_t2p_l19_4c1a73dcb3_0
            if value_91 is None:
                raise PortableFault(1, None)
            value_92 = value_91._value if not value_91._state else value_91.get()
            value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
            value_94 = value_93 + "\" is not valid JSON"
            value_95 = "', \"" + value_94
            value_96 = value_90 + value_95
            value_97 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_96, True)
            return value_97
        else:
            pass
        value_98 = local_t2p_l20_414de710bd_1
        value_99 = value_98 < 10.0
        if value_99:
            value_100 = local_t2p_l24_80c640f929_77
            value_101 = "Unexpected token '" + value_100
            value_102 = local_t2p_l19_4c1a73dcb3_0
            value_103 = local_t2p_l20_414de710bd_1
            value_104 = value_103 + 10.0
            value_105 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_102, 0.0, value_104, True)
            value_106 = value_105 + "\"... is not valid JSON"
            value_107 = "', \"" + value_106
            value_108 = value_101 + value_107
            value_109 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_108, True)
            return value_109
        else:
            pass
        value_110 = local_t2p_l20_414de710bd_1
        value_111 = local_t2p_l25_e68f9c066f_85
        value_112 = value_111 - 10.0
        value_113 = value_110 < value_112
        if value_113:
            value_114 = local_t2p_l24_80c640f929_77
            value_115 = "Unexpected token '" + value_114
            value_116 = local_t2p_l19_4c1a73dcb3_0
            value_117 = local_t2p_l20_414de710bd_1
            value_118 = value_117 - 10.0
            value_119 = local_t2p_l20_414de710bd_1
            value_120 = value_119 + 10.0
            value_121 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_116, value_118, value_120, True)
            value_122 = value_121 + "\"... is not valid JSON"
            value_123 = "', ...\"" + value_122
            value_124 = value_115 + value_123
            value_125 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_124, True)
            return value_125
        else:
            pass
        value_126 = local_t2p_l24_80c640f929_77
        value_127 = "Unexpected token '" + value_126
        value_128 = local_t2p_l19_4c1a73dcb3_0
        value_129 = local_t2p_l20_414de710bd_1
        value_130 = value_129 - 10.0
        value_131 = local_t2p_l25_e68f9c066f_85
        value_132 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_128, value_130, value_131, True)
        value_133 = value_132 + "\" is not valid JSON"
        value_134 = "', ...\"" + value_133
        value_135 = value_127 + value_134
        value_136 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, value_135, True)
        return value_136
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_at_3579____b98e631b41(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_json_ts_at_3579____b98e631b41"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    _leaf_result = None
    value_3 = local_t2p_l26_3953cfda15_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
    value_6 = local_t2p_l26_3953cfda15_0
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6._value if not value_6._state else value_6.get()
    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
    if value_8 is None:
        raise PortableFault(1, None)
    value_9 = value_8._value if not value_8._state else value_8.get()
    value_10 = len(value_9.cells)
    value_11 = int(value_10) & ((1 << 64) - 1)
    value_12 = float(value_11)
    value_13 = value_5 < value_12
    value_14 = value_13
    if value_13:
        value_15 = local_t2p_l26_3953cfda15_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = local_t2p_l26_3953cfda15_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
        value_22 = value_21
        if math.isnan(value_22):
            value_22 = 0
        elif math.isinf(value_22):
            value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
        else:
            value_22 = int(value_22)
        value_23 = int(value_22) & ((1 << 64) - 1)
        if value_23 < 0 or value_23 >= len(value_18.cells):
            raise PortableFault(1, None)
        value_24 = value_18.cells[value_23]
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = local_t2p_l27_bbe1d21ecf_1
        value_26 = value_24 == value_25
        value_14 = value_26
    _leaf_result = value_14
    return _leaf_result

def fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_literal_3691____47873a96bc"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    try:
        value_4 = local_t2p_l29_4c5d1997b2_1
        value_5 = value_4.encode('utf-16-le')
        def value_6(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_7 = value_6(value_5)
        local_t2p_l31_c45a39a612_7 = _Cell(value_7)
        value_9 = local_t2p_l31_c45a39a612_7
        value_10 = value_9
        local_t2p_l32_adacdc6612_10 = value_10
        local_t2p_l33_2273933e52_11 = 0.0
        while True:
            value_13 = local_t2p_l33_2273933e52_11
            value_14 = local_t2p_l32_adacdc6612_10
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l28_fa5f01525c_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = local_t2p_l28_fa5f01525c_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = value_23 >= value_30
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l28_fa5f01525c_0
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l28_fa5f01525c_0
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                    value_40 = value_39
                    if math.isnan(value_40):
                        value_40 = 0
                    elif math.isinf(value_40):
                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                    else:
                        value_40 = int(value_40)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    if value_41 < 0 or value_41 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_42 = value_36.cells[value_41]
                    value_42 = value_42._value if not value_42._state else value_42.get()
                    value_43 = local_t2p_l32_adacdc6612_10
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = local_t2p_l33_2273933e52_11
                    value_46 = value_45
                    if math.isnan(value_46):
                        value_46 = 0
                    elif math.isinf(value_46):
                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                    else:
                        value_46 = int(value_46)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    if value_47 < 0 or value_47 >= len(value_44.cells):
                        raise PortableFault(1, None)
                    value_48 = value_44.cells[value_47]
                    value_48 = value_48._value if not value_48._state else value_48.get()
                    value_49 = value_42 != value_48
                    value_32 = value_49
                if value_32:
                    value_50 = local_t2p_l28_fa5f01525c_0
                    value_51 = local_t2p_l28_fa5f01525c_0
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                    value_54 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_50, value_53, "", True)
                    return value_54
                else:
                    pass
                value_55 = None
                try:
                    value_57 = local_t2p_l28_fa5f01525c_0
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l28_fa5f01525c_0
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                value_63 = value_62 + 1.0
                if value_55 is not None:
                    raise value_55
                value_56._cell(1).value = value_63
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l33_2273933e52_11
                value_65 = value_64 + 1.0
                local_t2p_l33_2273933e52_11 = value_65
            except _Continue:
                continue
            except _Break:
                break
        value_66 = local_t2p_l30_f4b3324412_2
        return value_66
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    _leaf_result = None
    value_2 = local_t2p_l34_ff37ecc8ca_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l34_ff37ecc8ca_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2 = False
def fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2(state, local_t2p_l35_b2aa569bbd_0, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
    global _linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2 = True
    try:
        value_2 = local_t2p_l35_b2aa569bbd_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        local_t2p_l36_817f2a98e4_4 = value_4
        value_6 = local_t2p_l35_b2aa569bbd_0
        value_7 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_6, 45.0, True)
        if value_7:
            value_8 = None
            try:
                value_10 = local_t2p_l35_b2aa569bbd_0
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_9 = value_11
            except PortableFault as value_12:
                value_8 = value_12
                value_9 = None
            value_13 = local_t2p_l35_b2aa569bbd_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
            value_16 = value_15 + 1.0
            if value_8 is not None:
                raise value_8
            value_9._cell(1).value = value_16
            value_17 = local_t2p_l35_b2aa569bbd_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            value_20 = local_t2p_l35_b2aa569bbd_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_19 >= value_26
            value_28 = value_27
            if not value_27:
                value_29 = local_t2p_l35_b2aa569bbd_0
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l35_b2aa569bbd_0
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                value_36 = value_35
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_38 = value_32.cells[value_37]
                value_38 = value_38._value if not value_38._state else value_38.get()
                value_39 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_38, True)
                value_40 = not (value_39)
                value_28 = value_40
            if value_28:
                value_41 = local_t2p_l35_b2aa569bbd_0
                value_42 = local_t2p_l35_b2aa569bbd_0
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                value_45 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_41, "No number after minus sign", value_44, True)
                return value_45
            else:
                pass
        else:
            pass
        value_46 = local_t2p_l35_b2aa569bbd_0
        value_47 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_46, 48.0, True)
        if value_47:
            value_48 = None
            try:
                value_50 = local_t2p_l35_b2aa569bbd_0
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_49 = value_51
            except PortableFault as value_52:
                value_48 = value_52
                value_49 = None
            value_53 = local_t2p_l35_b2aa569bbd_0
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
            value_56 = value_55 + 1.0
            if value_48 is not None:
                raise value_48
            value_49._cell(1).value = value_56
            value_57 = local_t2p_l35_b2aa569bbd_0
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
            value_60 = local_t2p_l35_b2aa569bbd_0
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = len(value_63.cells)
            value_65 = int(value_64) & ((1 << 64) - 1)
            value_66 = float(value_65)
            value_67 = value_59 < value_66
            value_68 = value_67
            if value_67:
                value_69 = local_t2p_l35_b2aa569bbd_0
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = local_t2p_l35_b2aa569bbd_0
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                value_76 = value_75
                if math.isnan(value_76):
                    value_76 = 0
                elif math.isinf(value_76):
                    value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                else:
                    value_76 = int(value_76)
                value_77 = int(value_76) & ((1 << 64) - 1)
                if value_77 < 0 or value_77 >= len(value_72.cells):
                    raise PortableFault(1, None)
                value_78 = value_72.cells[value_77]
                value_78 = value_78._value if not value_78._state else value_78.get()
                value_79 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_78, True)
                value_68 = value_79
            if value_68:
                value_80 = local_t2p_l35_b2aa569bbd_0
                value_81 = local_t2p_l35_b2aa569bbd_0
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                value_84 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_80, "Unexpected number", value_83, True)
                return value_84
            else:
                pass
        else:
            while True:
                value_85 = local_t2p_l35_b2aa569bbd_0
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                value_88 = local_t2p_l35_b2aa569bbd_0
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = len(value_91.cells)
                value_93 = int(value_92) & ((1 << 64) - 1)
                value_94 = float(value_93)
                value_95 = value_87 < value_94
                value_96 = value_95
                if value_95:
                    value_97 = local_t2p_l35_b2aa569bbd_0
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = local_t2p_l35_b2aa569bbd_0
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                    value_104 = value_103
                    if math.isnan(value_104):
                        value_104 = 0
                    elif math.isinf(value_104):
                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                    else:
                        value_104 = int(value_104)
                    value_105 = int(value_104) & ((1 << 64) - 1)
                    if value_105 < 0 or value_105 >= len(value_100.cells):
                        raise PortableFault(1, None)
                    value_106 = value_100.cells[value_105]
                    value_106 = value_106._value if not value_106._state else value_106.get()
                    value_107 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_106, True)
                    value_96 = value_107
                value_108 = value_96
                if not value_108:
                    break
                try:
                    value_109 = None
                    try:
                        value_111 = local_t2p_l35_b2aa569bbd_0
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111._value if not value_111._state else value_111.get()
                        value_110 = value_112
                    except PortableFault as value_113:
                        value_109 = value_113
                        value_110 = None
                    value_114 = local_t2p_l35_b2aa569bbd_0
                    if value_114 is None:
                        raise PortableFault(1, None)
                    value_115 = value_114._value if not value_114._state else value_114.get()
                    value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                    value_117 = value_116 + 1.0
                    if value_109 is not None:
                        raise value_109
                    value_110._cell(1).value = value_117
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
        value_118 = local_t2p_l35_b2aa569bbd_0
        value_119 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_118, 46.0, True)
        if value_119:
            value_120 = None
            try:
                value_122 = local_t2p_l35_b2aa569bbd_0
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122._value if not value_122._state else value_122.get()
                value_121 = value_123
            except PortableFault as value_124:
                value_120 = value_124
                value_121 = None
            value_125 = local_t2p_l35_b2aa569bbd_0
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
            value_128 = value_127 + 1.0
            if value_120 is not None:
                raise value_120
            value_121._cell(1).value = value_128
            value_129 = local_t2p_l35_b2aa569bbd_0
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
            value_132 = local_t2p_l35_b2aa569bbd_0
            if value_132 is None:
                raise PortableFault(1, None)
            value_133 = value_132._value if not value_132._state else value_132.get()
            value_134 = (value_133._fields[0].get() if value_133._addressed & (1 << 0) else value_133._fields[0])
            if value_134 is None:
                raise PortableFault(1, None)
            value_135 = value_134._value if not value_134._state else value_134.get()
            value_136 = len(value_135.cells)
            value_137 = int(value_136) & ((1 << 64) - 1)
            value_138 = float(value_137)
            value_139 = value_131 >= value_138
            value_140 = value_139
            if not value_139:
                value_141 = local_t2p_l35_b2aa569bbd_0
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141._value if not value_141._state else value_141.get()
                value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_145 = local_t2p_l35_b2aa569bbd_0
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145._value if not value_145._state else value_145.get()
                value_147 = (value_146._fields[1].get() if value_146._addressed & (1 << 1) else value_146._fields[1])
                value_148 = value_147
                if math.isnan(value_148):
                    value_148 = 0
                elif math.isinf(value_148):
                    value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                else:
                    value_148 = int(value_148)
                value_149 = int(value_148) & ((1 << 64) - 1)
                if value_149 < 0 or value_149 >= len(value_144.cells):
                    raise PortableFault(1, None)
                value_150 = value_144.cells[value_149]
                value_150 = value_150._value if not value_150._state else value_150.get()
                value_151 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_150, True)
                value_152 = not (value_151)
                value_140 = value_152
            if value_140:
                value_153 = local_t2p_l35_b2aa569bbd_0
                value_154 = local_t2p_l35_b2aa569bbd_0
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                value_157 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_153, "Unterminated fractional number", value_156, True)
                return value_157
            else:
                pass
            while True:
                value_158 = local_t2p_l35_b2aa569bbd_0
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                value_161 = local_t2p_l35_b2aa569bbd_0
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163._value if not value_163._state else value_163.get()
                value_165 = len(value_164.cells)
                value_166 = int(value_165) & ((1 << 64) - 1)
                value_167 = float(value_166)
                value_168 = value_160 < value_167
                value_169 = value_168
                if value_168:
                    value_170 = local_t2p_l35_b2aa569bbd_0
                    if value_170 is None:
                        raise PortableFault(1, None)
                    value_171 = value_170._value if not value_170._state else value_170.get()
                    value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172._value if not value_172._state else value_172.get()
                    value_174 = local_t2p_l35_b2aa569bbd_0
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174._value if not value_174._state else value_174.get()
                    value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                    value_177 = value_176
                    if math.isnan(value_177):
                        value_177 = 0
                    elif math.isinf(value_177):
                        value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                    else:
                        value_177 = int(value_177)
                    value_178 = int(value_177) & ((1 << 64) - 1)
                    if value_178 < 0 or value_178 >= len(value_173.cells):
                        raise PortableFault(1, None)
                    value_179 = value_173.cells[value_178]
                    value_179 = value_179._value if not value_179._state else value_179.get()
                    value_180 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_179, True)
                    value_169 = value_180
                value_181 = value_169
                if not value_181:
                    break
                try:
                    value_182 = None
                    try:
                        value_184 = local_t2p_l35_b2aa569bbd_0
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184._value if not value_184._state else value_184.get()
                        value_183 = value_185
                    except PortableFault as value_186:
                        value_182 = value_186
                        value_183 = None
                    value_187 = local_t2p_l35_b2aa569bbd_0
                    if value_187 is None:
                        raise PortableFault(1, None)
                    value_188 = value_187._value if not value_187._state else value_187.get()
                    value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
                    value_190 = value_189 + 1.0
                    if value_182 is not None:
                        raise value_182
                    value_183._cell(1).value = value_190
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
        value_191 = local_t2p_l35_b2aa569bbd_0
        value_192 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_191, 101.0, True)
        value_193 = value_192
        if not value_192:
            value_194 = local_t2p_l35_b2aa569bbd_0
            value_195 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_194, 69.0, True)
            value_193 = value_195
        if value_193:
            value_196 = None
            try:
                value_198 = local_t2p_l35_b2aa569bbd_0
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198._value if not value_198._state else value_198.get()
                value_197 = value_199
            except PortableFault as value_200:
                value_196 = value_200
                value_197 = None
            value_201 = local_t2p_l35_b2aa569bbd_0
            if value_201 is None:
                raise PortableFault(1, None)
            value_202 = value_201._value if not value_201._state else value_201.get()
            value_203 = (value_202._fields[1].get() if value_202._addressed & (1 << 1) else value_202._fields[1])
            value_204 = value_203 + 1.0
            if value_196 is not None:
                raise value_196
            value_197._cell(1).value = value_204
            value_205 = local_t2p_l35_b2aa569bbd_0
            value_206 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_205, 43.0, True)
            value_207 = value_206
            if not value_206:
                value_208 = local_t2p_l35_b2aa569bbd_0
                value_209 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_208, 45.0, True)
                value_207 = value_209
            if value_207:
                value_210 = None
                try:
                    value_212 = local_t2p_l35_b2aa569bbd_0
                    if value_212 is None:
                        raise PortableFault(1, None)
                    value_213 = value_212._value if not value_212._state else value_212.get()
                    value_211 = value_213
                except PortableFault as value_214:
                    value_210 = value_214
                    value_211 = None
                value_215 = local_t2p_l35_b2aa569bbd_0
                if value_215 is None:
                    raise PortableFault(1, None)
                value_216 = value_215._value if not value_215._state else value_215.get()
                value_217 = (value_216._fields[1].get() if value_216._addressed & (1 << 1) else value_216._fields[1])
                value_218 = value_217 + 1.0
                if value_210 is not None:
                    raise value_210
                value_211._cell(1).value = value_218
            else:
                pass
            value_219 = local_t2p_l35_b2aa569bbd_0
            if value_219 is None:
                raise PortableFault(1, None)
            value_220 = value_219._value if not value_219._state else value_219.get()
            value_221 = (value_220._fields[1].get() if value_220._addressed & (1 << 1) else value_220._fields[1])
            value_222 = local_t2p_l35_b2aa569bbd_0
            if value_222 is None:
                raise PortableFault(1, None)
            value_223 = value_222._value if not value_222._state else value_222.get()
            value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
            if value_224 is None:
                raise PortableFault(1, None)
            value_225 = value_224._value if not value_224._state else value_224.get()
            value_226 = len(value_225.cells)
            value_227 = int(value_226) & ((1 << 64) - 1)
            value_228 = float(value_227)
            value_229 = value_221 >= value_228
            value_230 = value_229
            if not value_229:
                value_231 = local_t2p_l35_b2aa569bbd_0
                if value_231 is None:
                    raise PortableFault(1, None)
                value_232 = value_231._value if not value_231._state else value_231.get()
                value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233._value if not value_233._state else value_233.get()
                value_235 = local_t2p_l35_b2aa569bbd_0
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235._value if not value_235._state else value_235.get()
                value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
                value_238 = value_237
                if math.isnan(value_238):
                    value_238 = 0
                elif math.isinf(value_238):
                    value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                else:
                    value_238 = int(value_238)
                value_239 = int(value_238) & ((1 << 64) - 1)
                if value_239 < 0 or value_239 >= len(value_234.cells):
                    raise PortableFault(1, None)
                value_240 = value_234.cells[value_239]
                value_240 = value_240._value if not value_240._state else value_240.get()
                value_241 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_240, True)
                value_242 = not (value_241)
                value_230 = value_242
            if value_230:
                value_243 = local_t2p_l35_b2aa569bbd_0
                value_244 = local_t2p_l35_b2aa569bbd_0
                if value_244 is None:
                    raise PortableFault(1, None)
                value_245 = value_244._value if not value_244._state else value_244.get()
                value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                value_247 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_243, "Exponent part is missing a number", value_246, True)
                return value_247
            else:
                pass
            while True:
                value_248 = local_t2p_l35_b2aa569bbd_0
                if value_248 is None:
                    raise PortableFault(1, None)
                value_249 = value_248._value if not value_248._state else value_248.get()
                value_250 = (value_249._fields[1].get() if value_249._addressed & (1 << 1) else value_249._fields[1])
                value_251 = local_t2p_l35_b2aa569bbd_0
                if value_251 is None:
                    raise PortableFault(1, None)
                value_252 = value_251._value if not value_251._state else value_251.get()
                value_253 = (value_252._fields[0].get() if value_252._addressed & (1 << 0) else value_252._fields[0])
                if value_253 is None:
                    raise PortableFault(1, None)
                value_254 = value_253._value if not value_253._state else value_253.get()
                value_255 = len(value_254.cells)
                value_256 = int(value_255) & ((1 << 64) - 1)
                value_257 = float(value_256)
                value_258 = value_250 < value_257
                value_259 = value_258
                if value_258:
                    value_260 = local_t2p_l35_b2aa569bbd_0
                    if value_260 is None:
                        raise PortableFault(1, None)
                    value_261 = value_260._value if not value_260._state else value_260.get()
                    value_262 = (value_261._fields[0].get() if value_261._addressed & (1 << 0) else value_261._fields[0])
                    if value_262 is None:
                        raise PortableFault(1, None)
                    value_263 = value_262._value if not value_262._state else value_262.get()
                    value_264 = local_t2p_l35_b2aa569bbd_0
                    if value_264 is None:
                        raise PortableFault(1, None)
                    value_265 = value_264._value if not value_264._state else value_264.get()
                    value_266 = (value_265._fields[1].get() if value_265._addressed & (1 << 1) else value_265._fields[1])
                    value_267 = value_266
                    if math.isnan(value_267):
                        value_267 = 0
                    elif math.isinf(value_267):
                        value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                    else:
                        value_267 = int(value_267)
                    value_268 = int(value_267) & ((1 << 64) - 1)
                    if value_268 < 0 or value_268 >= len(value_263.cells):
                        raise PortableFault(1, None)
                    value_269 = value_263.cells[value_268]
                    value_269 = value_269._value if not value_269._state else value_269.get()
                    value_270 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_269, True)
                    value_259 = value_270
                value_271 = value_259
                if not value_271:
                    break
                try:
                    value_272 = None
                    try:
                        value_274 = local_t2p_l35_b2aa569bbd_0
                        if value_274 is None:
                            raise PortableFault(1, None)
                        value_275 = value_274._value if not value_274._state else value_274.get()
                        value_273 = value_275
                    except PortableFault as value_276:
                        value_272 = value_276
                        value_273 = None
                    value_277 = local_t2p_l35_b2aa569bbd_0
                    if value_277 is None:
                        raise PortableFault(1, None)
                    value_278 = value_277._value if not value_277._state else value_277.get()
                    value_279 = (value_278._fields[1].get() if value_278._addressed & (1 << 1) else value_278._fields[1])
                    value_280 = value_279 + 1.0
                    if value_272 is not None:
                        raise value_272
                    value_273._cell(1).value = value_280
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
        value_281 = local_t2p_l35_b2aa569bbd_0
        value_282 = local_t2p_l36_817f2a98e4_4
        value_283 = local_t2p_l35_b2aa569bbd_0
        if value_283 is None:
            raise PortableFault(1, None)
        value_284 = value_283._value if not value_283._state else value_283.get()
        value_285 = (value_284._fields[1].get() if value_284._addressed & (1 << 1) else value_284._fields[1])
        value_286 = fn_t2p_rt_json_ts_text_1101____b3b300fb7b(state, value_281, value_282, value_285, True)
        if not _t2p_decimal_literal(value_286):
            raise PortableFault(1, "t2p: internal: not a decimal literal")
        value_287 = float(value_286)
        value_288 = value_287
        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_288,))
        return value_289
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_hexValue_5191____c9a6073f83(state, local_t2p_l37_91a9f6584d_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_json_ts_hexValue_5191____c9a6073f83"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
    try:
        value_2 = local_t2p_l37_91a9f6584d_0
        value_3 = value_2 >= 48.0
        value_4 = value_3
        if value_3:
            value_5 = local_t2p_l37_91a9f6584d_0
            value_6 = value_5 <= 57.0
            value_4 = value_6
        if value_4:
            value_7 = local_t2p_l37_91a9f6584d_0
            value_8 = value_7 - 48.0
            return value_8
        else:
            pass
        value_9 = local_t2p_l37_91a9f6584d_0
        value_10 = value_9 >= 97.0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l37_91a9f6584d_0
            value_13 = value_12 <= 102.0
            value_11 = value_13
        if value_11:
            value_14 = local_t2p_l37_91a9f6584d_0
            value_15 = value_14 - 97.0
            value_16 = value_15 + 10.0
            return value_16
        else:
            pass
        value_17 = local_t2p_l37_91a9f6584d_0
        value_18 = value_17 >= 65.0
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l37_91a9f6584d_0
            value_21 = value_20 <= 70.0
            value_19 = value_21
        if value_19:
            value_22 = local_t2p_l37_91a9f6584d_0
            value_23 = value_22 - 65.0
            value_24 = value_23 + 10.0
            return value_24
        else:
            pass
        value_25 = -(1.0)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec = False
def fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec(state, local_t2p_l38_1ba6fabe56_0, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
    global _linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l38_1ba6fabe56_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l38_1ba6fabe56_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = _Vector([], 0)
        local_t2p_l39_f5e4bdac94_11 = _Cell(value_11)
        value_13 = local_t2p_l39_f5e4bdac94_11
        value_14 = value_13
        local_t2p_l40_8779ef86a9_14 = value_14
        while True:
            value_16 = True
            if not value_16:
                break
            try:
                value_17 = local_t2p_l38_1ba6fabe56_0
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = local_t2p_l38_1ba6fabe56_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_19 >= value_26
                if value_27:
                    value_28 = local_t2p_l38_1ba6fabe56_0
                    value_29 = local_t2p_l38_1ba6fabe56_0
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                    value_32 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_28, "Unterminated string", value_31, True)
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_33
                else:
                    pass
                value_34 = local_t2p_l38_1ba6fabe56_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = local_t2p_l38_1ba6fabe56_0
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_43 = value_37.cells[value_42]
                value_43 = value_43._value if not value_43._state else value_43.get()
                local_t2p_l41_2e65edf862_43 = value_43
                value_45 = local_t2p_l41_2e65edf862_43
                value_46 = value_45 == 34.0
                if value_46:
                    value_47 = None
                    try:
                        value_49 = local_t2p_l38_1ba6fabe56_0
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_48 = value_50
                    except PortableFault as value_51:
                        value_47 = value_51
                        value_48 = None
                    value_52 = local_t2p_l38_1ba6fabe56_0
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                    value_55 = value_54 + 1.0
                    if value_47 is not None:
                        raise value_47
                    value_48._cell(1).value = value_55
                    value_56 = local_t2p_l40_8779ef86a9_14
                    value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, value_56, True)
                    return value_57
                else:
                    pass
                value_58 = local_t2p_l41_2e65edf862_43
                value_59 = value_58 < 32.0
                if value_59:
                    value_60 = local_t2p_l38_1ba6fabe56_0
                    value_61 = local_t2p_l38_1ba6fabe56_0
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                    value_64 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_60, "Bad control character in string literal", value_63, True)
                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_65
                else:
                    pass
                value_66 = local_t2p_l41_2e65edf862_43
                value_67 = value_66 != 92.0
                if value_67:
                    value_68 = local_t2p_l40_8779ef86a9_14
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = local_t2p_l41_2e65edf862_43
                    value_71 = value_69.capacity
                    try:
                        value_69.cells.append(_Cell(value_70))
                        value_72 = len(value_69.cells)
                        value_69.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                        if value_69.capacity != value_71:
                            value_69.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_73 = None
                    try:
                        value_75 = local_t2p_l38_1ba6fabe56_0
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_74 = value_76
                    except PortableFault as value_77:
                        value_73 = value_77
                        value_74 = None
                    value_78 = local_t2p_l38_1ba6fabe56_0
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                    value_81 = value_80 + 1.0
                    if value_73 is not None:
                        raise value_73
                    value_74._cell(1).value = value_81
                    raise _Continue()
                else:
                    pass
                value_82 = None
                try:
                    value_84 = local_t2p_l38_1ba6fabe56_0
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84._value if not value_84._state else value_84.get()
                    value_83 = value_85
                except PortableFault as value_86:
                    value_82 = value_86
                    value_83 = None
                value_87 = local_t2p_l38_1ba6fabe56_0
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                value_90 = value_89 + 1.0
                if value_82 is not None:
                    raise value_82
                value_83._cell(1).value = value_90
                value_91 = local_t2p_l38_1ba6fabe56_0
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                value_94 = local_t2p_l38_1ba6fabe56_0
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = len(value_97.cells)
                value_99 = int(value_98) & ((1 << 64) - 1)
                value_100 = float(value_99)
                value_101 = value_93 >= value_100
                if value_101:
                    value_102 = local_t2p_l38_1ba6fabe56_0
                    value_103 = local_t2p_l38_1ba6fabe56_0
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                    value_106 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_102, "Unterminated string", value_105, True)
                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_107
                else:
                    pass
                value_108 = local_t2p_l38_1ba6fabe56_0
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_112 = local_t2p_l38_1ba6fabe56_0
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
                local_t2p_l42_cf6373f4d7_117 = value_117
                value_119 = local_t2p_l42_cf6373f4d7_117
                value_120 = value_119 == 34.0
                value_121 = value_120
                if not value_120:
                    value_122 = local_t2p_l42_cf6373f4d7_117
                    value_123 = value_122 == 92.0
                    value_121 = value_123
                value_124 = value_121
                if not value_121:
                    value_125 = local_t2p_l42_cf6373f4d7_117
                    value_126 = value_125 == 47.0
                    value_124 = value_126
                if value_124:
                    value_127 = local_t2p_l40_8779ef86a9_14
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127._value if not value_127._state else value_127.get()
                    value_129 = local_t2p_l42_cf6373f4d7_117
                    value_130 = value_128.capacity
                    try:
                        value_128.cells.append(_Cell(value_129))
                        value_131 = len(value_128.cells)
                        value_128.capacity = value_130 if value_131 <= value_130 else max(value_131, max(1, value_130 * 2))
                        if value_128.capacity != value_130:
                            value_128.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_132 = local_t2p_l42_cf6373f4d7_117
                    value_133 = value_132 == 98.0
                    if value_133:
                        value_134 = local_t2p_l40_8779ef86a9_14
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134._value if not value_134._state else value_134.get()
                        value_136 = value_135.capacity
                        try:
                            value_135.cells.append(_Cell(8.0))
                            value_137 = len(value_135.cells)
                            value_135.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                            if value_135.capacity != value_136:
                                value_135.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_138 = local_t2p_l42_cf6373f4d7_117
                        value_139 = value_138 == 102.0
                        if value_139:
                            value_140 = local_t2p_l40_8779ef86a9_14
                            if value_140 is None:
                                raise PortableFault(1, None)
                            value_141 = value_140._value if not value_140._state else value_140.get()
                            value_142 = value_141.capacity
                            try:
                                value_141.cells.append(_Cell(12.0))
                                value_143 = len(value_141.cells)
                                value_141.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
                                if value_141.capacity != value_142:
                                    value_141.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            value_144 = local_t2p_l42_cf6373f4d7_117
                            value_145 = value_144 == 110.0
                            if value_145:
                                value_146 = local_t2p_l40_8779ef86a9_14
                                if value_146 is None:
                                    raise PortableFault(1, None)
                                value_147 = value_146._value if not value_146._state else value_146.get()
                                value_148 = value_147.capacity
                                try:
                                    value_147.cells.append(_Cell(10.0))
                                    value_149 = len(value_147.cells)
                                    value_147.capacity = value_148 if value_149 <= value_148 else max(value_149, max(1, value_148 * 2))
                                    if value_147.capacity != value_148:
                                        value_147.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            else:
                                value_150 = local_t2p_l42_cf6373f4d7_117
                                value_151 = value_150 == 114.0
                                if value_151:
                                    def value_152():
                                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l41_2e65edf862_43, local_t2p_l42_cf6373f4d7_117
                                        value_153 = local_t2p_l40_8779ef86a9_14
                                        if value_153 is None:
                                            raise PortableFault(1, None)
                                        value_154 = value_153._value if not value_153._state else value_153.get()
                                        value_155 = value_154.capacity
                                        try:
                                            value_154.cells.append(_Cell(13.0))
                                            value_156 = len(value_154.cells)
                                            value_154.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                            if value_154.capacity != value_155:
                                                value_154.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_152()
                                else:
                                    def value_157():
                                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l41_2e65edf862_43, local_t2p_l42_cf6373f4d7_117
                                        value_158 = local_t2p_l42_cf6373f4d7_117
                                        value_159 = value_158 == 116.0
                                        if value_159:
                                            value_160 = local_t2p_l40_8779ef86a9_14
                                            if value_160 is None:
                                                raise PortableFault(1, None)
                                            value_161 = value_160._value if not value_160._state else value_160.get()
                                            value_162 = value_161.capacity
                                            try:
                                                value_161.cells.append(_Cell(9.0))
                                                value_163 = len(value_161.cells)
                                                value_161.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                                                if value_161.capacity != value_162:
                                                    value_161.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        else:
                                            value_164 = local_t2p_l42_cf6373f4d7_117
                                            value_165 = value_164 == 117.0
                                            if value_165:
                                                local_t2p_l43_afdf41e8b9_165 = 0.0
                                                local_t2p_l44_98e87f3811_166 = 1.0
                                                while True:
                                                    value_168 = local_t2p_l44_98e87f3811_166
                                                    value_169 = value_168 <= 4.0
                                                    value_170 = value_169
                                                    if not value_170:
                                                        break
                                                    try:
                                                        value_171 = local_t2p_l38_1ba6fabe56_0
                                                        if value_171 is None:
                                                            raise PortableFault(1, None)
                                                        value_172 = value_171._value if not value_171._state else value_171.get()
                                                        value_173 = (value_172._fields[1].get() if value_172._addressed & (1 << 1) else value_172._fields[1])
                                                        value_174 = local_t2p_l44_98e87f3811_166
                                                        value_175 = value_173 + value_174
                                                        value_176 = local_t2p_l38_1ba6fabe56_0
                                                        if value_176 is None:
                                                            raise PortableFault(1, None)
                                                        value_177 = value_176._value if not value_176._state else value_176.get()
                                                        value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                                        if value_178 is None:
                                                            raise PortableFault(1, None)
                                                        value_179 = value_178._value if not value_178._state else value_178.get()
                                                        value_180 = len(value_179.cells)
                                                        value_181 = int(value_180) & ((1 << 64) - 1)
                                                        value_182 = float(value_181)
                                                        value_183 = value_175 < value_182
                                                        if value_183:
                                                            value_185 = local_t2p_l38_1ba6fabe56_0
                                                            if value_185 is None:
                                                                raise PortableFault(1, None)
                                                            value_186 = value_185._value if not value_185._state else value_185.get()
                                                            value_187 = (value_186._fields[0].get() if value_186._addressed & (1 << 0) else value_186._fields[0])
                                                            if value_187 is None:
                                                                raise PortableFault(1, None)
                                                            value_188 = value_187._value if not value_187._state else value_187.get()
                                                            value_189 = local_t2p_l38_1ba6fabe56_0
                                                            if value_189 is None:
                                                                raise PortableFault(1, None)
                                                            value_190 = value_189._value if not value_189._state else value_189.get()
                                                            value_191 = (value_190._fields[1].get() if value_190._addressed & (1 << 1) else value_190._fields[1])
                                                            value_192 = local_t2p_l44_98e87f3811_166
                                                            value_193 = value_191 + value_192
                                                            value_194 = value_193
                                                            if math.isnan(value_194):
                                                                value_194 = 0
                                                            elif math.isinf(value_194):
                                                                value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                                                            else:
                                                                value_194 = int(value_194)
                                                            value_195 = int(value_194) & ((1 << 64) - 1)
                                                            if value_195 < 0 or value_195 >= len(value_188.cells):
                                                                raise PortableFault(1, None)
                                                            value_196 = value_188.cells[value_195]
                                                            value_196 = value_196._value if not value_196._state else value_196.get()
                                                            value_197 = fn_t2p_rt_json_ts_hexValue_5191____c9a6073f83(state, value_196, True)
                                                            value_184 = value_197
                                                        else:
                                                            value_198 = -(1.0)
                                                            value_184 = value_198
                                                        local_t2p_l45_43479e4ff3_198 = value_184
                                                        value_200 = local_t2p_l45_43479e4ff3_198
                                                        value_201 = value_200 < 0.0
                                                        if value_201:
                                                            value_202 = local_t2p_l38_1ba6fabe56_0
                                                            value_203 = local_t2p_l38_1ba6fabe56_0
                                                            if value_203 is None:
                                                                raise PortableFault(1, None)
                                                            value_204 = value_203._value if not value_203._state else value_203.get()
                                                            value_205 = (value_204._fields[1].get() if value_204._addressed & (1 << 1) else value_204._fields[1])
                                                            value_206 = local_t2p_l44_98e87f3811_166
                                                            value_207 = value_205 + value_206
                                                            value_208 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_202, "Bad Unicode escape", value_207, True)
                                                            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            return (value_209,)
                                                        else:
                                                            pass
                                                        value_210 = local_t2p_l43_afdf41e8b9_165
                                                        value_211 = value_210 * 16.0
                                                        value_212 = local_t2p_l45_43479e4ff3_198
                                                        value_213 = value_211 + value_212
                                                        local_t2p_l43_afdf41e8b9_165 = value_213
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        value_214 = local_t2p_l44_98e87f3811_166
                                                        value_215 = value_214 + 1.0
                                                        local_t2p_l44_98e87f3811_166 = value_215
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                                value_216 = local_t2p_l40_8779ef86a9_14
                                                if value_216 is None:
                                                    raise PortableFault(1, None)
                                                value_217 = value_216._value if not value_216._state else value_216.get()
                                                value_218 = local_t2p_l43_afdf41e8b9_165
                                                value_219 = value_217.capacity
                                                try:
                                                    value_217.cells.append(_Cell(value_218))
                                                    value_220 = len(value_217.cells)
                                                    value_217.capacity = value_219 if value_220 <= value_219 else max(value_220, max(1, value_219 * 2))
                                                    if value_217.capacity != value_219:
                                                        value_217.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                                value_221 = None
                                                try:
                                                    value_223 = local_t2p_l38_1ba6fabe56_0
                                                    if value_223 is None:
                                                        raise PortableFault(1, None)
                                                    value_224 = value_223._value if not value_223._state else value_223.get()
                                                    value_222 = value_224
                                                except PortableFault as value_225:
                                                    value_221 = value_225
                                                    value_222 = None
                                                value_226 = local_t2p_l38_1ba6fabe56_0
                                                if value_226 is None:
                                                    raise PortableFault(1, None)
                                                value_227 = value_226._value if not value_226._state else value_226.get()
                                                value_228 = (value_227._fields[1].get() if value_227._addressed & (1 << 1) else value_227._fields[1])
                                                value_229 = value_228 + 4.0
                                                if value_221 is not None:
                                                    raise value_221
                                                value_222._cell(1).value = value_229
                                            else:
                                                value_230 = local_t2p_l38_1ba6fabe56_0
                                                value_231 = local_t2p_l38_1ba6fabe56_0
                                                if value_231 is None:
                                                    raise PortableFault(1, None)
                                                value_232 = value_231._value if not value_231._state else value_231.get()
                                                value_233 = (value_232._fields[1].get() if value_232._addressed & (1 << 1) else value_232._fields[1])
                                                value_234 = fn_t2p_rt_json_ts_failPos_2093____a878f17abf(state, value_230, "Bad escaped character", value_233, True)
                                                value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                return (value_235,)
                                    _forwarded = value_157()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                value_236 = None
                try:
                    value_238 = local_t2p_l38_1ba6fabe56_0
                    if value_238 is None:
                        raise PortableFault(1, None)
                    value_239 = value_238._value if not value_238._state else value_238.get()
                    value_237 = value_239
                except PortableFault as value_240:
                    value_236 = value_240
                    value_237 = None
                value_241 = local_t2p_l38_1ba6fabe56_0
                if value_241 is None:
                    raise PortableFault(1, None)
                value_242 = value_241._value if not value_241._state else value_241.get()
                value_243 = (value_242._fields[1].get() if value_242._addressed & (1 << 1) else value_242._fields[1])
                value_244 = value_243 + 1.0
                if value_236 is not None:
                    raise value_236
                value_237._cell(1).value = value_244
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

_linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b = False
def fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, local_t2p_l46_1d7e83e9bb_0, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
    global _linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b = True
    try:
        value_2 = local_t2p_l46_1d7e83e9bb_0
        value_3 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_2, True)
        value_4 = local_t2p_l46_1d7e83e9bb_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = local_t2p_l46_1d7e83e9bb_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_6 >= value_13
        if value_14:
            value_15 = fn_t2p_rt_json_ts_fail_1898____d300831b24(state, "Unexpected end of JSON input", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l46_1d7e83e9bb_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = local_t2p_l46_1d7e83e9bb_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        if value_24 < 0 or value_24 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_25 = value_19.cells[value_24]
        value_25 = value_25._value if not value_25._state else value_25.get()
        local_t2p_l47_e24738c294_25 = value_25
        value_27 = local_t2p_l47_e24738c294_25
        value_28 = value_27 == 34.0
        if value_28:
            value_29 = local_t2p_l46_1d7e83e9bb_0
            value_30 = fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec(state, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l47_e24738c294_25
        value_32 = value_31 == 45.0
        value_33 = value_32
        if not value_32:
            value_34 = local_t2p_l47_e24738c294_25
            value_35 = fn_t2p_rt_json_ts_isDigit_3974____dc3f62fcdb(state, value_34, True)
            value_33 = value_35
        if value_33:
            value_36 = local_t2p_l46_1d7e83e9bb_0
            value_37 = fn_t2p_rt_json_ts_parseNumber_4048____330b9a2ae2(state, value_36, True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l47_e24738c294_25
        value_39 = value_38 == 123.0
        if value_39:
            value_40 = local_t2p_l46_1d7e83e9bb_0
            value_41 = fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3(state, value_40, True)
            return value_41
        else:
            pass
        value_42 = local_t2p_l47_e24738c294_25
        value_43 = value_42 == 91.0
        if value_43:
            value_44 = local_t2p_l46_1d7e83e9bb_0
            value_45 = fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3(state, value_44, True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l47_e24738c294_25
        value_47 = value_46 == 116.0
        if value_47:
            value_48 = local_t2p_l46_1d7e83e9bb_0
            value_49 = True
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
            value_51 = fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, value_48, "true", value_50, True)
            return value_51
        else:
            pass
        value_52 = local_t2p_l47_e24738c294_25
        value_53 = value_52 == 102.0
        if value_53:
            value_54 = local_t2p_l46_1d7e83e9bb_0
            value_55 = False
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
            value_57 = fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, value_54, "false", value_56, True)
            return value_57
        else:
            pass
        value_58 = local_t2p_l47_e24738c294_25
        value_59 = value_58 == 110.0
        if value_59:
            value_60 = local_t2p_l46_1d7e83e9bb_0
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_62 = fn_t2p_rt_json_ts_literal_3691____47873a96bc(state, value_60, "null", value_61, True)
            return value_62
        else:
            pass
        value_63 = local_t2p_l46_1d7e83e9bb_0
        value_64 = local_t2p_l46_1d7e83e9bb_0
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
        value_67 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_63, value_66, "", True)
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3 = False
def fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3(state, local_t2p_l48_6e13c3f6c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
    global _linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_json_ts_parseObject_7520____d51693c8a3 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l48_6e13c3f6c3_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l48_6e13c3f6c3_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l49_dfa465f779_11 = value_11
        value_13 = local_t2p_l48_6e13c3f6c3_0
        value_14 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_13, True)
        value_15 = local_t2p_l48_6e13c3f6c3_0
        value_16 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_15, 125.0, True)
        if value_16:
            value_17 = None
            try:
                value_19 = local_t2p_l48_6e13c3f6c3_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_18 = value_20
            except PortableFault as value_21:
                value_17 = value_21
                value_18 = None
            value_22 = local_t2p_l48_6e13c3f6c3_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            value_25 = value_24 + 1.0
            if value_17 is not None:
                raise value_17
            value_18._cell(1).value = value_25
            value_26 = local_t2p_l49_dfa465f779_11
            return value_26
        else:
            pass
        local_t2p_l50_a93244f920_26 = True
        while True:
            value_28 = True
            if not value_28:
                break
            try:
                value_29 = local_t2p_l48_6e13c3f6c3_0
                value_30 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_29, True)
                value_31 = local_t2p_l48_6e13c3f6c3_0
                value_32 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_31, 34.0, True)
                value_33 = not (value_32)
                if value_33:
                    value_34 = local_t2p_l48_6e13c3f6c3_0
                    value_35 = local_t2p_l48_6e13c3f6c3_0
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                    value_38 = local_t2p_l50_a93244f920_26
                    if value_38:
                        value_39 = "Expected property name or '}'"
                    else:
                        value_39 = "Expected double-quoted property name"
                    value_40 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_34, value_37, value_39, True)
                    return value_40
                else:
                    pass
                local_t2p_l50_a93244f920_26 = False
                value_41 = local_t2p_l48_6e13c3f6c3_0
                value_42 = fn_t2p_rt_json_ts_parseString_5448____ef7f4c2bec(state, value_41, True)
                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_42, True)
                local_t2p_l51_495981ac44_43 = value_43
                value_45 = local_t2p_l48_6e13c3f6c3_0
                value_46 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_45, True)
                value_47 = local_t2p_l48_6e13c3f6c3_0
                value_48 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_47, 58.0, True)
                value_49 = not (value_48)
                if value_49:
                    value_50 = local_t2p_l48_6e13c3f6c3_0
                    value_51 = local_t2p_l48_6e13c3f6c3_0
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                    value_54 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_50, value_53, "Expected ':' after property name", True)
                    return value_54
                else:
                    pass
                value_55 = None
                try:
                    value_57 = local_t2p_l48_6e13c3f6c3_0
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l48_6e13c3f6c3_0
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                value_63 = value_62 + 1.0
                if value_55 is not None:
                    raise value_55
                value_56._cell(1).value = value_63
                value_64 = local_t2p_l48_6e13c3f6c3_0
                value_65 = fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, value_64, True)
                local_t2p_l52_4223434bf1_65 = value_65
                value_67 = local_t2p_l49_dfa465f779_11
                value_68 = value_67.tag
                value_69 = value_68 == 7
                if value_69:
                    value_70 = local_t2p_l49_dfa465f779_11
                    if value_70.tag != 7:
                        raise PortableFault(1, None)
                    value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
                    value_72 = local_t2p_l51_495981ac44_43
                    value_73 = local_t2p_l52_4223434bf1_65
                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_71, value_72, value_73, True, True, True, True)
                else:
                    pass
                value_75 = local_t2p_l48_6e13c3f6c3_0
                value_76 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_75, True)
                value_77 = local_t2p_l48_6e13c3f6c3_0
                value_78 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_77, 44.0, True)
                if value_78:
                    value_79 = None
                    try:
                        value_81 = local_t2p_l48_6e13c3f6c3_0
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_80 = value_82
                    except PortableFault as value_83:
                        value_79 = value_83
                        value_80 = None
                    value_84 = local_t2p_l48_6e13c3f6c3_0
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84._value if not value_84._state else value_84.get()
                    value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                    value_87 = value_86 + 1.0
                    if value_79 is not None:
                        raise value_79
                    value_80._cell(1).value = value_87
                    raise _Continue()
                else:
                    pass
                value_88 = local_t2p_l48_6e13c3f6c3_0
                value_89 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_88, 125.0, True)
                if value_89:
                    value_90 = None
                    try:
                        value_92 = local_t2p_l48_6e13c3f6c3_0
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92._value if not value_92._state else value_92.get()
                        value_91 = value_93
                    except PortableFault as value_94:
                        value_90 = value_94
                        value_91 = None
                    value_95 = local_t2p_l48_6e13c3f6c3_0
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                    value_98 = value_97 + 1.0
                    if value_90 is not None:
                        raise value_90
                    value_91._cell(1).value = value_98
                    value_99 = local_t2p_l49_dfa465f779_11
                    return value_99
                else:
                    pass
                value_100 = local_t2p_l48_6e13c3f6c3_0
                value_101 = local_t2p_l48_6e13c3f6c3_0
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101._value if not value_101._state else value_101.get()
                value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                value_104 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_100, value_103, "Expected ',' or '}' after property value", True)
                return value_104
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

_linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3 = False
def fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3(state, local_t2p_l53_5fc9cb59f5_0, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
    global _linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3, unit_51fda80c043a
    if not _linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_json_ts_parseArray_8366____00cba3bcb3 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l53_5fc9cb59f5_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l53_5fc9cb59f5_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = _Vector([], 0)
        local_t2p_l54_0591951947_11 = _Cell(value_11)
        value_13 = local_t2p_l54_0591951947_11
        value_14 = value_13
        local_t2p_l55_88de113ff7_14 = value_14
        value_16 = local_t2p_l53_5fc9cb59f5_0
        value_17 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_16, True)
        value_18 = local_t2p_l53_5fc9cb59f5_0
        value_19 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_18, 93.0, True)
        if value_19:
            value_20 = None
            try:
                value_22 = local_t2p_l53_5fc9cb59f5_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_21 = value_23
            except PortableFault as value_24:
                value_20 = value_24
                value_21 = None
            value_25 = local_t2p_l53_5fc9cb59f5_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
            value_28 = value_27 + 1.0
            if value_20 is not None:
                raise value_20
            value_21._cell(1).value = value_28
            value_29 = local_t2p_l55_88de113ff7_14
            value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
            return value_30
        else:
            pass
        while True:
            value_31 = True
            if not value_31:
                break
            try:
                value_32 = local_t2p_l55_88de113ff7_14
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l53_5fc9cb59f5_0
                value_35 = fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, value_34, True)
                value_36 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_35))
                    value_37 = len(value_33.cells)
                    value_33.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                    if value_33.capacity != value_36:
                        value_33.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_38 = local_t2p_l53_5fc9cb59f5_0
                value_39 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_38, True)
                value_40 = local_t2p_l53_5fc9cb59f5_0
                value_41 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_40, 44.0, True)
                if value_41:
                    value_42 = None
                    try:
                        value_44 = local_t2p_l53_5fc9cb59f5_0
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_43 = value_45
                    except PortableFault as value_46:
                        value_42 = value_46
                        value_43 = None
                    value_47 = local_t2p_l53_5fc9cb59f5_0
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    value_50 = value_49 + 1.0
                    if value_42 is not None:
                        raise value_42
                    value_43._cell(1).value = value_50
                    raise _Continue()
                else:
                    pass
                value_51 = local_t2p_l53_5fc9cb59f5_0
                value_52 = fn_t2p_rt_json_ts_at_3579____b98e631b41(state, value_51, 93.0, True)
                if value_52:
                    value_53 = None
                    try:
                        value_55 = local_t2p_l53_5fc9cb59f5_0
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_54 = value_56
                    except PortableFault as value_57:
                        value_53 = value_57
                        value_54 = None
                    value_58 = local_t2p_l53_5fc9cb59f5_0
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                    value_61 = value_60 + 1.0
                    if value_53 is not None:
                        raise value_53
                    value_54._cell(1).value = value_61
                    value_62 = local_t2p_l55_88de113ff7_14
                    value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_62, True)
                    return value_63
                else:
                    pass
                value_64 = local_t2p_l53_5fc9cb59f5_0
                value_65 = local_t2p_l53_5fc9cb59f5_0
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                value_68 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_64, value_67, "Expected ',' or ']' after array element", True)
                return value_68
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

_linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706 = False
def fn_t2p_rt_json_ts_internalize_8894____10e2410706(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_internalize_8894____10e2410706"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
    global _linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_json_ts_internalize_8894____10e2410706 = True
    try:
        value_4 = local_t2p_l56_3eec12e389_0
        value_5 = local_t2p_l57_b6d032597d_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5, True)
        local_t2p_l59_1390630493_6 = value_6
        value_8 = local_t2p_l59_1390630493_6
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_11 = local_t2p_l59_1390630493_6
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            value_15 = _storage._copy_f170232bf178d6(value_14, False)
            local_t2p_l60_9f8a8b22eb_15 = value_15
            value_17 = local_t2p_l60_9f8a8b22eb_15
            value_18 = _storage._read_tag_f170232bf178d6(value_17, None)
            value_19 = value_18 == 3
            if value_19:
                value_20 = local_t2p_l59_1390630493_6
                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_20, True)
                local_t2p_l61_2f58a2b6a6_21 = value_21
                local_t2p_l62_b3013a9588_22 = 0.0
                while True:
                    value_24 = local_t2p_l62_b3013a9588_22
                    value_25 = local_t2p_l61_2f58a2b6a6_21
                    value_26 = value_24 < value_25
                    value_27 = value_26
                    if not value_27:
                        break
                    try:
                        value_28 = local_t2p_l59_1390630493_6
                        value_29 = local_t2p_l62_b3013a9588_22
                        local_t2p_l63_db453540ac_29 = value_29
                        value_31 = local_t2p_l63_db453540ac_29
                        value_32 = value_31 == 0.0
                        if value_32:
                            value_33 = "0"
                        else:
                            value_34 = local_t2p_l63_db453540ac_29
                            value_35 = _t2p_float_text(value_34, 64, "Decimal")
                            value_33 = value_35
                        value_36 = value_33
                        value_37 = value_36 + ""
                        value_38 = "" + value_37
                        value_39 = local_t2p_l58_6c79e4146d_2
                        value_40 = fn_t2p_rt_json_ts_revive_9411____704c945da0(state, value_28, value_38, value_39, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_41 = local_t2p_l62_b3013a9588_22
                        value_42 = value_41 + 1.0
                        local_t2p_l62_b3013a9588_22 = value_42
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                value_43 = local_t2p_l59_1390630493_6
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_43, True)
                local_t2p_l64_adcd6ff785_44 = value_44
                local_t2p_l65_f9c133897b_45 = 0.0
                while True:
                    value_47 = local_t2p_l65_f9c133897b_45
                    value_48 = local_t2p_l64_adcd6ff785_44
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_47 < value_52
                    value_54 = value_53
                    if not value_54:
                        break
                    try:
                        value_55 = local_t2p_l59_1390630493_6
                        value_56 = local_t2p_l64_adcd6ff785_44
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = local_t2p_l65_f9c133897b_45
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
                        value_62 = local_t2p_l58_6c79e4146d_2
                        value_63 = fn_t2p_rt_json_ts_revive_9411____704c945da0(state, value_55, value_61, value_62, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_64 = local_t2p_l65_f9c133897b_45
                        value_65 = value_64 + 1.0
                        local_t2p_l65_f9c133897b_45 = value_65
                    except _Continue:
                        continue
                    except _Break:
                        break
        else:
            pass
        value_66 = local_t2p_l58_6c79e4146d_2
        value_67 = local_t2p_l56_3eec12e389_0
        value_68 = local_t2p_l57_b6d032597d_1
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l59_1390630493_6
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_71, value_73], 2)
        local_t2p_l66_5e235f308e_74 = _Cell(value_74)
        value_76 = local_t2p_l66_5e235f308e_74
        value_77 = value_76
        value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_66, value_67, value_77, True)
        return value_78
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_revive_9411____704c945da0 = False
def fn_t2p_rt_json_ts_revive_9411____704c945da0(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1, local_t2p_l69_b7c6e616fa_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_revive_9411____704c945da0"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
        local_t2p_l68_7c1e8a52bd_1 = local_t2p_l68_7c1e8a52bd_1._value if not local_t2p_l68_7c1e8a52bd_1._state else local_t2p_l68_7c1e8a52bd_1.get()
        local_t2p_l69_b7c6e616fa_2 = local_t2p_l69_b7c6e616fa_2._value if not local_t2p_l69_b7c6e616fa_2._state else local_t2p_l69_b7c6e616fa_2.get()
    global _linked_fn_t2p_rt_json_ts_revive_9411____704c945da0, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_json_ts_revive_9411____704c945da0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_json_ts_revive_9411____704c945da0 = True
    try:
        value_4 = local_t2p_l67_c324e1f797_0
        value_5 = local_t2p_l68_7c1e8a52bd_1
        value_6 = local_t2p_l69_b7c6e616fa_2
        value_7 = fn_t2p_rt_json_ts_internalize_8894____10e2410706(state, value_4, value_5, value_6, True)
        local_t2p_l70_df915044d4_7 = value_7
        value_9 = local_t2p_l70_df915044d4_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        if value_11:
            value_12 = local_t2p_l67_c324e1f797_0
            value_13 = local_t2p_l68_7c1e8a52bd_1
            value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63(state, value_12, value_13, False, True)
        else:
            value_15 = local_t2p_l67_c324e1f797_0
            value_16 = local_t2p_l68_7c1e8a52bd_1
            value_17 = local_t2p_l70_df915044d4_7
            value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, value_16, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf = False
def fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
    global _linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf = True
    try:
        value_3 = local_t2p_l71_410ee583b3_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l73_0c46b7f83c_6 = _Cell(value_6)
        value_8 = local_t2p_l73_0c46b7f83c_6
        value_9 = value_8
        value_10 = local_t2p_l71_410ee583b3_0
        value_11 = Type_t2p_rt_json_ts_JsonState_1028____e1581794af(value_9, 0.0, value_10)
        local_t2p_l74_dfd2936577_11 = _Cell(value_11)
        value_13 = local_t2p_l74_dfd2936577_11
        value_14 = value_13
        local_t2p_l75_8904cfc5f1_14 = value_14
        value_16 = local_t2p_l75_8904cfc5f1_14
        value_17 = fn_t2p_rt_json_ts_parseValue_6913____1775b35d6b(state, value_16, True)
        local_t2p_l76_7abea40ec6_17 = value_17
        value_19 = local_t2p_l75_8904cfc5f1_14
        value_20 = fn_t2p_rt_json_ts_skipSpace_1327____a934e6720a(state, value_19, True)
        value_21 = local_t2p_l75_8904cfc5f1_14
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
        value_24 = local_t2p_l75_8904cfc5f1_14
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = len(value_27.cells)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = value_23 < value_30
        if value_31:
            value_32 = local_t2p_l75_8904cfc5f1_14
            value_33 = local_t2p_l75_8904cfc5f1_14
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
            value_36 = fn_t2p_rt_json_ts_unexpected_2468____b67e19737d(state, value_32, value_35, "after JSON", True)
            return value_36
        else:
            pass
        value_37 = local_t2p_l72_8a8b358134_1
        value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_37, True)
        value_39 = not (value_38)
        if value_39:
            value_40 = local_t2p_l76_7abea40ec6_17
            return value_40
        else:
            pass
        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l77_93acd82ba8_41 = value_41
        value_43 = local_t2p_l77_93acd82ba8_41
        value_44 = local_t2p_l76_7abea40ec6_17
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "", value_44, True)
        value_46 = local_t2p_l77_93acd82ba8_41
        value_47 = local_t2p_l72_8a8b358134_1
        value_48 = fn_t2p_rt_json_ts_internalize_8894____10e2410706(state, value_46, "", value_47, True)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031 = False
def fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031"
    if not _by_value:
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
    global _linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031 = True
    try:
        value_3 = local_t2p_l79_e582939d8a_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l79_e582939d8a_1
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
            value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
            value_9 = value_15
        else:
            value_9 = "undefined"
        local_t2p_l80_57d75c6e32_15 = value_9
        value_17 = local_t2p_l80_57d75c6e32_15
        value_18 = local_t2p_l79_e582939d8a_1
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = len(value_19.cells)
        value_21 = int(value_20) & ((1 << 64) - 1)
        value_22 = float(value_21)
        value_23 = value_22 > 1.0
        if value_23:
            value_25 = local_t2p_l79_e582939d8a_1
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = 1.0
            if math.isnan(value_27):
                value_27 = 0
            elif math.isinf(value_27):
                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
            else:
                value_27 = int(value_27)
            value_28 = int(value_27) & ((1 << 64) - 1)
            if value_28 < 0 or value_28 >= len(value_26.cells):
                raise PortableFault(1, None)
            value_29 = value_26.cells[value_28]
            value_29 = value_29._value if not value_29._state else value_29.get()
            value_24 = value_29
        else:
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = value_30
        value_31 = fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, value_17, value_24, True)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_write_10474____4f12da48e7"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
    try:
        value_3 = local_t2p_l82_620cd159b2_1
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l83_8862fa430a_6 = _Cell(value_6)
        value_8 = local_t2p_l83_8862fa430a_6
        value_9 = value_8
        local_t2p_l84_b80febd6a6_9 = value_9
        local_t2p_l85_d19e62c43f_10 = 0.0
        while True:
            value_12 = local_t2p_l85_d19e62c43f_10
            value_13 = local_t2p_l84_b80febd6a6_9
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
                value_20 = local_t2p_l81_ac80d6242e_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l84_b80febd6a6_9
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l85_d19e62c43f_10
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = value_23.capacity
                try:
                    value_23.cells.append(_Cell(value_29))
                    value_31 = len(value_23.cells)
                    value_23.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                    if value_23.capacity != value_30:
                        value_23.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l85_d19e62c43f_10
                value_33 = value_32 + 1.0
                local_t2p_l85_d19e62c43f_10 = value_33
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_quote_10653____5488c711e7(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_quote_10653____5488c711e7"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
    try:
        value_3 = local_t2p_l86_e42fdd540d_0
        value_4 = local_t2p_l87_b8501ed3b0_1
        value_5 = value_4.encode('utf-16-le')
        def value_6(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_7 = value_6(value_5)
        local_t2p_l88_53a4f681e3_7 = _Cell(value_7)
        value_9 = local_t2p_l88_53a4f681e3_7
        value_10 = value_9
        value_11 = fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c(state, value_3, value_10, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c"
    if not _by_value:
        local_t2p_l89_8ab40717a2_0 = local_t2p_l89_8ab40717a2_0._value if not local_t2p_l89_8ab40717a2_0._state else local_t2p_l89_8ab40717a2_0.get()
        local_t2p_l90_7eadb0def4_1 = local_t2p_l90_7eadb0def4_1._value if not local_t2p_l90_7eadb0def4_1._state else local_t2p_l90_7eadb0def4_1.get()
    try:
        value_3 = state.global_t2p_rt_json_ts_hexDigits_10612____1579b10a8b
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l91_73f9084c56_6 = _Cell(value_6)
        value_8 = local_t2p_l91_73f9084c56_6
        value_9 = value_8
        local_t2p_l92_887e886a3b_9 = value_9
        value_11 = local_t2p_l89_8ab40717a2_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = value_14.capacity
        try:
            value_14.cells.append(_Cell(34.0))
            value_16 = len(value_14.cells)
            value_14.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
            if value_14.capacity != value_15:
                value_14.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        local_t2p_l93_bae8f70828_16 = 0.0
        while True:
            value_18 = local_t2p_l93_bae8f70828_16
            value_19 = local_t2p_l90_7eadb0def4_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l90_7eadb0def4_1
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l93_bae8f70828_16
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                local_t2p_l94_457d2acd90_31 = value_31
                value_33 = local_t2p_l94_457d2acd90_31
                value_34 = value_33 == 34.0
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l94_457d2acd90_31
                    value_37 = value_36 == 92.0
                    value_35 = value_37
                if value_35:
                    value_38 = local_t2p_l89_8ab40717a2_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = value_41.capacity
                    try:
                        value_41.cells.append(_Cell(92.0))
                        value_43 = len(value_41.cells)
                        value_41.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                        if value_41.capacity != value_42:
                            value_41.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_44 = local_t2p_l89_8ab40717a2_0
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l94_457d2acd90_31
                    value_49 = value_47.capacity
                    try:
                        value_47.cells.append(_Cell(value_48))
                        value_50 = len(value_47.cells)
                        value_47.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                        if value_47.capacity != value_49:
                            value_47.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_51 = local_t2p_l94_457d2acd90_31
                    value_52 = value_51 == 8.0
                    if value_52:
                        value_53 = local_t2p_l89_8ab40717a2_0
                        value_54 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_53, "\\b", True)
                    else:
                        value_55 = local_t2p_l94_457d2acd90_31
                        value_56 = value_55 == 9.0
                        if value_56:
                            value_57 = local_t2p_l89_8ab40717a2_0
                            value_58 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_57, "\\t", True)
                        else:
                            value_59 = local_t2p_l94_457d2acd90_31
                            value_60 = value_59 == 10.0
                            if value_60:
                                value_61 = local_t2p_l89_8ab40717a2_0
                                value_62 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_61, "\\n", True)
                            else:
                                value_63 = local_t2p_l94_457d2acd90_31
                                value_64 = value_63 == 12.0
                                if value_64:
                                    def value_65():
                                        nonlocal local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l93_bae8f70828_16, local_t2p_l94_457d2acd90_31
                                        value_66 = local_t2p_l89_8ab40717a2_0
                                        value_67 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_66, "\\f", True)
                                    value_65()
                                else:
                                    def value_68():
                                        nonlocal local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l93_bae8f70828_16, local_t2p_l94_457d2acd90_31
                                        value_69 = local_t2p_l94_457d2acd90_31
                                        value_70 = value_69 == 13.0
                                        if value_70:
                                            value_71 = local_t2p_l89_8ab40717a2_0
                                            value_72 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_71, "\\r", True)
                                        else:
                                            value_73 = local_t2p_l94_457d2acd90_31
                                            value_74 = value_73 >= 55296.0
                                            value_75 = value_74
                                            if value_74:
                                                value_76 = local_t2p_l94_457d2acd90_31
                                                value_77 = value_76 <= 57343.0
                                                value_75 = value_77
                                            if value_75:
                                                value_78 = local_t2p_l94_457d2acd90_31
                                                value_79 = value_78 <= 56319.0
                                                value_80 = value_79
                                                if value_79:
                                                    value_81 = local_t2p_l93_bae8f70828_16
                                                    value_82 = value_81 + 1.0
                                                    value_83 = local_t2p_l90_7eadb0def4_1
                                                    if value_83 is None:
                                                        raise PortableFault(1, None)
                                                    value_84 = value_83._value if not value_83._state else value_83.get()
                                                    value_85 = len(value_84.cells)
                                                    value_86 = int(value_85) & ((1 << 64) - 1)
                                                    value_87 = float(value_86)
                                                    value_88 = value_82 < value_87
                                                    value_80 = value_88
                                                value_89 = value_80
                                                if value_80:
                                                    value_90 = local_t2p_l90_7eadb0def4_1
                                                    if value_90 is None:
                                                        raise PortableFault(1, None)
                                                    value_91 = value_90._value if not value_90._state else value_90.get()
                                                    value_92 = local_t2p_l93_bae8f70828_16
                                                    value_93 = value_92 + 1.0
                                                    value_94 = value_93
                                                    if math.isnan(value_94):
                                                        value_94 = 0
                                                    elif math.isinf(value_94):
                                                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                    else:
                                                        value_94 = int(value_94)
                                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                                    if value_95 < 0 or value_95 >= len(value_91.cells):
                                                        raise PortableFault(1, None)
                                                    value_96 = value_91.cells[value_95]
                                                    value_96 = value_96._value if not value_96._state else value_96.get()
                                                    value_97 = value_96 >= 56320.0
                                                    value_89 = value_97
                                                value_98 = value_89
                                                if value_89:
                                                    value_99 = local_t2p_l90_7eadb0def4_1
                                                    if value_99 is None:
                                                        raise PortableFault(1, None)
                                                    value_100 = value_99._value if not value_99._state else value_99.get()
                                                    value_101 = local_t2p_l93_bae8f70828_16
                                                    value_102 = value_101 + 1.0
                                                    value_103 = value_102
                                                    if math.isnan(value_103):
                                                        value_103 = 0
                                                    elif math.isinf(value_103):
                                                        value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                                    else:
                                                        value_103 = int(value_103)
                                                    value_104 = int(value_103) & ((1 << 64) - 1)
                                                    if value_104 < 0 or value_104 >= len(value_100.cells):
                                                        raise PortableFault(1, None)
                                                    value_105 = value_100.cells[value_104]
                                                    value_105 = value_105._value if not value_105._state else value_105.get()
                                                    value_106 = value_105 <= 57343.0
                                                    value_98 = value_106
                                                if value_98:
                                                    value_107 = local_t2p_l89_8ab40717a2_0
                                                    if value_107 is None:
                                                        raise PortableFault(1, None)
                                                    value_108 = value_107._value if not value_107._state else value_107.get()
                                                    value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                                                    if value_109 is None:
                                                        raise PortableFault(1, None)
                                                    value_110 = value_109._value if not value_109._state else value_109.get()
                                                    value_111 = local_t2p_l94_457d2acd90_31
                                                    value_112 = value_110.capacity
                                                    try:
                                                        value_110.cells.append(_Cell(value_111))
                                                        value_113 = len(value_110.cells)
                                                        value_110.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                                                        if value_110.capacity != value_112:
                                                            value_110.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                    value_114 = local_t2p_l93_bae8f70828_16
                                                    value_115 = value_114 + 1.0
                                                    local_t2p_l93_bae8f70828_16 = value_115
                                                    value_116 = local_t2p_l89_8ab40717a2_0
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116._value if not value_116._state else value_116.get()
                                                    value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                                                    if value_118 is None:
                                                        raise PortableFault(1, None)
                                                    value_119 = value_118._value if not value_118._state else value_118.get()
                                                    value_120 = local_t2p_l90_7eadb0def4_1
                                                    if value_120 is None:
                                                        raise PortableFault(1, None)
                                                    value_121 = value_120._value if not value_120._state else value_120.get()
                                                    value_122 = local_t2p_l93_bae8f70828_16
                                                    value_123 = value_122
                                                    if math.isnan(value_123):
                                                        value_123 = 0
                                                    elif math.isinf(value_123):
                                                        value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                                    else:
                                                        value_123 = int(value_123)
                                                    value_124 = int(value_123) & ((1 << 64) - 1)
                                                    if value_124 < 0 or value_124 >= len(value_121.cells):
                                                        raise PortableFault(1, None)
                                                    value_125 = value_121.cells[value_124]
                                                    value_125 = value_125._value if not value_125._state else value_125.get()
                                                    value_126 = value_119.capacity
                                                    try:
                                                        value_119.cells.append(_Cell(value_125))
                                                        value_127 = len(value_119.cells)
                                                        value_119.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                                                        if value_119.capacity != value_126:
                                                            value_119.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                else:
                                                    value_128 = local_t2p_l89_8ab40717a2_0
                                                    value_129 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_128, "\\ud", True)
                                                    value_130 = local_t2p_l89_8ab40717a2_0
                                                    if value_130 is None:
                                                        raise PortableFault(1, None)
                                                    value_131 = value_130._value if not value_130._state else value_130.get()
                                                    value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                                    if value_132 is None:
                                                        raise PortableFault(1, None)
                                                    value_133 = value_132._value if not value_132._state else value_132.get()
                                                    value_134 = local_t2p_l92_887e886a3b_9
                                                    if value_134 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134._value if not value_134._state else value_134.get()
                                                    value_136 = local_t2p_l94_457d2acd90_31
                                                    if 4096.0 == 0.0:
                                                        value_137 = float('nan')
                                                    else:
                                                        try:
                                                            value_137 = math.fmod(value_136, 4096.0)
                                                        except ValueError:
                                                            value_137 = float('nan')
                                                    value_138 = local_t2p_l94_457d2acd90_31
                                                    if 256.0 == 0.0:
                                                        value_139 = float('nan')
                                                    else:
                                                        try:
                                                            value_139 = math.fmod(value_138, 256.0)
                                                        except ValueError:
                                                            value_139 = float('nan')
                                                    value_140 = value_137 - value_139
                                                    if 256.0 == 0.0:
                                                        value_141 = float('nan') if value_140 == 0.0 or math.isnan(value_140) else math.copysign(float('inf'), value_140 * math.copysign(1.0, 256.0))
                                                    else:
                                                        value_141 = value_140 / 256.0
                                                    value_142 = value_141
                                                    if math.isnan(value_142):
                                                        value_142 = 0
                                                    elif math.isinf(value_142):
                                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                                    else:
                                                        value_142 = int(value_142)
                                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                                    if value_143 < 0 or value_143 >= len(value_135.cells):
                                                        raise PortableFault(1, None)
                                                    value_144 = value_135.cells[value_143]
                                                    value_144 = value_144._value if not value_144._state else value_144.get()
                                                    value_145 = value_133.capacity
                                                    try:
                                                        value_133.cells.append(_Cell(value_144))
                                                        value_146 = len(value_133.cells)
                                                        value_133.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                                                        if value_133.capacity != value_145:
                                                            value_133.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                    value_147 = local_t2p_l89_8ab40717a2_0
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147._value if not value_147._state else value_147.get()
                                                    value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                                    if value_149 is None:
                                                        raise PortableFault(1, None)
                                                    value_150 = value_149._value if not value_149._state else value_149.get()
                                                    value_151 = local_t2p_l92_887e886a3b_9
                                                    if value_151 is None:
                                                        raise PortableFault(1, None)
                                                    value_152 = value_151._value if not value_151._state else value_151.get()
                                                    value_153 = local_t2p_l94_457d2acd90_31
                                                    if 256.0 == 0.0:
                                                        value_154 = float('nan')
                                                    else:
                                                        try:
                                                            value_154 = math.fmod(value_153, 256.0)
                                                        except ValueError:
                                                            value_154 = float('nan')
                                                    value_155 = local_t2p_l94_457d2acd90_31
                                                    if 16.0 == 0.0:
                                                        value_156 = float('nan')
                                                    else:
                                                        try:
                                                            value_156 = math.fmod(value_155, 16.0)
                                                        except ValueError:
                                                            value_156 = float('nan')
                                                    value_157 = value_154 - value_156
                                                    if 16.0 == 0.0:
                                                        value_158 = float('nan') if value_157 == 0.0 or math.isnan(value_157) else math.copysign(float('inf'), value_157 * math.copysign(1.0, 16.0))
                                                    else:
                                                        value_158 = value_157 / 16.0
                                                    value_159 = value_158
                                                    if math.isnan(value_159):
                                                        value_159 = 0
                                                    elif math.isinf(value_159):
                                                        value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                                    else:
                                                        value_159 = int(value_159)
                                                    value_160 = int(value_159) & ((1 << 64) - 1)
                                                    if value_160 < 0 or value_160 >= len(value_152.cells):
                                                        raise PortableFault(1, None)
                                                    value_161 = value_152.cells[value_160]
                                                    value_161 = value_161._value if not value_161._state else value_161.get()
                                                    value_162 = value_150.capacity
                                                    try:
                                                        value_150.cells.append(_Cell(value_161))
                                                        value_163 = len(value_150.cells)
                                                        value_150.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                                                        if value_150.capacity != value_162:
                                                            value_150.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                    value_164 = local_t2p_l89_8ab40717a2_0
                                                    if value_164 is None:
                                                        raise PortableFault(1, None)
                                                    value_165 = value_164._value if not value_164._state else value_164.get()
                                                    value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                                                    if value_166 is None:
                                                        raise PortableFault(1, None)
                                                    value_167 = value_166._value if not value_166._state else value_166.get()
                                                    value_168 = local_t2p_l92_887e886a3b_9
                                                    if value_168 is None:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168._value if not value_168._state else value_168.get()
                                                    value_170 = local_t2p_l94_457d2acd90_31
                                                    if 16.0 == 0.0:
                                                        value_171 = float('nan')
                                                    else:
                                                        try:
                                                            value_171 = math.fmod(value_170, 16.0)
                                                        except ValueError:
                                                            value_171 = float('nan')
                                                    value_172 = value_171
                                                    if math.isnan(value_172):
                                                        value_172 = 0
                                                    elif math.isinf(value_172):
                                                        value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                                                    else:
                                                        value_172 = int(value_172)
                                                    value_173 = int(value_172) & ((1 << 64) - 1)
                                                    if value_173 < 0 or value_173 >= len(value_169.cells):
                                                        raise PortableFault(1, None)
                                                    value_174 = value_169.cells[value_173]
                                                    value_174 = value_174._value if not value_174._state else value_174.get()
                                                    value_175 = value_167.capacity
                                                    try:
                                                        value_167.cells.append(_Cell(value_174))
                                                        value_176 = len(value_167.cells)
                                                        value_167.capacity = value_175 if value_176 <= value_175 else max(value_176, max(1, value_175 * 2))
                                                        if value_167.capacity != value_175:
                                                            value_167.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            else:
                                                value_177 = local_t2p_l94_457d2acd90_31
                                                value_178 = value_177 < 32.0
                                                if value_178:
                                                    value_179 = local_t2p_l89_8ab40717a2_0
                                                    value_180 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_179, "\\u00", True)
                                                    value_181 = local_t2p_l89_8ab40717a2_0
                                                    if value_181 is None:
                                                        raise PortableFault(1, None)
                                                    value_182 = value_181._value if not value_181._state else value_181.get()
                                                    value_183 = (value_182._fields[0].get() if value_182._addressed & (1 << 0) else value_182._fields[0])
                                                    if value_183 is None:
                                                        raise PortableFault(1, None)
                                                    value_184 = value_183._value if not value_183._state else value_183.get()
                                                    value_185 = local_t2p_l92_887e886a3b_9
                                                    if value_185 is None:
                                                        raise PortableFault(1, None)
                                                    value_186 = value_185._value if not value_185._state else value_185.get()
                                                    value_187 = local_t2p_l94_457d2acd90_31
                                                    value_188 = local_t2p_l94_457d2acd90_31
                                                    if 16.0 == 0.0:
                                                        value_189 = float('nan')
                                                    else:
                                                        try:
                                                            value_189 = math.fmod(value_188, 16.0)
                                                        except ValueError:
                                                            value_189 = float('nan')
                                                    value_190 = value_187 - value_189
                                                    if 16.0 == 0.0:
                                                        value_191 = float('nan') if value_190 == 0.0 or math.isnan(value_190) else math.copysign(float('inf'), value_190 * math.copysign(1.0, 16.0))
                                                    else:
                                                        value_191 = value_190 / 16.0
                                                    value_192 = value_191
                                                    if math.isnan(value_192):
                                                        value_192 = 0
                                                    elif math.isinf(value_192):
                                                        value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                                    else:
                                                        value_192 = int(value_192)
                                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                                    if value_193 < 0 or value_193 >= len(value_186.cells):
                                                        raise PortableFault(1, None)
                                                    value_194 = value_186.cells[value_193]
                                                    value_194 = value_194._value if not value_194._state else value_194.get()
                                                    value_195 = value_184.capacity
                                                    try:
                                                        value_184.cells.append(_Cell(value_194))
                                                        value_196 = len(value_184.cells)
                                                        value_184.capacity = value_195 if value_196 <= value_195 else max(value_196, max(1, value_195 * 2))
                                                        if value_184.capacity != value_195:
                                                            value_184.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                    value_197 = local_t2p_l89_8ab40717a2_0
                                                    if value_197 is None:
                                                        raise PortableFault(1, None)
                                                    value_198 = value_197._value if not value_197._state else value_197.get()
                                                    value_199 = (value_198._fields[0].get() if value_198._addressed & (1 << 0) else value_198._fields[0])
                                                    if value_199 is None:
                                                        raise PortableFault(1, None)
                                                    value_200 = value_199._value if not value_199._state else value_199.get()
                                                    value_201 = local_t2p_l92_887e886a3b_9
                                                    if value_201 is None:
                                                        raise PortableFault(1, None)
                                                    value_202 = value_201._value if not value_201._state else value_201.get()
                                                    value_203 = local_t2p_l94_457d2acd90_31
                                                    if 16.0 == 0.0:
                                                        value_204 = float('nan')
                                                    else:
                                                        try:
                                                            value_204 = math.fmod(value_203, 16.0)
                                                        except ValueError:
                                                            value_204 = float('nan')
                                                    value_205 = value_204
                                                    if math.isnan(value_205):
                                                        value_205 = 0
                                                    elif math.isinf(value_205):
                                                        value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                                                    else:
                                                        value_205 = int(value_205)
                                                    value_206 = int(value_205) & ((1 << 64) - 1)
                                                    if value_206 < 0 or value_206 >= len(value_202.cells):
                                                        raise PortableFault(1, None)
                                                    value_207 = value_202.cells[value_206]
                                                    value_207 = value_207._value if not value_207._state else value_207.get()
                                                    value_208 = value_200.capacity
                                                    try:
                                                        value_200.cells.append(_Cell(value_207))
                                                        value_209 = len(value_200.cells)
                                                        value_200.capacity = value_208 if value_209 <= value_208 else max(value_209, max(1, value_208 * 2))
                                                        if value_200.capacity != value_208:
                                                            value_200.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                else:
                                                    value_210 = local_t2p_l89_8ab40717a2_0
                                                    if value_210 is None:
                                                        raise PortableFault(1, None)
                                                    value_211 = value_210._value if not value_210._state else value_210.get()
                                                    value_212 = (value_211._fields[0].get() if value_211._addressed & (1 << 0) else value_211._fields[0])
                                                    if value_212 is None:
                                                        raise PortableFault(1, None)
                                                    value_213 = value_212._value if not value_212._state else value_212.get()
                                                    value_214 = local_t2p_l94_457d2acd90_31
                                                    value_215 = value_213.capacity
                                                    try:
                                                        value_213.cells.append(_Cell(value_214))
                                                        value_216 = len(value_213.cells)
                                                        value_213.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                                                        if value_213.capacity != value_215:
                                                            value_213.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                    value_68()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_217 = local_t2p_l93_bae8f70828_16
                value_218 = value_217 + 1.0
                local_t2p_l93_bae8f70828_16 = value_218
            except _Continue:
                continue
            except _Break:
                break
        value_219 = local_t2p_l89_8ab40717a2_0
        if value_219 is None:
            raise PortableFault(1, None)
        value_220 = value_219._value if not value_219._state else value_219.get()
        value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
        if value_221 is None:
            raise PortableFault(1, None)
        value_222 = value_221._value if not value_221._state else value_221.get()
        value_223 = value_222.capacity
        try:
            value_222.cells.append(_Cell(34.0))
            value_224 = len(value_222.cells)
            value_222.capacity = value_223 if value_224 <= value_223 else max(value_224, max(1, value_223 * 2))
            if value_222.capacity != value_223:
                value_222.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870 = False
def fn_t2p_rt_json_ts_constructorName_11818____938de3b870(state, local_t2p_l95_83189293b8_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_json_ts_constructorName_11818____938de3b870"
    if not _by_value:
        local_t2p_l95_83189293b8_0 = local_t2p_l95_83189293b8_0._value if not local_t2p_l95_83189293b8_0._state else local_t2p_l95_83189293b8_0.get()
    global _linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_json_ts_constructorName_11818____938de3b870 = True
    try:
        value_2 = local_t2p_l95_83189293b8_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "constructor", True)
        local_t2p_l96_15cb31a92e_3 = value_3
        value_5 = local_t2p_l96_15cb31a92e_3
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_8 = local_t2p_l96_15cb31a92e_3
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
            value_12 = _storage._copy_f170232bf178d6(value_11, False)
            local_t2p_l97_710aa6b62f_12 = value_12
            value_14 = local_t2p_l97_710aa6b62f_12
            value_15 = _storage._read_tag_f170232bf178d6(value_14, None)
            value_16 = value_15 == 4
            if value_16:
                value_17 = local_t2p_l97_710aa6b62f_12
                if value_17.tag != 4:
                    raise PortableFault(1, None)
                value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
                return value_18
            else:
                pass
            value_19 = local_t2p_l97_710aa6b62f_12
            value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
            value_21 = value_20 == 5
            if value_21:
                value_22 = local_t2p_l97_710aa6b62f_12
                if value_22.tag != 5:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                return value_23
            else:
                pass
            value_24 = local_t2p_l97_710aa6b62f_12
            value_25 = _storage._read_tag_f170232bf178d6(value_24, None)
            value_26 = value_25 == 10
            if value_26:
                value_27 = local_t2p_l97_710aa6b62f_12
                if value_27.tag != 10:
                    raise PortableFault(1, None)
                value_28 = (value_27._payload[0] if type(value_27._payload) is tuple else value_27._payload[0].get())
                return value_28
            else:
                pass
            value_29 = local_t2p_l97_710aa6b62f_12
            value_30 = _storage._read_tag_f170232bf178d6(value_29, None)
            value_31 = value_30 == 11
            if value_31:
                value_32 = local_t2p_l97_710aa6b62f_12
                if value_32.tag != 11:
                    raise PortableFault(1, None)
                value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
                return value_33
            else:
                pass
        else:
            pass
        return "Object"
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7 = False
def fn_t2p_rt_json_ts_circular_12319____35d54cc8b7(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_circular_12319____35d54cc8b7"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
        local_t2p_l100_b145b592de_2 = local_t2p_l100_b145b592de_2._value if not local_t2p_l100_b145b592de_2._state else local_t2p_l100_b145b592de_2.get()
    global _linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_json_ts_circular_12319____35d54cc8b7 = True
    try:
        local_t2p_l101_11840e347f_3 = 0.0
        local_t2p_l102_cfdbf1cea5_4 = 0.0
        while True:
            value_6 = local_t2p_l102_cfdbf1cea5_4
            value_7 = local_t2p_l98_fb80d8a83a_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_6 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l98_fb80d8a83a_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l102_cfdbf1cea5_4
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = local_t2p_l99_92f082e013_1
                value_25 = _storage._equal_e18b50ad06c684(value_23, value_24)
                if value_25:
                    value_26 = local_t2p_l102_cfdbf1cea5_4
                    local_t2p_l101_11840e347f_3 = value_26
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_27 = local_t2p_l102_cfdbf1cea5_4
                value_28 = value_27 + 1.0
                local_t2p_l102_cfdbf1cea5_4 = value_28
            except _Continue:
                continue
            except _Break:
                break
        value_29 = local_t2p_l98_fb80d8a83a_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = local_t2p_l101_11840e347f_3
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
        value_37 = fn_t2p_rt_json_ts_constructorName_11818____938de3b870(state, value_36, True)
        value_38 = value_37 + "'"
        value_39 = "Converting circular structure to JSON\n    --> starting at object with constructor '" + value_38
        local_t2p_l103_c6600a5705_39 = value_39
        value_41 = local_t2p_l101_11840e347f_3
        value_42 = value_41 + 1.0
        local_t2p_l104_7e36effbcb_42 = value_42
        while True:
            value_44 = local_t2p_l104_7e36effbcb_42
            value_45 = local_t2p_l98_fb80d8a83a_0
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = len(value_48.cells)
            value_50 = int(value_49) & ((1 << 64) - 1)
            value_51 = float(value_50)
            value_52 = value_44 < value_51
            value_53 = value_52
            if not value_53:
                break
            try:
                value_54 = local_t2p_l103_c6600a5705_39
                value_55 = local_t2p_l98_fb80d8a83a_0
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[7].get() if value_56._addressed & (1 << 7) else value_56._fields[7])
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l104_7e36effbcb_42
                value_60 = value_59
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_61 < 0 or value_61 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_62 = value_58.cells[value_61]
                value_62 = value_62._value if not value_62._state else value_62.get()
                value_63 = fn_t2p_rt_json_ts_describeKey_12905____8071582044(state, value_62, True)
                value_64 = "\n    |     " + value_63
                value_65 = local_t2p_l98_fb80d8a83a_0
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = local_t2p_l104_7e36effbcb_42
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
                value_73 = fn_t2p_rt_json_ts_constructorName_11818____938de3b870(state, value_72, True)
                value_74 = value_73 + "'"
                value_75 = " -> object with constructor '" + value_74
                value_76 = value_64 + value_75
                value_77 = value_54 + value_76
                local_t2p_l103_c6600a5705_39 = value_77
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_78 = local_t2p_l104_7e36effbcb_42
                value_79 = value_78 + 1.0
                local_t2p_l104_7e36effbcb_42 = value_79
            except _Continue:
                continue
            except _Break:
                break
        value_80 = local_t2p_l103_c6600a5705_39
        value_81 = local_t2p_l100_b145b592de_2
        value_82 = fn_t2p_rt_json_ts_describeKey_12905____8071582044(state, value_81, True)
        value_83 = value_82 + " closes the circle"
        value_84 = "\n    --- " + value_83
        value_85 = value_80 + value_84
        local_t2p_l103_c6600a5705_39 = value_85
        value_86 = local_t2p_l103_c6600a5705_39
        value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_86, True)
        return value_87
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_json_ts_describeKey_12905____8071582044(state, local_t2p_l105_94afa48e74_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_json_ts_describeKey_12905____8071582044"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
    try:
        value_2 = local_t2p_l105_94afa48e74_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l106_ce297db04e_5 = _Cell(value_5)
        value_7 = local_t2p_l106_ce297db04e_5
        value_8 = value_7
        local_t2p_l107_4e12ac27c8_8 = value_8
        value_10 = local_t2p_l107_4e12ac27c8_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 > 0.0
        local_t2p_l108_d9cd7b3475_15 = value_15
        local_t2p_l109_9cb708f1bd_16 = 0.0
        while True:
            value_18 = local_t2p_l109_9cb708f1bd_16
            value_19 = local_t2p_l107_4e12ac27c8_8
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l107_4e12ac27c8_8
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l109_9cb708f1bd_16
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                value_32 = value_31 < 48.0
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l107_4e12ac27c8_8
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l109_9cb708f1bd_16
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
                    value_40 = value_39 > 57.0
                    value_33 = value_40
                if value_33:
                    local_t2p_l108_d9cd7b3475_15 = False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l109_9cb708f1bd_16
                value_42 = value_41 + 1.0
                local_t2p_l109_9cb708f1bd_16 = value_42
            except _Continue:
                continue
            except _Break:
                break
        value_43 = local_t2p_l108_d9cd7b3475_15
        if value_43:
            value_45 = local_t2p_l105_94afa48e74_0
            value_46 = value_45 + ""
            value_47 = "index " + value_46
            value_44 = value_47
        else:
            value_48 = local_t2p_l105_94afa48e74_0
            value_49 = value_48 + "'"
            value_50 = "property '" + value_49
            value_44 = value_50
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef = False
def fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef"
    if not _by_value:
        local_t2p_l110_ea352cdc7a_0 = local_t2p_l110_ea352cdc7a_0._value if not local_t2p_l110_ea352cdc7a_0._state else local_t2p_l110_ea352cdc7a_0.get()
        local_t2p_l111_90fcc95819_1 = local_t2p_l111_90fcc95819_1._value if not local_t2p_l111_90fcc95819_1._state else local_t2p_l111_90fcc95819_1.get()
        local_t2p_l112_d2555c70f0_2 = local_t2p_l112_d2555c70f0_2._value if not local_t2p_l112_d2555c70f0_2._state else local_t2p_l112_d2555c70f0_2.get()
        local_t2p_l113_2af19f2002_3 = local_t2p_l113_2af19f2002_3._value if not local_t2p_l113_2af19f2002_3._state else local_t2p_l113_2af19f2002_3.get()
    global _linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef = True
    try:
        value_5 = local_t2p_l113_2af19f2002_3
        local_t2p_l114_c1b047f1d0_5 = _Cell(value_5)
        value_7 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
        value_8 = value_7.tag
        value_9 = value_8 == 7
        if value_9:
            value_10 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "toJSON", True)
            local_t2p_l115_7d3eede67d_11 = value_11
            value_13 = local_t2p_l115_7d3eede67d_11
            value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_13, True)
            if value_14:
                value_15 = local_t2p_l115_7d3eede67d_11
                value_16 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                value_17 = local_t2p_l112_d2555c70f0_2
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                value_20 = _Cell(value_19)
                value_21 = _Vector([value_20], 1)
                local_t2p_l116_1b5eaeac14_21 = _Cell(value_21)
                value_23 = local_t2p_l116_1b5eaeac14_21
                value_24 = value_23
                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_15, value_16, value_24, True)
                local_t2p_l114_c1b047f1d0_5._value = value_25
                local_t2p_l114_c1b047f1d0_5._state = 0
            else:
                pass
        else:
            pass
        value_26 = local_t2p_l110_ea352cdc7a_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_28, True)
        if value_29:
            value_30 = local_t2p_l110_ea352cdc7a_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
            value_33 = local_t2p_l111_90fcc95819_1
            value_34 = local_t2p_l112_d2555c70f0_2
            value_35 = value_34
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            value_37 = _Cell(value_36)
            value_38 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_37, value_39], 2)
            local_t2p_l117_eddef7ff3e_40 = _Cell(value_40)
            value_42 = local_t2p_l117_eddef7ff3e_40
            value_43 = value_42
            value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_32, value_33, value_43, True)
            local_t2p_l114_c1b047f1d0_5._value = value_44
            local_t2p_l114_c1b047f1d0_5._state = 0
        else:
            pass
        value_45 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
        value_46 = value_45.tag
        value_47 = value_46 == 7
        if value_47:
            value_48 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
            if value_48.tag != 7:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
            value_52 = _storage._copy_f170232bf178d6(value_51, False)
            local_t2p_l118_0f6ac37989_52 = value_52
            value_54 = local_t2p_l118_0f6ac37989_52
            value_55 = _storage._read_tag_f170232bf178d6(value_54, None)
            value_56 = value_55 == 21
            value_57 = value_56
            if value_56:
                value_58 = local_t2p_l118_0f6ac37989_52
                if value_58.tag != 21:
                    raise PortableFault(1, None)
                value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                value_60 = value_59.tag
                value_61 = value_60 != 6
                value_57 = value_61
            if value_57:
                value_62 = local_t2p_l118_0f6ac37989_52
                if value_62.tag != 21:
                    raise PortableFault(1, None)
                value_63 = (value_62._payload[0] if type(value_62._payload) is tuple else value_62._payload[0].get())
                local_t2p_l114_c1b047f1d0_5._value = value_63
                local_t2p_l114_c1b047f1d0_5._state = 0
            else:
                pass
        else:
            pass
        value_64 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
        value_65 = value_64.tag
        local_t2p_l119_ee62bc8e3f_65 = value_65
        value_67 = local_t2p_l119_ee62bc8e3f_65
        value_68 = value_67 == 1
        if value_68:
            value_69 = local_t2p_l110_ea352cdc7a_0
            value_70 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_69, "null", True)
            return True
        else:
            value_71 = local_t2p_l119_ee62bc8e3f_65
            value_72 = value_71 == 2
            if value_72:
                value_73 = local_t2p_l110_ea352cdc7a_0
                value_74 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                if value_74.tag != 2:
                    raise PortableFault(1, None)
                value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
                if value_75:
                    value_76 = "true"
                else:
                    value_76 = "false"
                value_77 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_73, value_76, True)
                return True
            else:
                value_78 = local_t2p_l119_ee62bc8e3f_65
                value_79 = value_78 == 5
                if value_79:
                    value_80 = local_t2p_l110_ea352cdc7a_0
                    value_81 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                    value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_81, True)
                    value_83 = fn_t2p_rt_json_ts_quoteUnits_10745____ad2ee7bd9c(state, value_80, value_82, True)
                    return True
                else:
                    value_84 = local_t2p_l119_ee62bc8e3f_65
                    value_85 = value_84 == 4
                    if value_85:
                        value_86 = local_t2p_l110_ea352cdc7a_0
                        value_87 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                        if value_87.tag != 4:
                            raise PortableFault(1, None)
                        value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                        value_89 = fn_t2p_rt_json_ts_quote_10653____5488c711e7(state, value_86, value_88, True)
                        return True
                    else:
                        value_90 = local_t2p_l119_ee62bc8e3f_65
                        value_91 = value_90 == 3
                        if value_91:
                            value_92 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                            if value_92.tag != 3:
                                raise PortableFault(1, None)
                            value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
                            value_94 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                            if value_94.tag != 3:
                                raise PortableFault(1, None)
                            value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
                            value_96 = value_93 != value_95
                            value_97 = value_96
                            if not value_96:
                                value_98 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                if value_98.tag != 3:
                                    raise PortableFault(1, None)
                                value_99 = (value_98._payload[0] if type(value_98._payload) is tuple else value_98._payload[0].get())
                                if 0.0 == 0.0:
                                    value_100 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_100 = 1.0 / 0.0
                                value_101 = value_99 == value_100
                                value_97 = value_101
                            value_102 = value_97
                            if not value_97:
                                value_103 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                if value_103.tag != 3:
                                    raise PortableFault(1, None)
                                value_104 = (value_103._payload[0] if type(value_103._payload) is tuple else value_103._payload[0].get())
                                value_105 = -(1.0)
                                if 0.0 == 0.0:
                                    value_106 = float('nan') if value_105 == 0.0 or math.isnan(value_105) else math.copysign(float('inf'), value_105 * math.copysign(1.0, 0.0))
                                else:
                                    value_106 = value_105 / 0.0
                                value_107 = value_104 == value_106
                                value_102 = value_107
                            if value_102:
                                def value_108():
                                    nonlocal local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l119_ee62bc8e3f_65
                                    value_109 = local_t2p_l110_ea352cdc7a_0
                                    value_110 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_109, "null", True)
                                value_108()
                            else:
                                def value_111():
                                    nonlocal local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l119_ee62bc8e3f_65
                                    value_112 = local_t2p_l110_ea352cdc7a_0
                                    value_113 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                    if value_113.tag != 3:
                                        raise PortableFault(1, None)
                                    value_114 = (value_113._payload[0] if type(value_113._payload) is tuple else value_113._payload[0].get())
                                    local_t2p_l120_83e9545801_114 = value_114
                                    value_116 = local_t2p_l120_83e9545801_114
                                    value_117 = value_116 == 0.0
                                    if value_117:
                                        value_118 = "0"
                                    else:
                                        value_119 = local_t2p_l120_83e9545801_114
                                        value_120 = _t2p_float_text(value_119, 64, "Decimal")
                                        value_118 = value_120
                                    value_121 = value_118
                                    value_122 = value_121 + ""
                                    value_123 = "" + value_122
                                    value_124 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_112, value_123, True)
                                value_111()
                            return True
                        else:
                            value_125 = local_t2p_l119_ee62bc8e3f_65
                            value_126 = value_125 == 6
                            value_127 = value_126
                            if not value_126:
                                value_128 = local_t2p_l119_ee62bc8e3f_65
                                value_129 = value_128 == 0
                                value_127 = value_129
                            if value_127:
                                def value_130():
                                    nonlocal local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l119_ee62bc8e3f_65
                                    raise _Return(False)
                                value_130()
                            else:
                                def value_131():
                                    nonlocal local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l119_ee62bc8e3f_65
                                    value_132 = local_t2p_l119_ee62bc8e3f_65
                                    value_133 = value_132 == 8
                                    if value_133:
                                        value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Do not know how to serialize a BigInt", True)
                                        raise _Return(False)
                                    else:
                                        value_135 = local_t2p_l119_ee62bc8e3f_65
                                        value_136 = value_135 == 7
                                        if value_136:
                                            value_137 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                            value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_137, True)
                                            if value_138:
                                                raise _Return(False)
                                            else:
                                                pass
                                            local_t2p_l121_e79894b9e9_138 = 0.0
                                            while True:
                                                value_140 = local_t2p_l121_e79894b9e9_138
                                                value_141 = local_t2p_l110_ea352cdc7a_0
                                                if value_141 is None:
                                                    raise PortableFault(1, None)
                                                value_142 = value_141._value if not value_141._state else value_141.get()
                                                value_143 = (value_142._fields[6].get() if value_142._addressed & (1 << 6) else value_142._fields[6])
                                                if value_143 is None:
                                                    raise PortableFault(1, None)
                                                value_144 = value_143._value if not value_143._state else value_143.get()
                                                value_145 = len(value_144.cells)
                                                value_146 = int(value_145) & ((1 << 64) - 1)
                                                value_147 = float(value_146)
                                                value_148 = value_140 < value_147
                                                value_149 = value_148
                                                if not value_149:
                                                    break
                                                try:
                                                    value_150 = local_t2p_l110_ea352cdc7a_0
                                                    if value_150 is None:
                                                        raise PortableFault(1, None)
                                                    value_151 = value_150._value if not value_150._state else value_150.get()
                                                    value_152 = (value_151._fields[6].get() if value_151._addressed & (1 << 6) else value_151._fields[6])
                                                    if value_152 is None:
                                                        raise PortableFault(1, None)
                                                    value_153 = value_152._value if not value_152._state else value_152.get()
                                                    value_154 = local_t2p_l121_e79894b9e9_138
                                                    value_155 = value_154
                                                    if math.isnan(value_155):
                                                        value_155 = 0
                                                    elif math.isinf(value_155):
                                                        value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                                    else:
                                                        value_155 = int(value_155)
                                                    value_156 = int(value_155) & ((1 << 64) - 1)
                                                    if value_156 < 0 or value_156 >= len(value_153.cells):
                                                        raise PortableFault(1, None)
                                                    value_157 = value_153.cells[value_156]
                                                    value_157 = value_157._value if not value_157._state else value_157.get()
                                                    value_158 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                                    value_159 = _storage._equal_e18b50ad06c684(value_157, value_158)
                                                    if value_159:
                                                        value_160 = local_t2p_l110_ea352cdc7a_0
                                                        value_161 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                                        value_162 = local_t2p_l112_d2555c70f0_2
                                                        value_163 = fn_t2p_rt_json_ts_circular_12319____35d54cc8b7(state, value_160, value_161, value_162, True)
                                                        raise _Return(False)
                                                    else:
                                                        pass
                                                except _Continue:
                                                    pass
                                                except _Break:
                                                    break
                                                try:
                                                    value_164 = local_t2p_l121_e79894b9e9_138
                                                    value_165 = value_164 + 1.0
                                                    local_t2p_l121_e79894b9e9_138 = value_165
                                                except _Continue:
                                                    continue
                                                except _Break:
                                                    break
                                            value_166 = local_t2p_l110_ea352cdc7a_0
                                            if value_166 is None:
                                                raise PortableFault(1, None)
                                            value_167 = value_166._value if not value_166._state else value_166.get()
                                            value_168 = (value_167._fields[6].get() if value_167._addressed & (1 << 6) else value_167._fields[6])
                                            if value_168 is None:
                                                raise PortableFault(1, None)
                                            value_169 = value_168._value if not value_168._state else value_168.get()
                                            value_170 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                            value_171 = value_169.capacity
                                            try:
                                                value_169.cells.append(_Cell(value_170))
                                                value_172 = len(value_169.cells)
                                                value_169.capacity = value_171 if value_172 <= value_171 else max(value_172, max(1, value_171 * 2))
                                                if value_169.capacity != value_171:
                                                    value_169.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                            value_173 = local_t2p_l110_ea352cdc7a_0
                                            if value_173 is None:
                                                raise PortableFault(1, None)
                                            value_174 = value_173._value if not value_173._state else value_173.get()
                                            value_175 = (value_174._fields[7].get() if value_174._addressed & (1 << 7) else value_174._fields[7])
                                            if value_175 is None:
                                                raise PortableFault(1, None)
                                            value_176 = value_175._value if not value_175._state else value_175.get()
                                            value_177 = local_t2p_l112_d2555c70f0_2
                                            value_178 = value_176.capacity
                                            try:
                                                value_176.cells.append(_Cell(value_177))
                                                value_179 = len(value_176.cells)
                                                value_176.capacity = value_178 if value_179 <= value_178 else max(value_179, max(1, value_178 * 2))
                                                if value_176.capacity != value_178:
                                                    value_176.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                            value_180 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                            if value_180.tag != 7:
                                                raise PortableFault(1, None)
                                            value_181 = (value_180._payload[0] if type(value_180._payload) is tuple else value_180._payload[0].get())
                                            if value_181 is None:
                                                raise PortableFault(1, None)
                                            value_182 = value_181._value if not value_181._state else value_181.get()
                                            value_183 = (value_182._fields[6].get() if value_182._addressed & (1 << 6) else value_182._fields[6])
                                            value_184 = _storage._read_tag_f170232bf178d6(value_183, None)
                                            value_185 = value_184 == 3
                                            if value_185:
                                                value_186 = local_t2p_l110_ea352cdc7a_0
                                                value_187 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                                value_188 = fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53(state, value_186, value_187, True)
                                            else:
                                                value_189 = local_t2p_l110_ea352cdc7a_0
                                                value_190 = local_t2p_l114_c1b047f1d0_5._value if not local_t2p_l114_c1b047f1d0_5._state else local_t2p_l114_c1b047f1d0_5.get()
                                                value_191 = fn_t2p_rt_json_ts_serializeObject_14844____694b72764f(state, value_189, value_190, True)
                                            value_192 = local_t2p_l110_ea352cdc7a_0
                                            if value_192 is None:
                                                raise PortableFault(1, None)
                                            value_193 = value_192._value if not value_192._state else value_192.get()
                                            value_194 = (value_193._fields[6].get() if value_193._addressed & (1 << 6) else value_193._fields[6])
                                            if value_194 is None:
                                                raise PortableFault(1, None)
                                            value_195 = value_194._value if not value_194._state else value_194.get()
                                            value_196 = len(value_195.cells)
                                            value_197 = int(value_196) & ((1 << 64) - 1)
                                            value_198 = value_197 > 0
                                            if value_198:
                                                value_199 = local_t2p_l110_ea352cdc7a_0
                                                if value_199 is None:
                                                    raise PortableFault(1, None)
                                                value_200 = value_199._value if not value_199._state else value_199.get()
                                                value_201 = (value_200._fields[6].get() if value_200._addressed & (1 << 6) else value_200._fields[6])
                                                value_202 = local_t2p_l110_ea352cdc7a_0
                                                if value_202 is None:
                                                    raise PortableFault(1, None)
                                                value_203 = value_202._value if not value_202._state else value_202.get()
                                                value_204 = (value_203._fields[6].get() if value_203._addressed & (1 << 6) else value_203._fields[6])
                                                if value_204 is None:
                                                    raise PortableFault(1, None)
                                                value_205 = value_204._value if not value_204._state else value_204.get()
                                                value_206 = len(value_205.cells)
                                                value_207 = int(value_206) & ((1 << 64) - 1)
                                                value_208 = value_207 - 1
                                                value_209 = int(value_208) & ((1 << 64) - 1)
                                                if value_201 is None:
                                                    raise PortableFault(1, None)
                                                value_210 = value_201._value if not value_201._state else value_201.get()
                                                if value_209 < 0 or value_209 > len(value_210.cells):
                                                    raise PortableFault(1, None)
                                                for value_211 in value_210.cells[value_209:]:
                                                    value_211.clear()
                                                del value_210.cells[value_209:]
                                            else:
                                                pass
                                            value_212 = local_t2p_l110_ea352cdc7a_0
                                            if value_212 is None:
                                                raise PortableFault(1, None)
                                            value_213 = value_212._value if not value_212._state else value_212.get()
                                            value_214 = (value_213._fields[7].get() if value_213._addressed & (1 << 7) else value_213._fields[7])
                                            if value_214 is None:
                                                raise PortableFault(1, None)
                                            value_215 = value_214._value if not value_214._state else value_214.get()
                                            value_216 = len(value_215.cells)
                                            value_217 = int(value_216) & ((1 << 64) - 1)
                                            value_218 = value_217 > 0
                                            if value_218:
                                                value_219 = local_t2p_l110_ea352cdc7a_0
                                                if value_219 is None:
                                                    raise PortableFault(1, None)
                                                value_220 = value_219._value if not value_219._state else value_219.get()
                                                value_221 = (value_220._fields[7].get() if value_220._addressed & (1 << 7) else value_220._fields[7])
                                                value_222 = local_t2p_l110_ea352cdc7a_0
                                                if value_222 is None:
                                                    raise PortableFault(1, None)
                                                value_223 = value_222._value if not value_222._state else value_222.get()
                                                value_224 = (value_223._fields[7].get() if value_223._addressed & (1 << 7) else value_223._fields[7])
                                                if value_224 is None:
                                                    raise PortableFault(1, None)
                                                value_225 = value_224._value if not value_224._state else value_224.get()
                                                value_226 = len(value_225.cells)
                                                value_227 = int(value_226) & ((1 << 64) - 1)
                                                value_228 = value_227 - 1
                                                value_229 = int(value_228) & ((1 << 64) - 1)
                                                if value_221 is None:
                                                    raise PortableFault(1, None)
                                                value_230 = value_221._value if not value_221._state else value_221.get()
                                                if value_229 < 0 or value_229 > len(value_230.cells):
                                                    raise PortableFault(1, None)
                                                for value_231 in value_230.cells[value_229:]:
                                                    value_231.clear()
                                                del value_230.cells[value_229:]
                                            else:
                                                pass
                                            raise _Return(True)
                                        else:
                                            pass
                                value_131()
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f = False
def fn_t2p_rt_json_ts_serializeObject_14844____694b72764f(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_serializeObject_14844____694b72764f"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
        local_t2p_l123_b768544202_1 = local_t2p_l123_b768544202_1._value if not local_t2p_l123_b768544202_1._state else local_t2p_l123_b768544202_1.get()
    global _linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_json_ts_serializeObject_14844____694b72764f = True
    try:
        value_3 = local_t2p_l122_6062ad4e09_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        local_t2p_l124_90f030d837_5 = value_5
        value_7 = None
        try:
            value_9 = local_t2p_l122_6062ad4e09_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = local_t2p_l122_6062ad4e09_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        value_15 = local_t2p_l122_6062ad4e09_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
        value_18 = value_14 + value_17
        if value_7 is not None:
            raise value_7
        value_8._cell(1).value = value_18
        value_19 = local_t2p_l122_6062ad4e09_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
        if value_21:
            value_23 = local_t2p_l122_6062ad4e09_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
            value_22 = value_25
        else:
            value_26 = local_t2p_l123_b768544202_1
            value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_26, True)
            value_22 = value_27
        local_t2p_l125_dfc203f750_27 = value_22
        local_t2p_l126_a538c967b7_28 = False
        value_30 = local_t2p_l122_6062ad4e09_0
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = value_33.capacity
        try:
            value_33.cells.append(_Cell(123.0))
            value_35 = len(value_33.cells)
            value_33.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
            if value_33.capacity != value_34:
                value_33.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        local_t2p_l127_ca7e0756c7_35 = 0.0
        while True:
            value_37 = local_t2p_l127_ca7e0756c7_35
            value_38 = local_t2p_l125_dfc203f750_27
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = len(value_39.cells)
            value_41 = int(value_40) & ((1 << 64) - 1)
            value_42 = float(value_41)
            value_43 = value_37 < value_42
            value_44 = value_43
            if not value_44:
                break
            try:
                value_45 = local_t2p_l122_6062ad4e09_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = len(value_48.cells)
                value_50 = int(value_49) & ((1 << 64) - 1)
                value_51 = float(value_50)
                local_t2p_l128_3a025aedb1_51 = value_51
                value_53 = local_t2p_l126_a538c967b7_28
                if value_53:
                    value_54 = local_t2p_l122_6062ad4e09_0
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = value_57.capacity
                    try:
                        value_57.cells.append(_Cell(44.0))
                        value_59 = len(value_57.cells)
                        value_57.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                        if value_57.capacity != value_58:
                            value_57.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
                value_60 = local_t2p_l122_6062ad4e09_0
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                value_63 = value_62 != ""
                if value_63:
                    value_64 = local_t2p_l122_6062ad4e09_0
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = value_67.capacity
                    try:
                        value_67.cells.append(_Cell(10.0))
                        value_69 = len(value_67.cells)
                        value_67.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                        if value_67.capacity != value_68:
                            value_67.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_70 = local_t2p_l122_6062ad4e09_0
                    value_71 = local_t2p_l122_6062ad4e09_0
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71._value if not value_71._state else value_71.get()
                    value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                    value_74 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_70, value_73, True)
                else:
                    pass
                value_75 = local_t2p_l122_6062ad4e09_0
                value_76 = local_t2p_l125_dfc203f750_27
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = local_t2p_l127_ca7e0756c7_35
                value_79 = value_78
                if math.isnan(value_79):
                    value_79 = 0
                elif math.isinf(value_79):
                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                else:
                    value_79 = int(value_79)
                value_80 = int(value_79) & ((1 << 64) - 1)
                if value_80 < 0 or value_80 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_81 = value_77.cells[value_80]
                value_81 = value_81._value if not value_81._state else value_81.get()
                value_82 = fn_t2p_rt_json_ts_quote_10653____5488c711e7(state, value_75, value_81, True)
                value_83 = local_t2p_l122_6062ad4e09_0
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = value_86.capacity
                try:
                    value_86.cells.append(_Cell(58.0))
                    value_88 = len(value_86.cells)
                    value_86.capacity = value_87 if value_88 <= value_87 else max(value_88, max(1, value_87 * 2))
                    if value_86.capacity != value_87:
                        value_86.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_89 = local_t2p_l122_6062ad4e09_0
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                value_92 = value_91 != ""
                if value_92:
                    value_93 = local_t2p_l122_6062ad4e09_0
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = value_96.capacity
                    try:
                        value_96.cells.append(_Cell(32.0))
                        value_98 = len(value_96.cells)
                        value_96.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                        if value_96.capacity != value_97:
                            value_96.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
                value_99 = local_t2p_l122_6062ad4e09_0
                value_100 = local_t2p_l123_b768544202_1
                value_101 = local_t2p_l125_dfc203f750_27
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101._value if not value_101._state else value_101.get()
                value_103 = local_t2p_l127_ca7e0756c7_35
                value_104 = value_103
                if math.isnan(value_104):
                    value_104 = 0
                elif math.isinf(value_104):
                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                else:
                    value_104 = int(value_104)
                value_105 = int(value_104) & ((1 << 64) - 1)
                if value_105 < 0 or value_105 >= len(value_102.cells):
                    raise PortableFault(1, None)
                value_106 = value_102.cells[value_105]
                value_106 = value_106._value if not value_106._state else value_106.get()
                value_107 = local_t2p_l123_b768544202_1
                value_108 = local_t2p_l125_dfc203f750_27
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_110 = local_t2p_l127_ca7e0756c7_35
                value_111 = value_110
                if math.isnan(value_111):
                    value_111 = 0
                elif math.isinf(value_111):
                    value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                else:
                    value_111 = int(value_111)
                value_112 = int(value_111) & ((1 << 64) - 1)
                if value_112 < 0 or value_112 >= len(value_109.cells):
                    raise PortableFault(1, None)
                value_113 = value_109.cells[value_112]
                value_113 = value_113._value if not value_113._state else value_113.get()
                value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, value_113, True)
                value_115 = fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, value_99, value_100, value_106, value_114, True)
                if value_115:
                    local_t2p_l126_a538c967b7_28 = True
                else:
                    while True:
                        value_116 = local_t2p_l122_6062ad4e09_0
                        if value_116 is None:
                            raise PortableFault(1, None)
                        value_117 = value_116._value if not value_116._state else value_116.get()
                        value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_119 = value_118._value if not value_118._state else value_118.get()
                        value_120 = len(value_119.cells)
                        value_121 = int(value_120) & ((1 << 64) - 1)
                        value_122 = float(value_121)
                        value_123 = local_t2p_l128_3a025aedb1_51
                        value_124 = value_122 > value_123
                        value_125 = value_124
                        if not value_125:
                            break
                        try:
                            value_126 = local_t2p_l122_6062ad4e09_0
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128._value if not value_128._state else value_128.get()
                            value_130 = len(value_129.cells)
                            value_131 = int(value_130) & ((1 << 64) - 1)
                            value_132 = value_131 > 0
                            if value_132:
                                value_133 = local_t2p_l122_6062ad4e09_0
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133._value if not value_133._state else value_133.get()
                                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                                value_136 = local_t2p_l122_6062ad4e09_0
                                if value_136 is None:
                                    raise PortableFault(1, None)
                                value_137 = value_136._value if not value_136._state else value_136.get()
                                value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                                if value_138 is None:
                                    raise PortableFault(1, None)
                                value_139 = value_138._value if not value_138._state else value_138.get()
                                value_140 = len(value_139.cells)
                                value_141 = int(value_140) & ((1 << 64) - 1)
                                value_142 = value_141 - 1
                                value_143 = int(value_142) & ((1 << 64) - 1)
                                if value_135 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_135._value if not value_135._state else value_135.get()
                                if value_143 < 0 or value_143 > len(value_144.cells):
                                    raise PortableFault(1, None)
                                for value_145 in value_144.cells[value_143:]:
                                    value_145.clear()
                                del value_144.cells[value_143:]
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
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_146 = local_t2p_l127_ca7e0756c7_35
                value_147 = value_146 + 1.0
                local_t2p_l127_ca7e0756c7_35 = value_147
            except _Continue:
                continue
            except _Break:
                break
        value_148 = local_t2p_l126_a538c967b7_28
        value_149 = value_148
        if value_148:
            value_150 = local_t2p_l122_6062ad4e09_0
            if value_150 is None:
                raise PortableFault(1, None)
            value_151 = value_150._value if not value_150._state else value_150.get()
            value_152 = (value_151._fields[2].get() if value_151._addressed & (1 << 2) else value_151._fields[2])
            value_153 = value_152 != ""
            value_149 = value_153
        if value_149:
            value_154 = local_t2p_l122_6062ad4e09_0
            if value_154 is None:
                raise PortableFault(1, None)
            value_155 = value_154._value if not value_154._state else value_154.get()
            value_156 = (value_155._fields[0].get() if value_155._addressed & (1 << 0) else value_155._fields[0])
            if value_156 is None:
                raise PortableFault(1, None)
            value_157 = value_156._value if not value_156._state else value_156.get()
            value_158 = value_157.capacity
            try:
                value_157.cells.append(_Cell(10.0))
                value_159 = len(value_157.cells)
                value_157.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                if value_157.capacity != value_158:
                    value_157.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_160 = local_t2p_l122_6062ad4e09_0
            value_161 = local_t2p_l124_90f030d837_5
            value_162 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_160, value_161, True)
        else:
            pass
        value_163 = local_t2p_l122_6062ad4e09_0
        if value_163 is None:
            raise PortableFault(1, None)
        value_164 = value_163._value if not value_163._state else value_163.get()
        value_165 = (value_164._fields[0].get() if value_164._addressed & (1 << 0) else value_164._fields[0])
        if value_165 is None:
            raise PortableFault(1, None)
        value_166 = value_165._value if not value_165._state else value_165.get()
        value_167 = value_166.capacity
        try:
            value_166.cells.append(_Cell(125.0))
            value_168 = len(value_166.cells)
            value_166.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
            if value_166.capacity != value_167:
                value_166.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_169 = None
        try:
            value_171 = local_t2p_l122_6062ad4e09_0
            if value_171 is None:
                raise PortableFault(1, None)
            value_172 = value_171._value if not value_171._state else value_171.get()
            value_170 = value_172
        except PortableFault as value_173:
            value_169 = value_173
            value_170 = None
        value_174 = local_t2p_l124_90f030d837_5
        if value_169 is not None:
            raise value_169
        value_170._cell(1).value = value_174
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53 = False
def fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
    global _linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_json_ts_serializeArray_15570____f93a28bb53 = True
    try:
        value_3 = local_t2p_l129_56603719a4_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        local_t2p_l131_8161343142_5 = value_5
        value_7 = None
        try:
            value_9 = local_t2p_l129_56603719a4_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = local_t2p_l129_56603719a4_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        value_15 = local_t2p_l129_56603719a4_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
        value_18 = value_14 + value_17
        if value_7 is not None:
            raise value_7
        value_8._cell(1).value = value_18
        value_19 = local_t2p_l130_57da4bd172_1
        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_19, True)
        local_t2p_l132_5f21fb8a24_20 = value_20
        value_22 = local_t2p_l129_56603719a4_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = value_25.capacity
        try:
            value_25.cells.append(_Cell(91.0))
            value_27 = len(value_25.cells)
            value_25.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
            if value_25.capacity != value_26:
                value_25.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        local_t2p_l133_93c8fd8dd5_27 = 0.0
        while True:
            value_29 = local_t2p_l133_93c8fd8dd5_27
            value_30 = local_t2p_l132_5f21fb8a24_20
            value_31 = value_29 < value_30
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = local_t2p_l133_93c8fd8dd5_27
                value_34 = value_33 > 0.0
                if value_34:
                    value_35 = local_t2p_l129_56603719a4_0
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = value_38.capacity
                    try:
                        value_38.cells.append(_Cell(44.0))
                        value_40 = len(value_38.cells)
                        value_38.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                        if value_38.capacity != value_39:
                            value_38.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
                value_41 = local_t2p_l129_56603719a4_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                value_44 = value_43 != ""
                if value_44:
                    value_45 = local_t2p_l129_56603719a4_0
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = value_48.capacity
                    try:
                        value_48.cells.append(_Cell(10.0))
                        value_50 = len(value_48.cells)
                        value_48.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                        if value_48.capacity != value_49:
                            value_48.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_51 = local_t2p_l129_56603719a4_0
                    value_52 = local_t2p_l129_56603719a4_0
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                    value_55 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_51, value_54, True)
                else:
                    pass
                value_56 = local_t2p_l129_56603719a4_0
                value_57 = local_t2p_l130_57da4bd172_1
                value_58 = local_t2p_l133_93c8fd8dd5_27
                local_t2p_l134_a802cd0be7_58 = value_58
                value_60 = local_t2p_l134_a802cd0be7_58
                value_61 = value_60 == 0.0
                if value_61:
                    value_62 = "0"
                else:
                    value_63 = local_t2p_l134_a802cd0be7_58
                    value_64 = _t2p_float_text(value_63, 64, "Decimal")
                    value_62 = value_64
                value_65 = value_62
                value_66 = value_65 + ""
                value_67 = "" + value_66
                value_68 = local_t2p_l130_57da4bd172_1
                value_69 = local_t2p_l133_93c8fd8dd5_27
                local_t2p_l135_096085a258_69 = value_69
                value_71 = local_t2p_l135_096085a258_69
                value_72 = value_71 == 0.0
                if value_72:
                    value_73 = "0"
                else:
                    value_74 = local_t2p_l135_096085a258_69
                    value_75 = _t2p_float_text(value_74, 64, "Decimal")
                    value_73 = value_75
                value_76 = value_73
                value_77 = value_76 + ""
                value_78 = "" + value_77
                value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, value_78, True)
                value_80 = fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, value_56, value_57, value_67, value_79, True)
                value_81 = not (value_80)
                if value_81:
                    value_82 = local_t2p_l129_56603719a4_0
                    value_83 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_82, "null", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_84 = local_t2p_l133_93c8fd8dd5_27
                value_85 = value_84 + 1.0
                local_t2p_l133_93c8fd8dd5_27 = value_85
            except _Continue:
                continue
            except _Break:
                break
        value_86 = local_t2p_l132_5f21fb8a24_20
        value_87 = value_86 > 0.0
        value_88 = value_87
        if value_87:
            value_89 = local_t2p_l129_56603719a4_0
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
            value_92 = value_91 != ""
            value_88 = value_92
        if value_88:
            value_93 = local_t2p_l129_56603719a4_0
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = value_96.capacity
            try:
                value_96.cells.append(_Cell(10.0))
                value_98 = len(value_96.cells)
                value_96.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                if value_96.capacity != value_97:
                    value_96.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_99 = local_t2p_l129_56603719a4_0
            value_100 = local_t2p_l131_8161343142_5
            value_101 = fn_t2p_rt_json_ts_write_10474____4f12da48e7(state, value_99, value_100, True)
        else:
            pass
        value_102 = local_t2p_l129_56603719a4_0
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
        if value_104 is None:
            raise PortableFault(1, None)
        value_105 = value_104._value if not value_104._state else value_104.get()
        value_106 = value_105.capacity
        try:
            value_105.cells.append(_Cell(93.0))
            value_107 = len(value_105.cells)
            value_105.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
            if value_105.capacity != value_106:
                value_105.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_108 = None
        try:
            value_110 = local_t2p_l129_56603719a4_0
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_109 = value_111
        except PortableFault as value_112:
            value_108 = value_112
            value_109 = None
        value_113 = local_t2p_l131_8161343142_5
        if value_108 is not None:
            raise value_108
        value_109._cell(1).value = value_113
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a = False
def fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a(state, local_t2p_l136_ae846fa7aa_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
    global _linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a = True
    try:
        value_2 = local_t2p_l136_ae846fa7aa_0
        local_t2p_l137_81d478ef98_2 = _Cell(value_2)
        value_4 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
        value_5 = value_4.tag
        value_6 = value_5 == 7
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 21
            value_7 = value_13
        if value_7:
            value_14 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
            if value_17.tag != 21:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            local_t2p_l137_81d478ef98_2._value = value_18
            local_t2p_l137_81d478ef98_2._state = 0
        else:
            pass
        value_19 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
        value_20 = value_19.tag
        value_21 = value_20 == 3
        if value_21:
            value_22 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_22, True)
            local_t2p_l138_ca7e7b6362_23 = value_23
            value_25 = local_t2p_l138_ca7e7b6362_23
            value_26 = value_25 > 10.0
            if value_26:
                local_t2p_l138_ca7e7b6362_23 = 10.0
            else:
                pass
            local_t2p_l139_5521bc3a57_26 = ""
            local_t2p_l140_e536a2cffc_27 = 0.0
            while True:
                value_29 = local_t2p_l140_e536a2cffc_27
                value_30 = local_t2p_l138_ca7e7b6362_23
                value_31 = value_29 < value_30
                value_32 = value_31
                if not value_32:
                    break
                try:
                    value_33 = local_t2p_l139_5521bc3a57_26
                    value_34 = value_33 + " "
                    local_t2p_l139_5521bc3a57_26 = value_34
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_35 = local_t2p_l140_e536a2cffc_27
                    value_36 = value_35 + 1.0
                    local_t2p_l140_e536a2cffc_27 = value_36
                except _Continue:
                    continue
                except _Break:
                    break
            value_37 = local_t2p_l139_5521bc3a57_26
            return value_37
        else:
            pass
        value_38 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
        value_39 = value_38.tag
        value_40 = value_39 == 4
        if value_40:
            value_41 = local_t2p_l137_81d478ef98_2._value if not local_t2p_l137_81d478ef98_2._state else local_t2p_l137_81d478ef98_2.get()
            if value_41.tag != 4:
                raise PortableFault(1, None)
            value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
            value_43 = value_42.encode('utf-16-le')
            def value_44(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_45 = value_44(value_43)
            local_t2p_l141_870182163f_45 = _Cell(value_45)
            value_47 = local_t2p_l141_870182163f_45
            value_48 = value_47
            local_t2p_l142_7614050236_48 = value_48
            value_50 = local_t2p_l142_7614050236_48
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = 0.0
            if math.isnan(value_52):
                value_52 = 0
            elif math.isinf(value_52):
                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
            else:
                value_52 = int(value_52)
            value_53 = int(value_52) & ((1 << 64) - 1)
            value_54 = local_t2p_l142_7614050236_48
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = len(value_55.cells)
            value_57 = int(value_56) & ((1 << 64) - 1)
            value_58 = float(value_57)
            value_59 = value_58 < 10.0
            if value_59:
                value_61 = local_t2p_l142_7614050236_48
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = len(value_62.cells)
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_60 = value_65
            else:
                value_60 = 10.0
            value_66 = value_60
            if math.isnan(value_66):
                value_66 = 0
            elif math.isinf(value_66):
                value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
            else:
                value_66 = int(value_66)
            value_67 = int(value_66) & ((1 << 64) - 1)
            if value_53 < 0 or value_67 < value_53 or value_67 > len(value_51.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_68 = bytearray()
            for value_69 in range(value_53, value_67):
                value_70 = value_51.cells[value_69]
                value_70 = value_70._value if not value_70._state else value_70.get()
                if not (0 <= value_70 <= 65535) or int(value_70) != value_70:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_71 = int(value_70)
                value_68.append(value_71 & 255)
                value_68.append(value_71 >> 8)
            try:
                value_72 = value_68.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            return value_72
        else:
            pass
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf = False
def fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf"
    if not _by_value:
        local_t2p_l143_6d81c35155_0 = local_t2p_l143_6d81c35155_0._value if not local_t2p_l143_6d81c35155_0._state else local_t2p_l143_6d81c35155_0.get()
        local_t2p_l144_afba9a0f90_1 = local_t2p_l144_afba9a0f90_1._value if not local_t2p_l144_afba9a0f90_1._state else local_t2p_l144_afba9a0f90_1.get()
        local_t2p_l145_0cd52f4c23_2 = local_t2p_l145_0cd52f4c23_2._value if not local_t2p_l145_0cd52f4c23_2._state else local_t2p_l145_0cd52f4c23_2.get()
    global _linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l146_e0c98ecf34_4 = _Cell(value_4)
        value_6 = local_t2p_l146_e0c98ecf34_4
        value_7 = value_6
        value_8 = local_t2p_l145_0cd52f4c23_2
        value_9 = fn_t2p_rt_json_ts_gapOf_16186____617ecbc52a(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _Vector([], 0)
        local_t2p_l147_f90dc91665_11 = _Cell(value_11)
        value_13 = local_t2p_l147_f90dc91665_11
        value_14 = value_13
        value_15 = _Vector([], 0)
        local_t2p_l148_6d4368a803_15 = _Cell(value_15)
        value_17 = local_t2p_l148_6d4368a803_15
        value_18 = value_17
        value_19 = _Vector([], 0)
        local_t2p_l149_a3697c3e83_19 = _Cell(value_19)
        value_21 = local_t2p_l149_a3697c3e83_19
        value_22 = value_21
        value_23 = Type_t2p_rt_json_ts_JsonWriter_10305____e7e6ffa59b(value_7, "", value_9, value_10, value_14, False, value_18, value_22)
        local_t2p_l150_e87f8ce08f_23 = _Cell(value_23)
        value_25 = local_t2p_l150_e87f8ce08f_23
        value_26 = value_25
        local_t2p_l151_9fc4f6207a_26 = value_26
        value_28 = local_t2p_l144_afba9a0f90_1
        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_28, True)
        if value_29:
            value_30 = None
            try:
                value_32 = local_t2p_l151_9fc4f6207a_26
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_31 = value_33
            except PortableFault as value_34:
                value_30 = value_34
                value_31 = None
            value_35 = local_t2p_l144_afba9a0f90_1
            if value_30 is not None:
                raise value_30
            value_31._cell(3).value = value_35
        else:
            value_36 = local_t2p_l144_afba9a0f90_1
            value_37 = value_36.tag
            value_38 = value_37 == 7
            value_39 = value_38
            if value_38:
                value_40 = local_t2p_l144_afba9a0f90_1
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
                value_44 = _storage._read_tag_f170232bf178d6(value_43, None)
                value_45 = value_44 == 3
                value_39 = value_45
            if value_39:
                value_46 = None
                try:
                    value_48 = local_t2p_l151_9fc4f6207a_26
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_47 = value_49
                except PortableFault as value_50:
                    value_46 = value_50
                    value_47 = None
                if value_46 is not None:
                    raise value_46
                value_47._cell(5).value = True
                value_51 = local_t2p_l144_afba9a0f90_1
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_51, True)
                local_t2p_l152_3241db987f_52 = value_52
                local_t2p_l153_32630c5be0_53 = 0.0
                while True:
                    value_55 = local_t2p_l153_32630c5be0_53
                    value_56 = local_t2p_l152_3241db987f_52
                    value_57 = value_55 < value_56
                    value_58 = value_57
                    if not value_58:
                        break
                    try:
                        value_59 = local_t2p_l144_afba9a0f90_1
                        value_60 = local_t2p_l153_32630c5be0_53
                        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_59, value_60, True)
                        local_t2p_l154_d6377fcd0c_61 = _Cell(value_61)
                        value_63 = local_t2p_l154_d6377fcd0c_61._value if not local_t2p_l154_d6377fcd0c_61._state else local_t2p_l154_d6377fcd0c_61.get()
                        value_64 = value_63.tag
                        value_65 = value_64 == 7
                        value_66 = value_65
                        if value_65:
                            value_67 = local_t2p_l154_d6377fcd0c_61._value if not local_t2p_l154_d6377fcd0c_61._state else local_t2p_l154_d6377fcd0c_61.get()
                            if value_67.tag != 7:
                                raise PortableFault(1, None)
                            value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68._value if not value_68._state else value_68.get()
                            value_70 = (value_69._fields[6].get() if value_69._addressed & (1 << 6) else value_69._fields[6])
                            value_71 = _storage._read_tag_f170232bf178d6(value_70, None)
                            value_72 = value_71 == 21
                            value_66 = value_72
                        if value_66:
                            value_73 = local_t2p_l154_d6377fcd0c_61._value if not local_t2p_l154_d6377fcd0c_61._state else local_t2p_l154_d6377fcd0c_61.get()
                            if value_73.tag != 7:
                                raise PortableFault(1, None)
                            value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74._value if not value_74._state else value_74.get()
                            value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                            if value_76.tag != 21:
                                raise PortableFault(1, None)
                            value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
                            local_t2p_l154_d6377fcd0c_61._value = value_77
                            local_t2p_l154_d6377fcd0c_61._state = 0
                        else:
                            pass
                        value_78 = local_t2p_l154_d6377fcd0c_61._value if not local_t2p_l154_d6377fcd0c_61._state else local_t2p_l154_d6377fcd0c_61.get()
                        value_79 = value_78.tag
                        value_80 = value_79 == 4
                        value_81 = value_80
                        if not value_80:
                            value_82 = local_t2p_l154_d6377fcd0c_61._value if not local_t2p_l154_d6377fcd0c_61._state else local_t2p_l154_d6377fcd0c_61.get()
                            value_83 = value_82.tag
                            value_84 = value_83 == 3
                            value_81 = value_84
                        if value_81:
                            value_85 = local_t2p_l154_d6377fcd0c_61._value if not local_t2p_l154_d6377fcd0c_61._state else local_t2p_l154_d6377fcd0c_61.get()
                            value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_85, True)
                            local_t2p_l155_a896252f35_86 = value_86
                            local_t2p_l156_cfe87aebb9_87 = False
                            local_t2p_l157_50fb04dc1b_88 = 0.0
                            while True:
                                value_90 = local_t2p_l157_50fb04dc1b_88
                                value_91 = local_t2p_l151_9fc4f6207a_26
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91._value if not value_91._state else value_91.get()
                                value_93 = (value_92._fields[4].get() if value_92._addressed & (1 << 4) else value_92._fields[4])
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93._value if not value_93._state else value_93.get()
                                value_95 = len(value_94.cells)
                                value_96 = int(value_95) & ((1 << 64) - 1)
                                value_97 = float(value_96)
                                value_98 = value_90 < value_97
                                value_99 = value_98
                                if not value_99:
                                    break
                                try:
                                    def value_100():
                                        nonlocal local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l152_3241db987f_52, local_t2p_l153_32630c5be0_53, local_t2p_l155_a896252f35_86, local_t2p_l156_cfe87aebb9_87, local_t2p_l157_50fb04dc1b_88
                                        value_101 = local_t2p_l151_9fc4f6207a_26
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101._value if not value_101._state else value_101.get()
                                        value_103 = (value_102._fields[4].get() if value_102._addressed & (1 << 4) else value_102._fields[4])
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103._value if not value_103._state else value_103.get()
                                        value_105 = local_t2p_l157_50fb04dc1b_88
                                        value_106 = value_105
                                        if math.isnan(value_106):
                                            value_106 = 0
                                        elif math.isinf(value_106):
                                            value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                        else:
                                            value_106 = int(value_106)
                                        value_107 = int(value_106) & ((1 << 64) - 1)
                                        if value_107 < 0 or value_107 >= len(value_104.cells):
                                            raise PortableFault(1, None)
                                        value_108 = value_104.cells[value_107]
                                        value_108 = value_108._value if not value_108._state else value_108.get()
                                        value_109 = local_t2p_l155_a896252f35_86
                                        value_110 = value_108 == value_109
                                        if value_110:
                                            local_t2p_l156_cfe87aebb9_87 = True
                                        else:
                                            pass
                                    value_100()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    def value_111():
                                        nonlocal local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l152_3241db987f_52, local_t2p_l153_32630c5be0_53, local_t2p_l155_a896252f35_86, local_t2p_l156_cfe87aebb9_87, local_t2p_l157_50fb04dc1b_88
                                        value_112 = local_t2p_l157_50fb04dc1b_88
                                        value_113 = value_112 + 1.0
                                        local_t2p_l157_50fb04dc1b_88 = value_113
                                    value_111()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                            value_114 = local_t2p_l156_cfe87aebb9_87
                            value_115 = not (value_114)
                            if value_115:
                                def value_116():
                                    nonlocal local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, local_t2p_l152_3241db987f_52, local_t2p_l153_32630c5be0_53, local_t2p_l155_a896252f35_86, local_t2p_l156_cfe87aebb9_87
                                    value_117 = local_t2p_l151_9fc4f6207a_26
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117._value if not value_117._state else value_117.get()
                                    value_119 = (value_118._fields[4].get() if value_118._addressed & (1 << 4) else value_118._fields[4])
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._value if not value_119._state else value_119.get()
                                    value_121 = local_t2p_l155_a896252f35_86
                                    value_122 = value_120.capacity
                                    try:
                                        value_120.cells.append(_Cell(value_121))
                                        value_123 = len(value_120.cells)
                                        value_120.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                        if value_120.capacity != value_122:
                                            value_120.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_116()
                            else:
                                pass
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_124 = local_t2p_l153_32630c5be0_53
                        value_125 = value_124 + 1.0
                        local_t2p_l153_32630c5be0_53 = value_125
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l158_d72a5b5a82_126 = value_126
        value_128 = local_t2p_l158_d72a5b5a82_126
        value_129 = local_t2p_l143_6d81c35155_0
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "", value_129, True)
        value_131 = local_t2p_l151_9fc4f6207a_26
        value_132 = local_t2p_l158_d72a5b5a82_126
        value_133 = local_t2p_l143_6d81c35155_0
        value_134 = fn_t2p_rt_json_ts_serialize_13272____7d2754c3ef(state, value_131, value_132, "", value_133, True)
        value_135 = not (value_134)
        if value_135:
            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_136
        else:
            pass
        value_137 = local_t2p_l151_9fc4f6207a_26
        if value_137 is None:
            raise PortableFault(1, None)
        value_138 = value_137._value if not value_137._state else value_137.get()
        value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
        if value_139 is None:
            raise PortableFault(1, None)
        value_140 = value_139._value if not value_139._state else value_139.get()
        value_141 = 0.0
        if math.isnan(value_141):
            value_141 = 0
        elif math.isinf(value_141):
            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
        else:
            value_141 = int(value_141)
        value_142 = int(value_141) & ((1 << 64) - 1)
        value_143 = local_t2p_l151_9fc4f6207a_26
        if value_143 is None:
            raise PortableFault(1, None)
        value_144 = value_143._value if not value_143._state else value_143.get()
        value_145 = (value_144._fields[0].get() if value_144._addressed & (1 << 0) else value_144._fields[0])
        if value_145 is None:
            raise PortableFault(1, None)
        value_146 = value_145._value if not value_145._state else value_145.get()
        value_147 = len(value_146.cells)
        value_148 = int(value_147) & ((1 << 64) - 1)
        value_149 = float(value_148)
        value_150 = value_149
        if math.isnan(value_150):
            value_150 = 0
        elif math.isinf(value_150):
            value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
        else:
            value_150 = int(value_150)
        value_151 = int(value_150) & ((1 << 64) - 1)
        if value_142 < 0 or value_151 < value_142 or value_151 > len(value_140.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_152 = bytearray()
        for value_153 in range(value_142, value_151):
            value_154 = value_140.cells[value_153]
            value_154 = value_154._value if not value_154._state else value_154.get()
            if not (0 <= value_154 <= 65535) or int(value_154) != value_154:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_155 = int(value_154)
            value_152.append(value_155 & 255)
            value_152.append(value_155 >> 8)
        try:
            value_156 = value_152.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_157 = value_156
        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
        return value_158
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb = False
def fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, _by_value=False):
    "Generated function: fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb"
    if not _by_value:
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
    global _linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb = True
    try:
        value_3 = local_t2p_l160_dba3228c45_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l160_dba3228c45_1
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
        local_t2p_l161_56399994a4_15 = value_9
        value_17 = local_t2p_l160_dba3228c45_1
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 > 1.0
        if value_22:
            value_24 = local_t2p_l160_dba3228c45_1
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 1.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_23 = value_28
        else:
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = value_29
        local_t2p_l162_8080691cd2_29 = value_23
        value_31 = local_t2p_l160_dba3228c45_1
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = len(value_32.cells)
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = value_35 > 2.0
        if value_36:
            value_38 = local_t2p_l160_dba3228c45_1
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = 2.0
            if math.isnan(value_40):
                value_40 = 0
            elif math.isinf(value_40):
                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
            else:
                value_40 = int(value_40)
            value_41 = int(value_40) & ((1 << 64) - 1)
            if value_41 < 0 or value_41 >= len(value_39.cells):
                raise PortableFault(1, None)
            value_42 = value_39.cells[value_41]
            value_42 = value_42._value if not value_42._state else value_42.get()
            value_37 = value_42
        else:
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_37 = value_43
        local_t2p_l163_2b47db7f96_43 = value_37
        value_45 = local_t2p_l161_56399994a4_15
        value_46 = local_t2p_l162_8080691cd2_29
        value_47 = local_t2p_l163_2b47db7f96_43
        value_48 = fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, value_45, value_46, value_47, True)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d = False
def fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d(state):
    "Generated function: fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d"
    global _linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_json_ts_jsJsonGlobal_18240____63c06ede7d = True
    try:
        value_1 = state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l164_eedf7b2887_4 = value_4
            value_6 = local_t2p_l164_eedf7b2887_4
            value_7 = value_6.tag
            value_8 = value_7 == 7
            if value_8:
                value_9 = local_t2p_l164_eedf7b2887_4
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
                def value_11():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031, invoke, clone, state._function_code(fn_t2p_rt_json_ts_jsonParse_10063____60d6bf0031), (state, ))
                value_12 = value_11()
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_10, "parse", value_12, True)
                value_14 = local_t2p_l164_eedf7b2887_4
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                def value_16():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_16()
                    return _Function(fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb, invoke, clone, state._function_code(fn_t2p_rt_json_ts_jsonStringify_17863____54789522bb), (state, ))
                value_17 = value_16()
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_15, "stringify", value_17, True)
            else:
                pass
            value_19 = local_t2p_l164_eedf7b2887_4
            value_20 = value_19.tag
            value_21 = value_20 == 7
            if value_21:
                value_22 = local_t2p_l164_eedf7b2887_4
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_23, "JSON", True)
            else:
                pass
            value_25 = local_t2p_l164_eedf7b2887_4
            state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1.value = value_25
        else:
            pass
        value_26 = state.global_t2p_rt_json_ts_jsonGlobalCache_945____2771b4a4a1
        value_26 = value_26._value if not value_26._state else value_26.get()
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7 = False
def fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7(state):
    "Generated function: fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7"
    global _linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_json_ts_jsonGlobalCache_945___ini_782f18ddb7 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_json_ts_hexDigits_10612___initial_a233114116(state) -> str:
    "Generated function: fn_t2p_rt_json_ts_hexDigits_10612___initial_a233114116"
    _leaf_result = None
    _leaf_result = "0123456789abcdef"
    return _leaf_result
