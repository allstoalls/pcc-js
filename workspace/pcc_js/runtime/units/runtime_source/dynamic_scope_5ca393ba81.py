# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(_RecordFields):
    "Source record: t2p_u7432705f72745f64796e616d69635f73636f70655f7473_s437572736f725f373838"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

class Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(_RecordFields):
    "Source record: t2p_u7432705f72745f64796e616d69635f73636f70655f7473_s41637469766174696f6e5f383335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(0)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(1)

    @property
    def _slot_scope_5f161c9149(self):
        return self._cell(2)

    @property
    def _slot_self_06c604b332(self):
        return self._cell(3)

    @property
    def _slot_readGlobal_6aa469c9fe(self):
        return self._cell(4)

class Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(_RecordFields):
    "Source record: t2p_u7432705f72745f64796e616d69635f73636f70655f7473_s5265666572656e63655f393531"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_receiver_81bae876b7(self):
        return self._cell(1)

def fn_t2p_rt_dynamic_scope_ts_whitespace_1007__6534603bef(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_whitespace_1007__6534603bef"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    _leaf_result = None
    value_2 = local_t2p_l0_f2d30b3280_0
    value_3 = value_2 >= 9.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l0_f2d30b3280_0
        value_6 = value_5 <= 13.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l0_f2d30b3280_0
        value_9 = value_8 == 32.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l0_f2d30b3280_0
        value_12 = value_11 == 160.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l0_f2d30b3280_0
        value_15 = value_14 == 65279.0
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l0_f2d30b3280_0
        value_18 = value_17 == 5760.0
        value_16 = value_18
    value_19 = value_16
    if not value_16:
        value_20 = local_t2p_l0_f2d30b3280_0
        value_21 = value_20 >= 8192.0
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l0_f2d30b3280_0
            value_24 = value_23 <= 8202.0
            value_22 = value_24
        value_19 = value_22
    value_25 = value_19
    if not value_19:
        value_26 = local_t2p_l0_f2d30b3280_0
        value_27 = value_26 == 8232.0
        value_25 = value_27
    value_28 = value_25
    if not value_25:
        value_29 = local_t2p_l0_f2d30b3280_0
        value_30 = value_29 == 8233.0
        value_28 = value_30
    value_31 = value_28
    if not value_28:
        value_32 = local_t2p_l0_f2d30b3280_0
        value_33 = value_32 == 8239.0
        value_31 = value_33
    value_34 = value_31
    if not value_31:
        value_35 = local_t2p_l0_f2d30b3280_0
        value_36 = value_35 == 8287.0
        value_34 = value_36
    value_37 = value_34
    if not value_34:
        value_38 = local_t2p_l0_f2d30b3280_0
        value_39 = value_38 == 12288.0
        value_37 = value_39
    _leaf_result = value_37
    return _leaf_result

def fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, local_t2p_l1_135d58562b_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    try:
        local_t2p_l2_2f5406a576_1 = False
        while True:
            value_3 = local_t2p_l1_135d58562b_0
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3._value if not value_3._state else value_3.get()
            value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
            value_6 = local_t2p_l1_135d58562b_0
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
                value_15 = local_t2p_l1_135d58562b_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l1_135d58562b_0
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
                value_25 = fn_t2p_rt_dynamic_scope_ts_whitespace_1007__6534603bef(state, value_24, True)
                value_14 = value_25
            value_26 = value_14
            if not value_26:
                break
            try:
                value_27 = local_t2p_l1_135d58562b_0
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l1_135d58562b_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_36 = value_30.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                local_t2p_l3_4724bf89c3_36 = value_36
                value_38 = local_t2p_l3_4724bf89c3_36
                value_39 = value_38 == 10.0
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l3_4724bf89c3_36
                    value_42 = value_41 == 13.0
                    value_40 = value_42
                value_43 = value_40
                if not value_40:
                    value_44 = local_t2p_l3_4724bf89c3_36
                    value_45 = value_44 == 8232.0
                    value_43 = value_45
                value_46 = value_43
                if not value_43:
                    value_47 = local_t2p_l3_4724bf89c3_36
                    value_48 = value_47 == 8233.0
                    value_46 = value_48
                if value_46:
                    local_t2p_l2_2f5406a576_1 = True
                else:
                    pass
                value_49 = None
                try:
                    value_51 = local_t2p_l1_135d58562b_0
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l1_135d58562b_0
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                value_57 = value_56 + 1.0
                if value_49 is not None:
                    raise value_49
                value_50._cell(1).value = value_57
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
        value_58 = local_t2p_l2_2f5406a576_1
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l4_683efe3e44_0
        value_4 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_3, True)
        value_5 = local_t2p_l4_683efe3e44_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = local_t2p_l4_683efe3e44_0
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
        value_15 = value_7 >= value_14
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l4_683efe3e44_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = local_t2p_l4_683efe3e44_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = value_23
            if math.isnan(value_24):
                value_24 = 0
            elif math.isinf(value_24):
                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
            else:
                value_24 = int(value_24)
            value_25 = int(value_24) & ((1 << 64) - 1)
            if value_25 < 0 or value_25 >= len(value_20.cells):
                raise PortableFault(1, None)
            value_26 = value_20.cells[value_25]
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = local_t2p_l5_b0cb50bf84_1
            value_28 = value_26 != value_27
            value_16 = value_28
        if value_16:
            return False
        else:
            pass
        value_29 = None
        try:
            value_31 = local_t2p_l4_683efe3e44_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_30 = value_32
        except PortableFault as value_33:
            value_29 = value_33
            value_30 = None
        value_34 = local_t2p_l4_683efe3e44_0
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
        value_37 = value_36 + 1.0
        if value_29 is not None:
            raise value_29
        value_30._cell(1).value = value_37
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, local_t2p_l6_67104717c4_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    try:
        value_2 = local_t2p_l6_67104717c4_0
        value_3 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_2, True)
        value_4 = local_t2p_l6_67104717c4_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        local_t2p_l7_cf2c831fd4_6 = value_6
        while True:
            value_8 = local_t2p_l6_67104717c4_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
            value_11 = local_t2p_l6_67104717c4_0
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
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l6_67104717c4_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l6_67104717c4_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_29 = value_23.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                local_t2p_l8_73d7c64049_29 = value_29
                value_31 = local_t2p_l8_73d7c64049_29
                value_32 = value_31 != 36.0
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l8_73d7c64049_29
                    value_35 = value_34 != 95.0
                    value_33 = value_35
                value_36 = value_33
                if value_33:
                    value_37 = local_t2p_l8_73d7c64049_29
                    value_38 = value_37 >= 65.0
                    value_39 = value_38
                    if value_38:
                        value_40 = local_t2p_l8_73d7c64049_29
                        value_41 = value_40 <= 90.0
                        value_39 = value_41
                    value_42 = not (value_39)
                    value_36 = value_42
                value_43 = value_36
                if value_36:
                    value_44 = local_t2p_l8_73d7c64049_29
                    value_45 = value_44 >= 97.0
                    value_46 = value_45
                    if value_45:
                        value_47 = local_t2p_l8_73d7c64049_29
                        value_48 = value_47 <= 122.0
                        value_46 = value_48
                    value_49 = not (value_46)
                    value_43 = value_49
                value_50 = value_43
                if value_43:
                    value_51 = local_t2p_l6_67104717c4_0
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                    value_54 = local_t2p_l7_cf2c831fd4_6
                    value_55 = value_53 > value_54
                    value_56 = value_55
                    if value_55:
                        value_57 = local_t2p_l8_73d7c64049_29
                        value_58 = value_57 >= 48.0
                        value_56 = value_58
                    value_59 = value_56
                    if value_56:
                        value_60 = local_t2p_l8_73d7c64049_29
                        value_61 = value_60 <= 57.0
                        value_59 = value_61
                    value_62 = not (value_59)
                    value_50 = value_62
                if value_50:
                    raise _Break()
                else:
                    pass
                value_63 = None
                try:
                    value_65 = local_t2p_l6_67104717c4_0
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                value_68 = local_t2p_l6_67104717c4_0
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68._value if not value_68._state else value_68.get()
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = value_70 + 1.0
                if value_63 is not None:
                    raise value_63
                value_64._cell(1).value = value_71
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
        value_72 = local_t2p_l6_67104717c4_0
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = local_t2p_l7_cf2c831fd4_6
        value_77 = value_76
        if math.isnan(value_77):
            value_77 = 0
        elif math.isinf(value_77):
            value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
        else:
            value_77 = int(value_77)
        value_78 = int(value_77) & ((1 << 64) - 1)
        value_79 = local_t2p_l6_67104717c4_0
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
        value_82 = value_81
        if math.isnan(value_82):
            value_82 = 0
        elif math.isinf(value_82):
            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
        else:
            value_82 = int(value_82)
        value_83 = int(value_82) & ((1 << 64) - 1)
        if value_78 < 0 or value_83 < value_78 or value_83 > len(value_75.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_84 = bytearray()
        for value_85 in range(value_78, value_83):
            value_86 = value_75.cells[value_85]
            value_86 = value_86._value if not value_86._state else value_86.get()
            if not (0 <= value_86 <= 65535) or int(value_86) != value_86:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_87 = int(value_86)
            value_84.append(value_87 & 255)
            value_84.append(value_87 >> 8)
        try:
            value_88 = value_84.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_88
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    try:
        value_3 = local_t2p_l9_48b1474cb7_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 - 1.0
        local_t2p_l11_3de17e38ad_8 = value_8
        while True:
            value_10 = local_t2p_l11_3de17e38ad_8
            value_11 = value_10 >= 0.0
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l9_48b1474cb7_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l11_3de17e38ad_8
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_18 = value_14.cells[value_17]
                value_18 = value_18._value if not value_18._state else value_18.get()
                value_19 = local_t2p_l10_bfb1783f2d_1
                value_20 = value_18 == value_19
                if value_20:
                    value_21 = local_t2p_l11_3de17e38ad_8
                    return value_21
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_22 = local_t2p_l11_3de17e38ad_8
                value_23 = value_22 - 1.0
                local_t2p_l11_3de17e38ad_8 = value_23
            except _Continue:
                continue
            except _Break:
                break
        value_24 = -(1.0)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d = False
def fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d = True
    try:
        value_3 = local_t2p_l12_ce5cecb714_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l12_ce5cecb714_0
            value_8 = local_t2p_l13_7c5e0b83ce_1
            value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_7, value_8, True)
            value_10 = not (value_9)
            value_6 = value_10
        if value_6:
            return False
        else:
            pass
        value_11 = local_t2p_l12_ce5cecb714_0
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "unscopables", True)
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l14_1e0578a88a_13 = value_13
        value_15 = local_t2p_l14_1e0578a88a_13
        value_16 = value_15.tag
        value_17 = value_16 != 7
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l14_1e0578a88a_13
            value_20 = local_t2p_l13_7c5e0b83ce_1
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20, True)
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
            value_23 = not (value_22)
            value_18 = value_23
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669 = False
def fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669 = True
    try:
        value_3 = local_t2p_l15_c11a0aeb31_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        local_t2p_l17_abcbcd630c_5 = value_5
        value_7 = local_t2p_l17_abcbcd630c_5
        value_8 = local_t2p_l16_0ee134e0ea_1
        value_9 = fn_t2p_rt_dynamic_scope_ts_visible_2010____a8d14cb37d(state, value_7, value_8, True)
        if value_9:
            value_10 = local_t2p_l17_abcbcd630c_5
            value_11 = local_t2p_l16_0ee134e0ea_1
            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_10, value_11, True)
            if value_12:
                value_14 = local_t2p_l17_abcbcd630c_5
                value_15 = local_t2p_l16_0ee134e0ea_1
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15, True)
                value_13 = value_16
            else:
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_13 = value_17
            local_t2p_l18_8601e4b9fd_17 = value_13
            value_19 = local_t2p_l18_8601e4b9fd_17
            value_20 = local_t2p_l17_abcbcd630c_5
            value_21 = Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(value_19, value_20)
            local_t2p_l19_4c1a73dcb3_21 = _Cell(value_21)
            value_23 = local_t2p_l19_4c1a73dcb3_21
            value_24 = value_23
            return value_24
        else:
            pass
        value_25 = local_t2p_l15_c11a0aeb31_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
        value_28 = local_t2p_l16_0ee134e0ea_1
        value_29 = fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, value_27, value_28, True)
        local_t2p_l20_414de710bd_29 = value_29
        value_31 = local_t2p_l20_414de710bd_29
        value_32 = value_31 >= 0.0
        if value_32:
            value_33 = local_t2p_l15_c11a0aeb31_0
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
            value_36 = local_t2p_l20_414de710bd_29
            value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_35, value_36, True)
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_39 = Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(value_37, value_38)
            local_t2p_l21_5df930dc86_39 = _Cell(value_39)
            value_41 = local_t2p_l21_5df930dc86_39
            value_42 = value_41
            return value_42
        else:
            pass
        value_43 = local_t2p_l15_c11a0aeb31_0
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
        value_46 = local_t2p_l16_0ee134e0ea_1
        if value_45 is None:
            raise PortableFault(1, None)
        value_47 = value_45.invoke(value_46)
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = Type_t2p_rt_dynamic_scope_ts_Reference_951____98b11cce37(value_47, value_48)
        local_t2p_l22_ac72df1520_49 = _Cell(value_49)
        value_51 = local_t2p_l22_ac72df1520_49
        value_52 = value_51
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    try:
        value_2 = local_t2p_l23_70c7383ef8_0
        value_3 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_2, True)
        value_4 = local_t2p_l23_70c7383ef8_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = local_t2p_l23_70c7383ef8_0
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
        value_14 = value_6 < value_13
        if value_14:
            value_16 = local_t2p_l23_70c7383ef8_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = local_t2p_l23_70c7383ef8_0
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
            value_15 = value_25
        else:
            value_26 = -(1.0)
            value_15 = value_26
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
    try:
        value_3 = local_t2p_l24_80c640f929_0
        value_4 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_3, True)
        value_5 = local_t2p_l25_e68f9c066f_1
        value_6 = value_5.encode('utf-16-le')
        def value_7(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_8 = value_7(value_6)
        local_t2p_l26_3953cfda15_8 = _Cell(value_8)
        value_10 = local_t2p_l26_3953cfda15_8
        value_11 = value_10
        local_t2p_l27_bbe1d21ecf_11 = value_11
        value_13 = local_t2p_l24_80c640f929_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        value_16 = local_t2p_l27_bbe1d21ecf_11
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_15 + value_20
        value_22 = local_t2p_l24_80c640f929_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_21 > value_28
        if value_29:
            return False
        else:
            pass
        local_t2p_l28_fa5f01525c_29 = 0.0
        while True:
            value_31 = local_t2p_l28_fa5f01525c_29
            value_32 = local_t2p_l27_bbe1d21ecf_11
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = value_31 < value_36
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = local_t2p_l24_80c640f929_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l24_80c640f929_0
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                value_46 = local_t2p_l28_fa5f01525c_29
                value_47 = value_45 + value_46
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                if value_49 < 0 or value_49 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_50 = value_42.cells[value_49]
                value_50 = value_50._value if not value_50._state else value_50.get()
                value_51 = local_t2p_l27_bbe1d21ecf_11
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l28_fa5f01525c_29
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
                value_57 = value_50 != value_56
                if value_57:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l28_fa5f01525c_29
                value_59 = value_58 + 1.0
                local_t2p_l28_fa5f01525c_29 = value_59
            except _Continue:
                continue
            except _Break:
                break
        value_60 = None
        try:
            value_62 = local_t2p_l24_80c640f929_0
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_61 = value_63
        except PortableFault as value_64:
            value_60 = value_64
            value_61 = None
        value_65 = local_t2p_l24_80c640f929_0
        if value_65 is None:
            raise PortableFault(1, None)
        value_66 = value_65._value if not value_65._state else value_65.get()
        value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
        value_68 = local_t2p_l27_bbe1d21ecf_11
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = len(value_69.cells)
        value_71 = int(value_70) & ((1 << 64) - 1)
        value_72 = float(value_71)
        value_73 = value_67 + value_72
        if value_60 is not None:
            raise value_60
        value_61._cell(1).value = value_73
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d = False
def fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d"
    global _linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct eval requires an admitted expression", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b = False
def fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b = True
    try:
        value_3 = local_t2p_l30_f4b3324412_1
        value_4 = value_3 == 39.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l30_f4b3324412_1
            value_7 = value_6 == 34.0
            value_5 = value_7
        if value_5:
            value_8 = None
            try:
                value_10 = local_t2p_l29_4c5d1997b2_0
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_9 = value_11
            except PortableFault as value_12:
                value_8 = value_12
                value_9 = None
            value_13 = local_t2p_l29_4c5d1997b2_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
            value_16 = value_15 + 1.0
            if value_8 is not None:
                raise value_8
            value_9._cell(1).value = value_16
            value_17 = local_t2p_l29_4c5d1997b2_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            local_t2p_l31_c45a39a612_19 = value_19
            while True:
                value_21 = local_t2p_l29_4c5d1997b2_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = local_t2p_l29_4c5d1997b2_0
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
                value_32 = value_31
                if not value_32:
                    break
                try:
                    value_33 = local_t2p_l29_4c5d1997b2_0
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l29_4c5d1997b2_0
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
                    local_t2p_l32_adacdc6612_42 = value_42
                    value_44 = local_t2p_l32_adacdc6612_42
                    value_45 = local_t2p_l30_f4b3324412_1
                    value_46 = value_44 == value_45
                    if value_46:
                        value_47 = local_t2p_l29_4c5d1997b2_0
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = local_t2p_l31_c45a39a612_19
                        value_52 = value_51
                        if math.isnan(value_52):
                            value_52 = 0
                        elif math.isinf(value_52):
                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                        else:
                            value_52 = int(value_52)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        value_54 = local_t2p_l29_4c5d1997b2_0
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                        value_57 = value_56
                        if math.isnan(value_57):
                            value_57 = 0
                        elif math.isinf(value_57):
                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                        else:
                            value_57 = int(value_57)
                        value_58 = int(value_57) & ((1 << 64) - 1)
                        if value_53 < 0 or value_58 < value_53 or value_58 > len(value_50.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_59 = bytearray()
                        for value_60 in range(value_53, value_58):
                            value_61 = value_50.cells[value_60]
                            value_61 = value_61._value if not value_61._state else value_61.get()
                            if not (0 <= value_61 <= 65535) or int(value_61) != value_61:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_62 = int(value_61)
                            value_59.append(value_62 & 255)
                            value_59.append(value_62 >> 8)
                        try:
                            value_63 = value_59.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        local_t2p_l33_2273933e52_65 = value_65
                        value_67 = None
                        try:
                            value_69 = local_t2p_l29_4c5d1997b2_0
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69._value if not value_69._state else value_69.get()
                            value_68 = value_70
                        except PortableFault as value_71:
                            value_67 = value_71
                            value_68 = None
                        value_72 = local_t2p_l29_4c5d1997b2_0
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72._value if not value_72._state else value_72.get()
                        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                        value_75 = value_74 + 1.0
                        if value_67 is not None:
                            raise value_67
                        value_68._cell(1).value = value_75
                        value_76 = local_t2p_l33_2273933e52_65
                        return value_76
                    else:
                        pass
                    value_77 = local_t2p_l32_adacdc6612_42
                    value_78 = value_77 == 92.0
                    value_79 = value_78
                    if not value_78:
                        value_80 = local_t2p_l32_adacdc6612_42
                        value_81 = value_80 == 10.0
                        value_79 = value_81
                    value_82 = value_79
                    if not value_79:
                        value_83 = local_t2p_l32_adacdc6612_42
                        value_84 = value_83 == 13.0
                        value_82 = value_84
                    if value_82:
                        value_85 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                        return value_85
                    else:
                        pass
                    value_86 = None
                    try:
                        value_88 = local_t2p_l29_4c5d1997b2_0
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_87 = value_89
                    except PortableFault as value_90:
                        value_86 = value_90
                        value_87 = None
                    value_91 = local_t2p_l29_4c5d1997b2_0
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                    value_94 = value_93 + 1.0
                    if value_86 is not None:
                        raise value_86
                    value_87._cell(1).value = value_94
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
            value_95 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
            return value_95
        else:
            pass
        value_96 = local_t2p_l29_4c5d1997b2_0
        if value_96 is None:
            raise PortableFault(1, None)
        value_97 = value_96._value if not value_96._state else value_96.get()
        value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
        local_t2p_l34_ff37ecc8ca_98 = value_98
        while True:
            value_100 = local_t2p_l29_4c5d1997b2_0
            if value_100 is None:
                raise PortableFault(1, None)
            value_101 = value_100._value if not value_100._state else value_100.get()
            value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
            value_103 = local_t2p_l29_4c5d1997b2_0
            if value_103 is None:
                raise PortableFault(1, None)
            value_104 = value_103._value if not value_103._state else value_103.get()
            value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
            if value_105 is None:
                raise PortableFault(1, None)
            value_106 = value_105._value if not value_105._state else value_105.get()
            value_107 = len(value_106.cells)
            value_108 = int(value_107) & ((1 << 64) - 1)
            value_109 = float(value_108)
            value_110 = value_102 < value_109
            value_111 = value_110
            if value_110:
                value_112 = local_t2p_l29_4c5d1997b2_0
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l29_4c5d1997b2_0
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116._value if not value_116._state else value_116.get()
                value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                value_119 = value_118
                if math.isnan(value_119):
                    value_119 = 0
                elif math.isinf(value_119):
                    value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                else:
                    value_119 = int(value_119)
                value_120 = int(value_119) & ((1 << 64) - 1)
                if value_120 < 0 or value_120 >= len(value_115.cells):
                    raise PortableFault(1, None)
                value_121 = value_115.cells[value_120]
                value_121 = value_121._value if not value_121._state else value_121.get()
                value_122 = value_121 >= 48.0
                value_111 = value_122
            value_123 = value_111
            if value_111:
                value_124 = local_t2p_l29_4c5d1997b2_0
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[0].get() if value_125._addressed & (1 << 0) else value_125._fields[0])
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = local_t2p_l29_4c5d1997b2_0
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                value_131 = value_130
                if math.isnan(value_131):
                    value_131 = 0
                elif math.isinf(value_131):
                    value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                else:
                    value_131 = int(value_131)
                value_132 = int(value_131) & ((1 << 64) - 1)
                if value_132 < 0 or value_132 >= len(value_127.cells):
                    raise PortableFault(1, None)
                value_133 = value_127.cells[value_132]
                value_133 = value_133._value if not value_133._state else value_133.get()
                value_134 = value_133 <= 57.0
                value_123 = value_134
            value_135 = value_123
            if not value_135:
                break
            try:
                value_136 = None
                try:
                    value_138 = local_t2p_l29_4c5d1997b2_0
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138._value if not value_138._state else value_138.get()
                    value_137 = value_139
                except PortableFault as value_140:
                    value_136 = value_140
                    value_137 = None
                value_141 = local_t2p_l29_4c5d1997b2_0
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141._value if not value_141._state else value_141.get()
                value_143 = (value_142._fields[1].get() if value_142._addressed & (1 << 1) else value_142._fields[1])
                value_144 = value_143 + 1.0
                if value_136 is not None:
                    raise value_136
                value_137._cell(1).value = value_144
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
        value_145 = local_t2p_l34_ff37ecc8ca_98
        value_146 = local_t2p_l29_4c5d1997b2_0
        if value_146 is None:
            raise PortableFault(1, None)
        value_147 = value_146._value if not value_146._state else value_146.get()
        value_148 = (value_147._fields[1].get() if value_147._addressed & (1 << 1) else value_147._fields[1])
        value_149 = value_145 == value_148
        value_150 = value_149
        if not value_149:
            value_151 = local_t2p_l30_f4b3324412_1
            value_152 = value_151 == 48.0
            value_153 = value_152
            if value_152:
                value_154 = local_t2p_l29_4c5d1997b2_0
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                value_157 = local_t2p_l34_ff37ecc8ca_98
                value_158 = value_157 + 1.0
                value_159 = value_156 > value_158
                value_153 = value_159
            value_150 = value_153
        if value_150:
            value_160 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
            return value_160
        else:
            pass
        value_161 = local_t2p_l29_4c5d1997b2_0
        if value_161 is None:
            raise PortableFault(1, None)
        value_162 = value_161._value if not value_161._state else value_161.get()
        value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
        if value_163 is None:
            raise PortableFault(1, None)
        value_164 = value_163._value if not value_163._state else value_163.get()
        value_165 = local_t2p_l34_ff37ecc8ca_98
        value_166 = value_165
        if math.isnan(value_166):
            value_166 = 0
        elif math.isinf(value_166):
            value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
        else:
            value_166 = int(value_166)
        value_167 = int(value_166) & ((1 << 64) - 1)
        value_168 = local_t2p_l29_4c5d1997b2_0
        if value_168 is None:
            raise PortableFault(1, None)
        value_169 = value_168._value if not value_168._state else value_168.get()
        value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
        value_171 = value_170
        if math.isnan(value_171):
            value_171 = 0
        elif math.isinf(value_171):
            value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
        else:
            value_171 = int(value_171)
        value_172 = int(value_171) & ((1 << 64) - 1)
        if value_167 < 0 or value_172 < value_167 or value_172 > len(value_164.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_173 = bytearray()
        for value_174 in range(value_167, value_172):
            value_175 = value_164.cells[value_174]
            value_175 = value_175._value if not value_175._state else value_175.get()
            if not (0 <= value_175 <= 65535) or int(value_175) != value_175:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_176 = int(value_175)
            value_173.append(value_176 & 255)
            value_173.append(value_176 >> 8)
        try:
            value_177 = value_173.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_178 = value_177
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
        value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_179, True)
        value_181 = value_180
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_181,))
        return value_182
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, local_t2p_l39_f5e4bdac94_4, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
        local_t2p_l37_91a9f6584d_2 = local_t2p_l37_91a9f6584d_2._value if not local_t2p_l37_91a9f6584d_2._state else local_t2p_l37_91a9f6584d_2.get()
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
        local_t2p_l39_f5e4bdac94_4 = local_t2p_l39_f5e4bdac94_4._value if not local_t2p_l39_f5e4bdac94_4._state else local_t2p_l39_f5e4bdac94_4.get()
    try:
        value_6 = _Vector([], 0)
        local_t2p_l40_8779ef86a9_6 = _Cell(value_6)
        value_8 = local_t2p_l40_8779ef86a9_6
        value_9 = value_8
        local_t2p_l41_2e65edf862_9 = value_9
        value_11 = local_t2p_l35_b2aa569bbd_0
        value_12 = local_t2p_l38_1ba6fabe56_3
        value_13 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_11, value_12, True)
        value_14 = not (value_13)
        if value_14:
            while True:
                value_15 = True
                if not value_15:
                    break
                try:
                    value_16 = local_t2p_l41_2e65edf862_9
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16._value if not value_16._state else value_16.get()
                    value_18 = local_t2p_l35_b2aa569bbd_0
                    value_19 = local_t2p_l36_817f2a98e4_1
                    value_20 = local_t2p_l37_91a9f6584d_2
                    value_21 = local_t2p_l39_f5e4bdac94_4
                    value_22 = value_21 + 1.0
                    value_23 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_18, value_19, value_20, value_22, True)
                    value_24 = value_17.capacity
                    try:
                        value_17.cells.append(_Cell(value_23))
                        value_25 = len(value_17.cells)
                        value_17.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                        if value_17.capacity != value_24:
                            value_17.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_26 = local_t2p_l35_b2aa569bbd_0
                    value_27 = local_t2p_l38_1ba6fabe56_3
                    value_28 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_26, value_27, True)
                    if value_28:
                        raise _Break()
                    else:
                        pass
                    value_29 = local_t2p_l35_b2aa569bbd_0
                    value_30 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_29, 44.0, True)
                    value_31 = not (value_30)
                    if value_31:
                        value_32 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                        raise _Break()
                    else:
                        pass
                    value_33 = local_t2p_l35_b2aa569bbd_0
                    value_34 = local_t2p_l38_1ba6fabe56_3
                    value_35 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_33, value_34, True)
                    if value_35:
                        raise _Break()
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
        else:
            pass
        value_36 = local_t2p_l41_2e65edf862_9
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e = False
def fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
        local_t2p_l44_98e87f3811_2 = local_t2p_l44_98e87f3811_2._value if not local_t2p_l44_98e87f3811_2._state else local_t2p_l44_98e87f3811_2.get()
        local_t2p_l45_43479e4ff3_3 = local_t2p_l45_43479e4ff3_3._value if not local_t2p_l45_43479e4ff3_3._state else local_t2p_l45_43479e4ff3_3.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e = True
    try:
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l46_1d7e83e9bb_5 = _Cell(value_5)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l47_e24738c294_7 = _Cell(value_7)
        value_9 = local_t2p_l42_cf6373f4d7_0
        value_10 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_9, True)
        local_t2p_l48_6e13c3f6c3_10 = value_10
        value_12 = local_t2p_l42_cf6373f4d7_0
        value_13 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_12, 40.0, True)
        if value_13:
            value_14 = local_t2p_l42_cf6373f4d7_0
            value_15 = local_t2p_l43_afdf41e8b9_1
            value_16 = local_t2p_l44_98e87f3811_2
            value_17 = local_t2p_l45_43479e4ff3_3
            value_18 = value_17 + 1.0
            value_19 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_14, value_15, value_16, value_18, True)
            local_t2p_l46_1d7e83e9bb_5._value = value_19
            local_t2p_l46_1d7e83e9bb_5._state = 0
            value_20 = local_t2p_l42_cf6373f4d7_0
            value_21 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_20, 41.0, True)
            value_22 = not (value_21)
            if value_22:
                value_23 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                return value_23
            else:
                pass
            value_24 = local_t2p_l42_cf6373f4d7_0
            value_25 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_24, True)
            value_26 = value_25 == 40.0
            value_27 = value_26
            if not value_26:
                value_28 = local_t2p_l42_cf6373f4d7_0
                value_29 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_28, "?.(", True)
                value_27 = value_29
            if value_27:
                value_30 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                return value_30
            else:
                pass
        else:
            value_31 = local_t2p_l42_cf6373f4d7_0
            value_32 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_31, 91.0, True)
            if value_32:
                value_33 = local_t2p_l42_cf6373f4d7_0
                value_34 = local_t2p_l43_afdf41e8b9_1
                value_35 = local_t2p_l44_98e87f3811_2
                value_36 = local_t2p_l45_43479e4ff3_3
                value_37 = fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b(state, value_33, value_34, value_35, 93.0, value_36, True)
                local_t2p_l49_dfa465f779_37 = value_37
                value_39 = local_t2p_l44_98e87f3811_2
                if value_39:
                    value_40 = local_t2p_l49_dfa465f779_37
                    value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_40, True)
                    local_t2p_l46_1d7e83e9bb_5._value = value_41
                    local_t2p_l46_1d7e83e9bb_5._state = 0
                else:
                    pass
            else:
                value_42 = local_t2p_l48_6e13c3f6c3_10
                value_43 = value_42 == 39.0
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l48_6e13c3f6c3_10
                    value_46 = value_45 == 34.0
                    value_44 = value_46
                value_47 = value_44
                if not value_44:
                    value_48 = local_t2p_l48_6e13c3f6c3_10
                    value_49 = value_48 >= 48.0
                    value_50 = value_49
                    if value_49:
                        value_51 = local_t2p_l48_6e13c3f6c3_10
                        value_52 = value_51 <= 57.0
                        value_50 = value_52
                    value_47 = value_50
                if value_47:
                    value_53 = local_t2p_l42_cf6373f4d7_0
                    value_54 = local_t2p_l48_6e13c3f6c3_10
                    value_55 = fn_t2p_rt_dynamic_scope_ts_literal_3429____b28ed8aa0b(state, value_53, value_54, True)
                    local_t2p_l46_1d7e83e9bb_5._value = value_55
                    local_t2p_l46_1d7e83e9bb_5._state = 0
                else:
                    value_56 = local_t2p_l42_cf6373f4d7_0
                    value_57 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_56, True)
                    local_t2p_l50_a93244f920_57 = value_57
                    value_59 = local_t2p_l50_a93244f920_57
                    value_60 = value_59 == ""
                    value_61 = value_60
                    if not value_60:
                        value_62 = local_t2p_l50_a93244f920_57
                        value_63 = value_62 == "arguments"
                        value_61 = value_63
                    value_64 = value_61
                    if not value_61:
                        value_65 = local_t2p_l50_a93244f920_57
                        value_66 = value_65 == "eval"
                        value_64 = value_66
                    if value_64:
                        value_67 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                        return value_67
                    else:
                        pass
                    value_68 = local_t2p_l50_a93244f920_57
                    value_69 = value_68 == "true"
                    value_70 = value_69
                    if not value_69:
                        value_71 = local_t2p_l50_a93244f920_57
                        value_72 = value_71 == "false"
                        value_70 = value_72
                    if value_70:
                        value_73 = local_t2p_l50_a93244f920_57
                        value_74 = value_73 == "true"
                        value_75 = value_74
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                        local_t2p_l46_1d7e83e9bb_5._value = value_76
                        local_t2p_l46_1d7e83e9bb_5._state = 0
                    else:
                        value_77 = local_t2p_l50_a93244f920_57
                        value_78 = value_77 == "null"
                        if value_78:
                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l46_1d7e83e9bb_5._value = value_79
                            local_t2p_l46_1d7e83e9bb_5._state = 0
                        else:
                            value_80 = local_t2p_l50_a93244f920_57
                            value_81 = value_80 == "this"
                            if value_81:
                                value_82 = local_t2p_l43_afdf41e8b9_1
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82._value if not value_82._state else value_82.get()
                                value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                                local_t2p_l46_1d7e83e9bb_5._value = value_84
                                local_t2p_l46_1d7e83e9bb_5._state = 0
                            else:
                                value_85 = local_t2p_l44_98e87f3811_2
                                if value_85:
                                    def value_86():
                                        nonlocal local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l48_6e13c3f6c3_10, local_t2p_l50_a93244f920_57
                                        value_87 = local_t2p_l43_afdf41e8b9_1
                                        value_88 = local_t2p_l50_a93244f920_57
                                        value_89 = fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, value_87, value_88, True)
                                        local_t2p_l51_495981ac44_89 = value_89
                                        value_91 = local_t2p_l51_495981ac44_89
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91._value if not value_91._state else value_91.get()
                                        value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                                        local_t2p_l46_1d7e83e9bb_5._value = value_93
                                        local_t2p_l46_1d7e83e9bb_5._state = 0
                                        value_94 = local_t2p_l51_495981ac44_89
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94._value if not value_94._state else value_94.get()
                                        value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                        local_t2p_l47_e24738c294_7._value = value_96
                                        local_t2p_l47_e24738c294_7._state = 0
                                    value_86()
                                else:
                                    pass
        value_97 = local_t2p_l44_98e87f3811_2
        value_98 = not (value_97)
        local_t2p_l52_4223434bf1_98 = value_98
        while True:
            value_100 = True
            if not value_100:
                break
            try:
                value_101 = local_t2p_l42_cf6373f4d7_0
                value_102 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_101, "?.", True)
                local_t2p_l53_5fc9cb59f5_102 = value_102
                value_104 = local_t2p_l53_5fc9cb59f5_102
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l46_1d7e83e9bb_5._value if not local_t2p_l46_1d7e83e9bb_5._state else local_t2p_l46_1d7e83e9bb_5.get()
                    value_107 = value_106.tag
                    value_108 = value_107 == 0
                    value_109 = value_108
                    if not value_108:
                        value_110 = local_t2p_l46_1d7e83e9bb_5._value if not local_t2p_l46_1d7e83e9bb_5._state else local_t2p_l46_1d7e83e9bb_5.get()
                        value_111 = value_110.tag
                        value_112 = value_111 == 1
                        value_109 = value_112
                    value_105 = value_109
                if value_105:
                    local_t2p_l52_4223434bf1_98 = True
                else:
                    pass
                value_113 = local_t2p_l42_cf6373f4d7_0
                value_114 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_113, 40.0, True)
                if value_114:
                    value_115 = local_t2p_l42_cf6373f4d7_0
                    value_116 = local_t2p_l43_afdf41e8b9_1
                    value_117 = local_t2p_l52_4223434bf1_98
                    value_118 = not (value_117)
                    value_119 = local_t2p_l45_43479e4ff3_3
                    value_120 = fn_t2p_rt_dynamic_scope_ts_sequence_4085____becfb57f6b(state, value_115, value_116, value_118, 41.0, value_119, True)
                    local_t2p_l54_0591951947_120 = value_120
                    value_122 = local_t2p_l52_4223434bf1_98
                    value_123 = not (value_122)
                    if value_123:
                        value_124 = local_t2p_l46_1d7e83e9bb_5._value if not local_t2p_l46_1d7e83e9bb_5._state else local_t2p_l46_1d7e83e9bb_5.get()
                        value_125 = local_t2p_l47_e24738c294_7._value if not local_t2p_l47_e24738c294_7._state else local_t2p_l47_e24738c294_7.get()
                        value_126 = local_t2p_l54_0591951947_120
                        value_127 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_124, value_125, value_126, True)
                        local_t2p_l46_1d7e83e9bb_5._value = value_127
                        local_t2p_l46_1d7e83e9bb_5._state = 0
                    else:
                        pass
                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    local_t2p_l47_e24738c294_7._value = value_128
                    local_t2p_l47_e24738c294_7._state = 0
                else:
                    value_129 = local_t2p_l53_5fc9cb59f5_102
                    value_130 = value_129
                    if not value_129:
                        value_131 = local_t2p_l42_cf6373f4d7_0
                        value_132 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_131, 46.0, True)
                        value_130 = value_132
                    if value_130:
                        value_133 = local_t2p_l42_cf6373f4d7_0
                        value_134 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_133, True)
                        local_t2p_l55_88de113ff7_134 = value_134
                        value_136 = local_t2p_l55_88de113ff7_134
                        value_137 = value_136 == ""
                        if value_137:
                            value_138 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
                            return value_138
                        else:
                            pass
                        value_139 = local_t2p_l52_4223434bf1_98
                        value_140 = not (value_139)
                        if value_140:
                            value_141 = local_t2p_l46_1d7e83e9bb_5._value if not local_t2p_l46_1d7e83e9bb_5._state else local_t2p_l46_1d7e83e9bb_5.get()
                            local_t2p_l47_e24738c294_7._value = value_141
                            local_t2p_l47_e24738c294_7._state = 0
                            value_142 = local_t2p_l47_e24738c294_7._value if not local_t2p_l47_e24738c294_7._state else local_t2p_l47_e24738c294_7.get()
                            value_143 = local_t2p_l55_88de113ff7_134
                            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, value_143, True)
                            local_t2p_l46_1d7e83e9bb_5._value = value_144
                            local_t2p_l46_1d7e83e9bb_5._state = 0
                        else:
                            pass
                    else:
                        raise _Break()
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
        value_145 = local_t2p_l52_4223434bf1_98
        if value_145:
            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_146 = value_147
        else:
            value_148 = local_t2p_l46_1d7e83e9bb_5._value if not local_t2p_l46_1d7e83e9bb_5._state else local_t2p_l46_1d7e83e9bb_5.get()
            value_146 = value_148
        return value_146
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba = False
def fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba = True
    try:
        value_5 = local_t2p_l59_1390630493_3
        value_6 = value_5 > 32.0
        if value_6:
            value_7 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l56_3eec12e389_0
        value_9 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_8, 33.0, True)
        if value_9:
            value_10 = local_t2p_l56_3eec12e389_0
            value_11 = local_t2p_l57_b6d032597d_1
            value_12 = local_t2p_l58_6c79e4146d_2
            value_13 = local_t2p_l59_1390630493_3
            value_14 = value_13 + 1.0
            value_15 = fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, value_10, value_11, value_12, value_14, True)
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
            value_17 = not (value_16)
            value_18 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
            return value_19
        else:
            pass
        value_20 = local_t2p_l56_3eec12e389_0
        value_21 = local_t2p_l57_b6d032597d_1
        value_22 = local_t2p_l58_6c79e4146d_2
        value_23 = local_t2p_l59_1390630493_3
        value_24 = fn_t2p_rt_dynamic_scope_ts_primary_4423____3a4bca557e(state, value_20, value_21, value_22, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6 = False
def fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
        local_t2p_l61_2f58a2b6a6_1 = local_t2p_l61_2f58a2b6a6_1._value if not local_t2p_l61_2f58a2b6a6_1._state else local_t2p_l61_2f58a2b6a6_1.get()
        local_t2p_l62_b3013a9588_2 = local_t2p_l62_b3013a9588_2._value if not local_t2p_l62_b3013a9588_2._state else local_t2p_l62_b3013a9588_2.get()
        local_t2p_l63_db453540ac_3 = local_t2p_l63_db453540ac_3._value if not local_t2p_l63_db453540ac_3._state else local_t2p_l63_db453540ac_3.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6 = True
    try:
        value_5 = local_t2p_l60_9f8a8b22eb_0
        value_6 = local_t2p_l61_2f58a2b6a6_1
        value_7 = local_t2p_l62_b3013a9588_2
        value_8 = local_t2p_l63_db453540ac_3
        value_9 = fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, value_5, value_6, value_7, value_8, True)
        local_t2p_l64_adcd6ff785_9 = _Cell(value_9)
        while True:
            value_11 = local_t2p_l60_9f8a8b22eb_0
            value_12 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_11, 43.0, True)
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l60_9f8a8b22eb_0
                value_15 = local_t2p_l61_2f58a2b6a6_1
                value_16 = local_t2p_l62_b3013a9588_2
                value_17 = local_t2p_l63_db453540ac_3
                value_18 = fn_t2p_rt_dynamic_scope_ts_unary_5900____59529b9aba(state, value_14, value_15, value_16, value_17, True)
                local_t2p_l65_f9c133897b_18 = value_18
                value_20 = local_t2p_l62_b3013a9588_2
                if value_20:
                    value_21 = local_t2p_l64_adcd6ff785_9._value if not local_t2p_l64_adcd6ff785_9._state else local_t2p_l64_adcd6ff785_9.get()
                    value_22 = local_t2p_l65_f9c133897b_18
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_22, True)
                    local_t2p_l64_adcd6ff785_9._value = value_23
                    local_t2p_l64_adcd6ff785_9._state = 0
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
        value_24 = local_t2p_l64_adcd6ff785_9._value if not local_t2p_l64_adcd6ff785_9._state else local_t2p_l64_adcd6ff785_9.get()
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc = False
def fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
        local_t2p_l68_7c1e8a52bd_2 = local_t2p_l68_7c1e8a52bd_2._value if not local_t2p_l68_7c1e8a52bd_2._state else local_t2p_l68_7c1e8a52bd_2.get()
        local_t2p_l69_b7c6e616fa_3 = local_t2p_l69_b7c6e616fa_3._value if not local_t2p_l69_b7c6e616fa_3._state else local_t2p_l69_b7c6e616fa_3.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc = True
    try:
        value_5 = local_t2p_l66_5e235f308e_0
        value_6 = local_t2p_l67_c324e1f797_1
        value_7 = local_t2p_l68_7c1e8a52bd_2
        value_8 = local_t2p_l69_b7c6e616fa_3
        value_9 = fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6(state, value_5, value_6, value_7, value_8, True)
        local_t2p_l70_df915044d4_9 = _Cell(value_9)
        while True:
            value_11 = True
            if not value_11:
                break
            try:
                value_12 = local_t2p_l66_5e235f308e_0
                value_13 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_12, "===", True)
                local_t2p_l71_410ee583b3_13 = value_13
                value_15 = local_t2p_l71_410ee583b3_13
                value_16 = not (value_15)
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l66_5e235f308e_0
                    value_19 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_18, "!==", True)
                    value_20 = not (value_19)
                    value_17 = value_20
                if value_17:
                    raise _Break()
                else:
                    pass
                value_21 = local_t2p_l66_5e235f308e_0
                value_22 = local_t2p_l67_c324e1f797_1
                value_23 = local_t2p_l68_7c1e8a52bd_2
                value_24 = local_t2p_l69_b7c6e616fa_3
                value_25 = fn_t2p_rt_dynamic_scope_ts_sum_6132____55c2728da6(state, value_21, value_22, value_23, value_24, True)
                local_t2p_l72_8a8b358134_25 = value_25
                value_27 = local_t2p_l68_7c1e8a52bd_2
                if value_27:
                    value_28 = local_t2p_l70_df915044d4_9._value if not local_t2p_l70_df915044d4_9._state else local_t2p_l70_df915044d4_9.get()
                    value_29 = local_t2p_l72_8a8b358134_25
                    value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_29, True)
                    value_31 = local_t2p_l71_410ee583b3_13
                    value_32 = value_30 == value_31
                    value_33 = value_32
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                    local_t2p_l70_df915044d4_9._value = value_34
                    local_t2p_l70_df915044d4_9._state = 0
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
        value_35 = local_t2p_l70_df915044d4_9._value if not local_t2p_l70_df915044d4_9._state else local_t2p_l70_df915044d4_9.get()
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4 = False
def fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2, local_t2p_l76_7abea40ec6_3, local_t2p_l77_93acd82ba8_4, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_0 = local_t2p_l73_0c46b7f83c_0._value if not local_t2p_l73_0c46b7f83c_0._state else local_t2p_l73_0c46b7f83c_0.get()
        local_t2p_l74_dfd2936577_1 = local_t2p_l74_dfd2936577_1._value if not local_t2p_l74_dfd2936577_1._state else local_t2p_l74_dfd2936577_1.get()
        local_t2p_l75_8904cfc5f1_2 = local_t2p_l75_8904cfc5f1_2._value if not local_t2p_l75_8904cfc5f1_2._state else local_t2p_l75_8904cfc5f1_2.get()
        local_t2p_l76_7abea40ec6_3 = local_t2p_l76_7abea40ec6_3._value if not local_t2p_l76_7abea40ec6_3._state else local_t2p_l76_7abea40ec6_3.get()
        local_t2p_l77_93acd82ba8_4 = local_t2p_l77_93acd82ba8_4._value if not local_t2p_l77_93acd82ba8_4._state else local_t2p_l77_93acd82ba8_4.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4 = True
    try:
        value_6 = local_t2p_l77_93acd82ba8_4
        local_t2p_l78_74f2c69a00_6 = _Cell(value_6)
        while True:
            value_8 = local_t2p_l73_0c46b7f83c_0
            value_9 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_8, "&&", True)
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l75_8904cfc5f1_2
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l78_74f2c69a00_6._value if not local_t2p_l78_74f2c69a00_6._state else local_t2p_l78_74f2c69a00_6.get()
                    value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
                    value_12 = value_14
                local_t2p_l79_e582939d8a_14 = value_12
                value_16 = local_t2p_l73_0c46b7f83c_0
                value_17 = local_t2p_l74_dfd2936577_1
                value_18 = local_t2p_l79_e582939d8a_14
                value_19 = local_t2p_l76_7abea40ec6_3
                value_20 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_16, value_17, value_18, value_19, True)
                local_t2p_l80_57d75c6e32_20 = value_20
                value_22 = local_t2p_l79_e582939d8a_14
                if value_22:
                    value_23 = local_t2p_l80_57d75c6e32_20
                    local_t2p_l78_74f2c69a00_6._value = value_23
                    local_t2p_l78_74f2c69a00_6._state = 0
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
        value_24 = local_t2p_l78_74f2c69a00_6._value if not local_t2p_l78_74f2c69a00_6._state else local_t2p_l78_74f2c69a00_6.get()
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d = False
def fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2, local_t2p_l84_b80febd6a6_3, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d"
    if not _by_value:
        local_t2p_l81_ac80d6242e_0 = local_t2p_l81_ac80d6242e_0._value if not local_t2p_l81_ac80d6242e_0._state else local_t2p_l81_ac80d6242e_0.get()
        local_t2p_l82_620cd159b2_1 = local_t2p_l82_620cd159b2_1._value if not local_t2p_l82_620cd159b2_1._state else local_t2p_l82_620cd159b2_1.get()
        local_t2p_l83_8862fa430a_2 = local_t2p_l83_8862fa430a_2._value if not local_t2p_l83_8862fa430a_2._state else local_t2p_l83_8862fa430a_2.get()
        local_t2p_l84_b80febd6a6_3 = local_t2p_l84_b80febd6a6_3._value if not local_t2p_l84_b80febd6a6_3._state else local_t2p_l84_b80febd6a6_3.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d = True
    try:
        value_5 = local_t2p_l81_ac80d6242e_0
        value_6 = local_t2p_l82_620cd159b2_1
        value_7 = local_t2p_l83_8862fa430a_2
        value_8 = local_t2p_l84_b80febd6a6_3
        value_9 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_5, value_6, value_7, value_8, True)
        local_t2p_l85_d19e62c43f_9 = _Cell(value_9)
        value_11 = local_t2p_l81_ac80d6242e_0
        value_12 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_11, "??", True)
        if value_12:
            while True:
                value_13 = True
                if not value_13:
                    break
                try:
                    value_14 = local_t2p_l83_8862fa430a_2
                    value_15 = value_14
                    if value_14:
                        value_16 = local_t2p_l85_d19e62c43f_9._value if not local_t2p_l85_d19e62c43f_9._state else local_t2p_l85_d19e62c43f_9.get()
                        value_17 = value_16.tag
                        value_18 = value_17 == 0
                        value_19 = value_18
                        if not value_18:
                            value_20 = local_t2p_l85_d19e62c43f_9._value if not local_t2p_l85_d19e62c43f_9._state else local_t2p_l85_d19e62c43f_9.get()
                            value_21 = value_20.tag
                            value_22 = value_21 == 1
                            value_19 = value_22
                        value_15 = value_19
                    local_t2p_l86_e42fdd540d_22 = value_15
                    value_24 = local_t2p_l81_ac80d6242e_0
                    value_25 = local_t2p_l82_620cd159b2_1
                    value_26 = local_t2p_l86_e42fdd540d_22
                    value_27 = local_t2p_l84_b80febd6a6_3
                    value_28 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_24, value_25, value_26, value_27, True)
                    local_t2p_l87_b8501ed3b0_28 = value_28
                    value_30 = local_t2p_l86_e42fdd540d_22
                    if value_30:
                        value_31 = local_t2p_l87_b8501ed3b0_28
                        local_t2p_l85_d19e62c43f_9._value = value_31
                        local_t2p_l85_d19e62c43f_9._state = 0
                    else:
                        pass
                    value_32 = local_t2p_l81_ac80d6242e_0
                    value_33 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_32, "??", True)
                    value_34 = not (value_33)
                    if value_34:
                        raise _Break()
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
        else:
            value_35 = local_t2p_l81_ac80d6242e_0
            value_36 = local_t2p_l82_620cd159b2_1
            value_37 = local_t2p_l83_8862fa430a_2
            value_38 = local_t2p_l84_b80febd6a6_3
            value_39 = local_t2p_l85_d19e62c43f_9._value if not local_t2p_l85_d19e62c43f_9._state else local_t2p_l85_d19e62c43f_9.get()
            value_40 = fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4(state, value_35, value_36, value_37, value_38, value_39, True)
            local_t2p_l85_d19e62c43f_9._value = value_40
            local_t2p_l85_d19e62c43f_9._state = 0
            while True:
                value_41 = local_t2p_l81_ac80d6242e_0
                value_42 = fn_t2p_rt_dynamic_scope_ts_token_3060____4d0b8c9006(state, value_41, "||", True)
                value_43 = value_42
                if not value_43:
                    break
                try:
                    value_44 = local_t2p_l83_8862fa430a_2
                    value_45 = value_44
                    if value_44:
                        value_46 = local_t2p_l85_d19e62c43f_9._value if not local_t2p_l85_d19e62c43f_9._state else local_t2p_l85_d19e62c43f_9.get()
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
                        value_48 = not (value_47)
                        value_45 = value_48
                    local_t2p_l88_53a4f681e3_48 = value_45
                    value_50 = local_t2p_l81_ac80d6242e_0
                    value_51 = local_t2p_l82_620cd159b2_1
                    value_52 = local_t2p_l88_53a4f681e3_48
                    value_53 = local_t2p_l84_b80febd6a6_3
                    value_54 = local_t2p_l81_ac80d6242e_0
                    value_55 = local_t2p_l82_620cd159b2_1
                    value_56 = local_t2p_l88_53a4f681e3_48
                    value_57 = local_t2p_l84_b80febd6a6_3
                    value_58 = fn_t2p_rt_dynamic_scope_ts_equal_6375____dea34b5abc(state, value_54, value_55, value_56, value_57, True)
                    value_59 = fn_t2p_rt_dynamic_scope_ts_andTail_6702____f3bbbf15a4(state, value_50, value_51, value_52, value_53, value_58, True)
                    local_t2p_l89_8ab40717a2_59 = value_59
                    value_61 = local_t2p_l88_53a4f681e3_48
                    if value_61:
                        value_62 = local_t2p_l89_8ab40717a2_59
                        local_t2p_l85_d19e62c43f_9._value = value_62
                        local_t2p_l85_d19e62c43f_9._state = 0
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
        value_63 = local_t2p_l81_ac80d6242e_0
        value_64 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_63, 63.0, True)
        value_65 = not (value_64)
        if value_65:
            value_66 = local_t2p_l85_d19e62c43f_9._value if not local_t2p_l85_d19e62c43f_9._state else local_t2p_l85_d19e62c43f_9.get()
            return value_66
        else:
            pass
        value_67 = local_t2p_l83_8862fa430a_2
        value_68 = value_67
        if value_67:
            value_69 = local_t2p_l85_d19e62c43f_9._value if not local_t2p_l85_d19e62c43f_9._state else local_t2p_l85_d19e62c43f_9.get()
            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
            value_68 = value_70
        local_t2p_l90_7eadb0def4_70 = value_68
        value_72 = local_t2p_l81_ac80d6242e_0
        value_73 = local_t2p_l82_620cd159b2_1
        value_74 = local_t2p_l90_7eadb0def4_70
        value_75 = local_t2p_l84_b80febd6a6_3
        value_76 = value_75 + 1.0
        value_77 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_72, value_73, value_74, value_76, True)
        local_t2p_l91_73f9084c56_77 = value_77
        value_79 = local_t2p_l81_ac80d6242e_0
        value_80 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_79, 58.0, True)
        value_81 = not (value_80)
        if value_81:
            value_82 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
            return value_82
        else:
            pass
        value_83 = local_t2p_l81_ac80d6242e_0
        value_84 = local_t2p_l82_620cd159b2_1
        value_85 = local_t2p_l83_8862fa430a_2
        value_86 = value_85
        if value_85:
            value_87 = local_t2p_l90_7eadb0def4_70
            value_88 = not (value_87)
            value_86 = value_88
        value_89 = local_t2p_l84_b80febd6a6_3
        value_90 = value_89 + 1.0
        value_91 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_83, value_84, value_86, value_90, True)
        local_t2p_l92_887e886a3b_91 = value_91
        value_93 = local_t2p_l90_7eadb0def4_70
        if value_93:
            value_95 = local_t2p_l91_73f9084c56_77
            value_94 = value_95
        else:
            value_96 = local_t2p_l92_887e886a3b_91
            value_94 = value_96
        return value_94
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d = False
def fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d = True
    try:
        value_3 = local_t2p_l94_457d2acd90_1
        value_4 = value_3.tag
        value_5 = value_4 != 4
        if value_5:
            value_6 = local_t2p_l94_457d2acd90_1
            return value_6
        else:
            pass
        value_7 = local_t2p_l94_457d2acd90_1
        if value_7.tag != 4:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        value_9 = value_8.encode('utf-16-le')
        def value_10(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_11 = value_10(value_9)
        local_t2p_l95_83189293b8_11 = _Cell(value_11)
        value_13 = local_t2p_l95_83189293b8_11
        value_14 = value_13
        value_15 = Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(value_14, 0.0)
        local_t2p_l96_15cb31a92e_15 = _Cell(value_15)
        value_17 = local_t2p_l96_15cb31a92e_15
        value_18 = value_17
        local_t2p_l97_710aa6b62f_18 = value_18
        value_20 = local_t2p_l97_710aa6b62f_18
        value_21 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_20, True)
        value_22 = value_21 < 0.0
        if value_22:
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_23
        else:
            pass
        value_24 = local_t2p_l97_710aa6b62f_18
        value_25 = local_t2p_l93_bae8f70828_0
        value_26 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_24, value_25, False, 0.0, True)
        value_27 = local_t2p_l97_710aa6b62f_18
        value_28 = fn_t2p_rt_dynamic_scope_ts_peek_2966____60ede5387c(state, value_27, True)
        value_29 = value_28 >= 0.0
        if value_29:
            value_30 = fn_t2p_rt_dynamic_scope_ts_unsupported_3324_5e82fa785d(state)
            return value_30
        else:
            pass
        value_31 = None
        try:
            value_33 = local_t2p_l97_710aa6b62f_18
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_32 = value_34
        except PortableFault as value_35:
            value_31 = value_35
            value_32 = None
        if value_31 is not None:
            raise value_31
        value_32._cell(1).value = 0.0
        value_36 = local_t2p_l97_710aa6b62f_18
        value_37 = local_t2p_l93_bae8f70828_0
        value_38 = fn_t2p_rt_dynamic_scope_ts_conditional_6963_ee26f6313d(state, value_36, value_37, True, 0.0, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393 = False
def fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393"
    if not _by_value:
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393 = True
    try:
        value_3 = local_t2p_l99_92f082e013_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l100_b145b592de_4 = value_4
        value_6 = local_t2p_l100_b145b592de_4
        value_7 = value_6.tag
        value_8 = value_7 != 4
        if value_8:
            value_9 = local_t2p_l100_b145b592de_4
            return value_9
        else:
            pass
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: indirect eval needs a global script environment", True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054 = False
def fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054"
    global _linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054, unit_232313f05355
    if not _linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054 = True
    try:
        value_1 = state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393, invoke, clone, state._function_code(fn_t2p_rt_dynamic_scope_ts_indirectEval_817_dde7aaf393), (state, ))
            value_5 = value_4()
            value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "eval", 1.0, value_5, True)
            state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8.value = value_6
        else:
            pass
        value_7 = state.global_t2p_rt_dynamic_scope_ts_intrinsicEval_83_d20ebb1bd8
        value_7 = value_7._value if not value_7._state else value_7.get()
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31 = False
def fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l103_c6600a5705_2 = local_t2p_l103_c6600a5705_2._value if not local_t2p_l103_c6600a5705_2._state else local_t2p_l103_c6600a5705_2.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_jsCompileScopeFu_e1a1e4fd31 = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l105_94afa48e74_5 = _Cell(value_5)
        value_7 = local_t2p_l105_94afa48e74_5
        value_8 = value_7
        local_t2p_l106_ce297db04e_8 = value_8
        value_10 = local_t2p_l101_11840e347f_0
        value_11 = value_10.encode('utf-16-le')
        def value_12(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_13 = value_12(value_11)
        local_t2p_l107_4e12ac27c8_13 = _Cell(value_13)
        value_15 = local_t2p_l107_4e12ac27c8_13
        value_16 = value_15
        value_17 = Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(value_16, 0.0)
        local_t2p_l108_d9cd7b3475_17 = _Cell(value_17)
        value_19 = local_t2p_l108_d9cd7b3475_17
        value_20 = value_19
        local_t2p_l109_9cb708f1bd_20 = value_20
        while True:
            value_22 = local_t2p_l109_9cb708f1bd_20
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            value_25 = local_t2p_l109_9cb708f1bd_20
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_32 = value_24 < value_31
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l109_9cb708f1bd_20
                value_35 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_34, True)
                local_t2p_l110_ea352cdc7a_35 = value_35
                value_37 = local_t2p_l110_ea352cdc7a_35
                value_38 = value_37 == ""
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l110_ea352cdc7a_35
                    value_41 = value_40 == "arguments"
                    value_39 = value_41
                value_42 = value_39
                if not value_39:
                    value_43 = local_t2p_l110_ea352cdc7a_35
                    value_44 = value_43 == "eval"
                    value_42 = value_44
                if value_42:
                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_45
                else:
                    pass
                value_46 = local_t2p_l106_ce297db04e_8
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = local_t2p_l110_ea352cdc7a_35
                value_49 = value_47.capacity
                try:
                    value_47.cells.append(_Cell(value_48))
                    value_50 = len(value_47.cells)
                    value_47.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                    if value_47.capacity != value_49:
                        value_47.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_51 = local_t2p_l109_9cb708f1bd_20
                value_52 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_51, 44.0, True)
                value_53 = not (value_52)
                if value_53:
                    raise _Break()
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
        value_54 = local_t2p_l109_9cb708f1bd_20
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
        value_57 = local_t2p_l109_9cb708f1bd_20
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = len(value_60.cells)
        value_62 = int(value_61) & ((1 << 64) - 1)
        value_63 = float(value_62)
        value_64 = value_56 != value_63
        if value_64:
            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_65
        else:
            pass
        value_66 = local_t2p_l102_cfdbf1cea5_1
        value_67 = value_66.encode('utf-16-le')
        def value_68(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_69 = value_68(value_67)
        local_t2p_l111_90fcc95819_69 = _Cell(value_69)
        value_71 = local_t2p_l111_90fcc95819_69
        value_72 = value_71
        value_73 = Type_t2p_rt_dynamic_scope_ts_Cursor_788____de5234c2f1(value_72, 0.0)
        local_t2p_l112_d2555c70f0_73 = _Cell(value_73)
        value_75 = local_t2p_l112_d2555c70f0_73
        value_76 = value_75
        local_t2p_l113_2af19f2002_76 = value_76
        value_78 = local_t2p_l113_2af19f2002_76
        value_79 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_78, True)
        local_t2p_l114_c1b047f1d0_79 = value_79
        value_81 = -(1.0)
        local_t2p_l115_7d3eede67d_81 = _Cell(value_81)
        value_83 = local_t2p_l114_c1b047f1d0_79
        value_84 = value_83 == "with"
        if value_84:
            value_85 = local_t2p_l113_2af19f2002_76
            value_86 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_85, 40.0, True)
            value_87 = not (value_86)
            if value_87:
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_88
            else:
                pass
            value_89 = local_t2p_l106_ce297db04e_8
            value_90 = local_t2p_l113_2af19f2002_76
            value_91 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_90, True)
            value_92 = fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, value_89, value_91, True)
            local_t2p_l115_7d3eede67d_81._value = value_92
            local_t2p_l115_7d3eede67d_81._state = 0
            value_93 = local_t2p_l115_7d3eede67d_81._value if not local_t2p_l115_7d3eede67d_81._state else local_t2p_l115_7d3eede67d_81.get()
            value_94 = value_93 < 0.0
            value_95 = value_94
            if not value_94:
                value_96 = local_t2p_l113_2af19f2002_76
                value_97 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_96, 41.0, True)
                value_98 = not (value_97)
                value_95 = value_98
            value_99 = value_95
            if not value_95:
                value_100 = local_t2p_l113_2af19f2002_76
                value_101 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_100, 123.0, True)
                value_102 = not (value_101)
                value_99 = value_102
            if value_99:
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_103
            else:
                pass
            value_104 = local_t2p_l113_2af19f2002_76
            value_105 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_104, True)
            local_t2p_l114_c1b047f1d0_79 = value_105
        else:
            pass
        value_106 = local_t2p_l114_c1b047f1d0_79
        value_107 = value_106 != "return"
        value_108 = value_107
        if not value_107:
            value_109 = local_t2p_l113_2af19f2002_76
            value_110 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_109, True)
            value_108 = value_110
        value_111 = value_108
        if not value_108:
            value_112 = local_t2p_l113_2af19f2002_76
            value_113 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_112, True)
            value_114 = value_113 != "eval"
            value_111 = value_114
        value_115 = value_111
        if not value_111:
            value_116 = local_t2p_l113_2af19f2002_76
            value_117 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_116, 40.0, True)
            value_118 = not (value_117)
            value_115 = value_118
        if value_115:
            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_119
        else:
            pass
        value_120 = local_t2p_l113_2af19f2002_76
        value_121 = fn_t2p_rt_dynamic_scope_ts_identifier_1575__5edc027563(state, value_120, True)
        local_t2p_l116_1b5eaeac14_121 = value_121
        value_123 = local_t2p_l106_ce297db04e_8
        value_124 = local_t2p_l116_1b5eaeac14_121
        value_125 = fn_t2p_rt_dynamic_scope_ts_slot_1879____be9aafa49d(state, value_123, value_124, True)
        value_126 = value_125 < 0.0
        value_127 = value_126
        if not value_126:
            value_128 = local_t2p_l113_2af19f2002_76
            value_129 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_128, 41.0, True)
            value_130 = not (value_129)
            value_127 = value_130
        if value_127:
            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_131
        else:
            pass
        value_132 = local_t2p_l113_2af19f2002_76
        value_133 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_132, 59.0, True)
        value_134 = local_t2p_l115_7d3eede67d_81._value if not local_t2p_l115_7d3eede67d_81._state else local_t2p_l115_7d3eede67d_81.get()
        value_135 = value_134 >= 0.0
        value_136 = value_135
        if value_135:
            value_137 = local_t2p_l113_2af19f2002_76
            value_138 = fn_t2p_rt_dynamic_scope_ts_take_1433____22c0c3fecf(state, value_137, 125.0, True)
            value_139 = not (value_138)
            value_136 = value_139
        if value_136:
            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_140
        else:
            pass
        value_141 = local_t2p_l113_2af19f2002_76
        value_142 = fn_t2p_rt_dynamic_scope_ts_spaces_1203____d26827f773(state, value_141, True)
        value_143 = local_t2p_l113_2af19f2002_76
        if value_143 is None:
            raise PortableFault(1, None)
        value_144 = value_143._value if not value_143._state else value_143.get()
        value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
        value_146 = local_t2p_l113_2af19f2002_76
        if value_146 is None:
            raise PortableFault(1, None)
        value_147 = value_146._value if not value_146._state else value_146.get()
        value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
        if value_148 is None:
            raise PortableFault(1, None)
        value_149 = value_148._value if not value_148._state else value_148.get()
        value_150 = len(value_149.cells)
        value_151 = int(value_150) & ((1 << 64) - 1)
        value_152 = float(value_151)
        value_153 = value_145 != value_152
        if value_153:
            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_154
        else:
            pass
        value_155 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af(state)
        local_t2p_l117_eddef7ff3e_155 = value_155
        value_157 = local_t2p_l103_c6600a5705_2
        value_158 = _Cell(value_157)
        value_159 = local_t2p_l104_7e36effbcb_3
        value_160 = _Cell(value_159)
        value_161 = local_t2p_l106_ce297db04e_8
        value_162 = _Cell(value_161)
        value_163 = local_t2p_l115_7d3eede67d_81
        value_164 = _Cell(value_163)
        value_165 = local_t2p_l116_1b5eaeac14_121
        value_166 = _Cell(value_165)
        value_167 = local_t2p_l117_eddef7ff3e_155
        value_168 = _Cell(value_167)
        def value_169(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7):
                return fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
            def clone():
                value_170 = capture0._value if not capture0._state else capture0.get()
                value_171 = value_170.clone() if value_170 is not None else None
                value_172 = _Cell(value_171)
                value_173 = capture1._value if not capture1._state else capture1.get()
                value_174 = value_173.clone() if value_173 is not None else None
                value_175 = _Cell(value_174)
                value_176 = capture2._value if not capture2._state else capture2.get()
                value_177 = _Cell(value_176)
                value_178 = capture3._value if not capture3._state else capture3.get()
                value_179 = _Cell(value_178)
                value_180 = capture4._value if not capture4._state else capture4.get()
                value_181 = _Cell(value_180)
                value_182 = capture5._value if not capture5._state else capture5.get()
                value_183 = _Cell(value_182)
                return value_169(value_172, value_175, value_177, value_179, value_181, value_183)
            return _Function(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac, invoke, clone, state._function_code(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_184 = value_169(value_158, value_160, value_162, value_164, value_166, value_168)
        value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_184, True)
        return value_185
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31 = False
def fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
        local_t2p_l122_6062ad4e09_4 = local_t2p_l122_6062ad4e09_4._value if not local_t2p_l122_6062ad4e09_4._state else local_t2p_l122_6062ad4e09_4.get()
        local_t2p_l123_b768544202_5 = local_t2p_l123_b768544202_5._value if not local_t2p_l123_b768544202_5._state else local_t2p_l123_b768544202_5.get()
        local_t2p_l124_90f030d837_6 = local_t2p_l124_90f030d837_6._value if not local_t2p_l124_90f030d837_6._state else local_t2p_l124_90f030d837_6.get()
    global _linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31 = True
    try:
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l125_dfc203f750_8 = _Cell(value_8)
        value_10 = local_t2p_l121_e79894b9e9_3
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = value_11 >= 0.0
        if value_12:
            value_13 = local_t2p_l124_90f030d837_6
            value_14 = local_t2p_l121_e79894b9e9_3
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_15, True)
            local_t2p_l126_a538c967b7_16 = value_16
            value_18 = local_t2p_l126_a538c967b7_16
            value_19 = value_18.tag
            value_20 = value_19 == 1
            value_21 = value_20
            if not value_20:
                value_22 = local_t2p_l126_a538c967b7_16
                value_23 = value_22.tag
                value_24 = value_23 == 0
                value_21 = value_24
            if value_21:
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert undefined or null to object", True)
                return value_25
            else:
                pass
            value_26 = local_t2p_l126_a538c967b7_16
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26(state, value_26, value_27, True)
            local_t2p_l125_dfc203f750_8._value = value_28
            local_t2p_l125_dfc203f750_8._state = 0
        else:
            pass
        value_29 = local_t2p_l123_b768544202_5
        value_30 = value_29.tag
        value_31 = value_30 == 0
        value_32 = value_31
        if not value_31:
            value_33 = local_t2p_l123_b768544202_5
            value_34 = value_33.tag
            value_35 = value_34 == 1
            value_32 = value_35
        if value_32:
            value_37 = local_t2p_l119_ee62bc8e3f_1
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37.invoke()
            value_36 = value_38
        else:
            value_39 = local_t2p_l123_b768544202_5
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSloppyReceiver_362789___a13304bf26(state, value_39, value_40, True)
            value_36 = value_41
        local_t2p_l127_ca7e0756c7_41 = value_36
        value_43 = local_t2p_l120_83e9545801_2
        value_44 = local_t2p_l124_90f030d837_6
        value_45 = local_t2p_l125_dfc203f750_8._value if not local_t2p_l125_dfc203f750_8._state else local_t2p_l125_dfc203f750_8.get()
        value_46 = local_t2p_l127_ca7e0756c7_41
        value_47 = local_t2p_l118_0f6ac37989_0
        value_48 = Type_t2p_rt_dynamic_scope_ts_Activation_835___37598bbeef(value_43, value_44, value_45, value_46, value_47)
        local_t2p_l128_3a025aedb1_48 = _Cell(value_48)
        value_50 = local_t2p_l128_3a025aedb1_48
        value_51 = value_50
        local_t2p_l129_56603719a4_51 = value_51
        value_53 = local_t2p_l129_56603719a4_51
        value_54 = fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, value_53, "eval", True)
        local_t2p_l130_57da4bd172_54 = value_54
        value_56 = local_t2p_l129_56603719a4_51
        value_57 = local_t2p_l122_6062ad4e09_4
        value_58 = fn_t2p_rt_dynamic_scope_ts_resolve_2273____388811b669(state, value_56, value_57, True)
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
        local_t2p_l131_8161343142_60 = value_60
        value_62 = local_t2p_l130_57da4bd172_54
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
        value_65 = fn_t2p_rt_dynamic_scope_ts_jsEvalGlobal_842_94ee791054(state)
        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_64, value_65, True)
        value_67 = not (value_66)
        if value_67:
            value_68 = local_t2p_l130_57da4bd172_54
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
            value_71 = local_t2p_l130_57da4bd172_54
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
            value_74 = local_t2p_l131_8161343142_60
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_75], 1)
            local_t2p_l132_5f21fb8a24_76 = _Cell(value_76)
            value_78 = local_t2p_l132_5f21fb8a24_76
            value_79 = value_78
            value_80 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_70, value_73, value_79, True)
            return value_80
        else:
            pass
        value_81 = local_t2p_l129_56603719a4_51
        value_82 = local_t2p_l131_8161343142_60
        value_83 = fn_t2p_rt_dynamic_scope_ts_expression_7852__513407e30d(state, value_81, value_82, True)
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac(state, local_t2p_l133_93c8fd8dd5_0, local_t2p_l134_a802cd0be7_1, local_t2p_l135_096085a258_2, local_t2p_l136_ae846fa7aa_3, local_t2p_l137_81d478ef98_4, local_t2p_l138_ca7e7b6362_5, local_t2p_l139_5521bc3a57_6, local_t2p_l140_e536a2cffc_7, _by_value=False):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_99_20043733ac"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
        local_t2p_l134_a802cd0be7_1 = local_t2p_l134_a802cd0be7_1._value if not local_t2p_l134_a802cd0be7_1._state else local_t2p_l134_a802cd0be7_1.get()
        local_t2p_l135_096085a258_2 = local_t2p_l135_096085a258_2._value if not local_t2p_l135_096085a258_2._state else local_t2p_l135_096085a258_2.get()
        local_t2p_l136_ae846fa7aa_3 = local_t2p_l136_ae846fa7aa_3._value if not local_t2p_l136_ae846fa7aa_3._state else local_t2p_l136_ae846fa7aa_3.get()
        local_t2p_l137_81d478ef98_4 = local_t2p_l137_81d478ef98_4._value if not local_t2p_l137_81d478ef98_4._state else local_t2p_l137_81d478ef98_4.get()
        local_t2p_l138_ca7e7b6362_5 = local_t2p_l138_ca7e7b6362_5._value if not local_t2p_l138_ca7e7b6362_5._state else local_t2p_l138_ca7e7b6362_5.get()
        local_t2p_l139_5521bc3a57_6 = local_t2p_l139_5521bc3a57_6._value if not local_t2p_l139_5521bc3a57_6._state else local_t2p_l139_5521bc3a57_6.get()
        local_t2p_l140_e536a2cffc_7 = local_t2p_l140_e536a2cffc_7._value if not local_t2p_l140_e536a2cffc_7._state else local_t2p_l140_e536a2cffc_7.get()
    try:
        value_9 = local_t2p_l138_ca7e7b6362_5
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        value_12 = local_t2p_l133_93c8fd8dd5_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l134_a802cd0be7_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l135_096085a258_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l136_ae846fa7aa_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l137_81d478ef98_4
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l139_5521bc3a57_6
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l140_e536a2cffc_7
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke():
                return fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = value_27.clone() if value_27 is not None else None
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = value_30.clone() if value_30 is not None else None
                value_32 = _Cell(value_31)
                value_33 = capture2._value if not capture2._state else capture2.get()
                value_34 = _Cell(value_33)
                value_35 = capture3._value if not capture3._state else capture3.get()
                value_36 = _Cell(value_35)
                value_37 = capture4._value if not capture4._state else capture4.get()
                value_38 = _Cell(value_37)
                value_39 = capture5._value if not capture5._state else capture5.get()
                value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                value_41 = _Cell(value_40)
                value_42 = capture6._value if not capture6._state else capture6.get()
                value_43 = _Cell(value_42)
                return value_26(value_29, value_32, value_34, value_36, value_38, value_41, value_43)
            return _Function(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31, invoke, clone, state._function_code(fn_t2p_rt_dynamic_scope_ts_t2p_static_fn_10_2ddbfe5a31), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_44 = value_26(value_13, value_15, value_17, value_19, value_21, value_23, value_25)
        if value_11 is None:
            raise PortableFault(1, None)
        value_45 = value_11.invoke(value_44)
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb = False
def fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb(state):
    "Generated function: fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb"
    global _linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_dynamic_scope_ts_intrinsicEval_83_dd26c0a8fb = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value
