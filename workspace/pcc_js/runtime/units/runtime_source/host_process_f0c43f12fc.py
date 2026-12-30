# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f70726f636573735f7473_s486f7374456e7669726f6e6d656e745265706c795f313931"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_present_4d4c7eee2e(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f70726f636573735f7473_s486f7374456e7669726f6e6d656e744368616e67655f32393030"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_present_4d4c7eee2e(self):
        return self._cell(2)

    @property
    def _slot_appended_278ac2a499(self):
        return self._cell(3)

    @property
    def _slot_inherited_46b2e93c2f(self):
        return self._cell(4)

def fn_t2p_rt_host_process_ts_hostProcessArgume_78d28acaff(state):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessArgume_78d28acaff"
    try:
        value_1 = _host_process("arguments", None, state._entry_mode, 1, "t2p: native process arguments are unavailable")
        value_2 = _Vector([_Cell(item) for item in value_1], len(value_1))
        local_t2p_l1_135d58562b_2 = _Cell(value_2)
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = value_4
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    try:
        local_t2p_l3_4724bf89c3_1 = 0.0
        while True:
            value_3 = local_t2p_l3_4724bf89c3_1
            value_4 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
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
                value_11 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l3_4724bf89c3_1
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
                local_t2p_l4_683efe3e44_16 = value_16
                value_18 = local_t2p_l4_683efe3e44_16
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = local_t2p_l2_2f5406a576_0
                value_22 = value_20 == value_21
                if value_22:
                    value_23 = local_t2p_l4_683efe3e44_16
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23._value if not value_23._state else value_23.get()
                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                    value_26 = local_t2p_l4_683efe3e44_16
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                    if value_28:
                        value_30 = local_t2p_l4_683efe3e44_16
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                        value_29 = value_32
                    else:
                        value_29 = ""
                    value_33 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_25, value_29)
                    local_t2p_l5_b0cb50bf84_33 = _Cell(value_33)
                    value_35 = local_t2p_l5_b0cb50bf84_33
                    value_36 = value_35
                    return value_36
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l3_4724bf89c3_1
                value_38 = value_37 + 1.0
                local_t2p_l3_4724bf89c3_1 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = local_t2p_l2_2f5406a576_0
        value_40 = _host_process("environment", value_39, state._entry_mode, 1, "t2p: native environment lookup is unavailable")
        value_41 = _Tuple([_Cell(value_40[0]), _Cell(value_40[1])])
        local_t2p_l6_67104717c4_41 = value_41
        value_43 = local_t2p_l6_67104717c4_41
        value_44 = value_43.cells[0]
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = local_t2p_l6_67104717c4_41
        value_46 = value_45.cells[1]
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_44, value_46)
        local_t2p_l7_cf2c831fd4_47 = _Cell(value_47)
        value_49 = local_t2p_l7_cf2c831fd4_47
        value_50 = value_49
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessEnviro_b003bb3c2d(state, local_t2p_l8_73d7c64049_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_b003bb3c2d"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
    try:
        value_2 = local_t2p_l8_73d7c64049_0
        value_3 = fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_2, True)
        local_t2p_l9_48b1474cb7_3 = value_3
        value_5 = local_t2p_l8_73d7c64049_0
        value_6 = _host_process("environment", value_5, state._entry_mode, 1, "t2p: native environment lookup is unavailable")
        value_7 = _Tuple([_Cell(value_6[0]), _Cell(value_6[1])])
        local_t2p_l10_bfb1783f2d_7 = value_7
        value_9 = local_t2p_l10_bfb1783f2d_7
        value_10 = value_9.cells[0]
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = local_t2p_l10_bfb1783f2d_7
        value_12 = value_11.cells[1]
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_10, value_12)
        local_t2p_l11_3de17e38ad_13 = _Cell(value_13)
        value_15 = local_t2p_l11_3de17e38ad_13
        value_16 = value_15
        local_t2p_l12_ce5cecb714_16 = value_16
        value_18 = local_t2p_l9_48b1474cb7_3
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
        value_21 = local_t2p_l12_ce5cecb714_16
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
        value_24 = value_20 == value_23
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l9_48b1474cb7_3
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
            value_29 = not (value_28)
            value_30 = value_29
            if not value_29:
                value_31 = local_t2p_l9_48b1474cb7_3
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = local_t2p_l12_ce5cecb714_16
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                value_37 = value_33 == value_36
                value_30 = value_37
            value_25 = value_30
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessEnviro_a3d11b9a37(state):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_a3d11b9a37"
    try:
        value_1 = _host_process("environment_names", None, state._entry_mode, 1, "t2p: native environment names are unavailable")
        value_2 = _Vector([_Cell(item) for item in value_1], len(value_1))
        local_t2p_l13_7c5e0b83ce_2 = _Cell(value_2)
        value_4 = local_t2p_l13_7c5e0b83ce_2
        value_5 = value_4
        local_t2p_l14_1e0578a88a_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l15_c11a0aeb31_7 = _Cell(value_7)
        value_9 = local_t2p_l15_c11a0aeb31_7
        value_10 = value_9
        local_t2p_l16_0ee134e0ea_10 = value_10
        local_t2p_l17_abcbcd630c_11 = 0.0
        while True:
            value_13 = local_t2p_l17_abcbcd630c_11
            value_14 = local_t2p_l14_1e0578a88a_5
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
                local_t2p_l18_8601e4b9fd_20 = True
                local_t2p_l19_4c1a73dcb3_21 = 0.0
                while True:
                    value_23 = local_t2p_l19_4c1a73dcb3_21
                    value_24 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                    value_24 = value_24._value if not value_24._state else value_24.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = len(value_25.cells)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    value_28 = float(value_27)
                    value_29 = value_23 < value_28
                    value_30 = value_29
                    if not value_30:
                        break
                    try:
                        value_31 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                        value_31 = value_31._value if not value_31._state else value_31.get()
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_33 = local_t2p_l19_4c1a73dcb3_21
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
                        local_t2p_l20_414de710bd_36 = value_36
                        value_38 = local_t2p_l20_414de710bd_36
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                        value_41 = local_t2p_l14_1e0578a88a_5
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = local_t2p_l17_abcbcd630c_11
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
                        value_47 = value_40 == value_46
                        value_48 = value_47
                        if value_47:
                            value_49 = local_t2p_l20_414de710bd_36
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49._value if not value_49._state else value_49.get()
                            value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                            value_52 = not (value_51)
                            value_53 = value_52
                            if not value_52:
                                value_54 = local_t2p_l20_414de710bd_36
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54._value if not value_54._state else value_54.get()
                                value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                value_53 = value_56
                            value_48 = value_53
                        if value_48:
                            local_t2p_l18_8601e4b9fd_20 = False
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_57 = local_t2p_l19_4c1a73dcb3_21
                        value_58 = value_57 + 1.0
                        local_t2p_l19_4c1a73dcb3_21 = value_58
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_59 = local_t2p_l18_8601e4b9fd_20
                if value_59:
                    value_60 = local_t2p_l16_0ee134e0ea_10
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l14_1e0578a88a_5
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = local_t2p_l17_abcbcd630c_11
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
                    value_68 = value_61.capacity
                    try:
                        value_61.cells.append(_Cell(value_67))
                        value_69 = len(value_61.cells)
                        value_61.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                        if value_61.capacity != value_68:
                            value_61.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_70 = local_t2p_l17_abcbcd630c_11
                value_71 = value_70 + 1.0
                local_t2p_l17_abcbcd630c_11 = value_71
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l21_5df930dc86_71 = 0.0
        while True:
            value_73 = local_t2p_l21_5df930dc86_71
            value_74 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
            value_74 = value_74._value if not value_74._state else value_74.get()
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_76 = len(value_75.cells)
            value_77 = int(value_76) & ((1 << 64) - 1)
            value_78 = float(value_77)
            value_79 = value_73 < value_78
            value_80 = value_79
            if not value_80:
                break
            try:
                value_81 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                value_81 = value_81._value if not value_81._state else value_81.get()
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = local_t2p_l21_5df930dc86_71
                value_84 = value_83
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                if value_85 < 0 or value_85 >= len(value_82.cells):
                    raise PortableFault(1, None)
                value_86 = value_82.cells[value_85]
                value_86 = value_86._value if not value_86._state else value_86.get()
                local_t2p_l22_ac72df1520_86 = value_86
                value_88 = local_t2p_l22_ac72df1520_86
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                value_91 = value_90
                if value_90:
                    value_92 = local_t2p_l22_ac72df1520_86
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                    value_91 = value_94
                if value_91:
                    value_95 = local_t2p_l16_0ee134e0ea_10
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = local_t2p_l22_ac72df1520_86
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                    value_100 = value_96.capacity
                    try:
                        value_96.cells.append(_Cell(value_99))
                        value_101 = len(value_96.cells)
                        value_96.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                        if value_96.capacity != value_100:
                            value_96.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_102 = local_t2p_l21_5df930dc86_71
                value_103 = value_102 + 1.0
                local_t2p_l21_5df930dc86_71 = value_103
            except _Continue:
                continue
            except _Break:
                break
        value_104 = local_t2p_l16_0ee134e0ea_10
        return value_104
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_environmentContai_da06c38d36"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    try:
        value_3 = local_t2p_l23_70c7383ef8_0
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l25_e68f9c066f_6 = _Cell(value_6)
        value_8 = local_t2p_l25_e68f9c066f_6
        value_9 = value_8
        local_t2p_l26_3953cfda15_9 = value_9
        local_t2p_l27_bbe1d21ecf_10 = 0.0
        while True:
            value_12 = local_t2p_l27_bbe1d21ecf_10
            value_13 = local_t2p_l26_3953cfda15_9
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
                value_20 = local_t2p_l26_3953cfda15_9
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l27_bbe1d21ecf_10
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
                value_26 = local_t2p_l24_80c640f929_1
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
                value_28 = local_t2p_l27_bbe1d21ecf_10
                value_29 = value_28 + 1.0
                local_t2p_l27_bbe1d21ecf_10 = value_29
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a(state, local_t2p_l28_fa5f01525c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l29_4c5d1997b2_2 = _Cell(value_2)
        value_4 = local_t2p_l29_4c5d1997b2_2
        value_5 = value_4
        local_t2p_l30_f4b3324412_5 = value_5
        local_t2p_l31_c45a39a612_6 = 0.0
        while True:
            value_8 = local_t2p_l31_c45a39a612_6
            value_9 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
            value_9 = value_9._value if not value_9._state else value_9.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                value_16 = value_16._value if not value_16._state else value_16.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l31_c45a39a612_6
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l28_fa5f01525c_0
                value_25 = value_23 != value_24
                if value_25:
                    value_26 = local_t2p_l30_f4b3324412_5
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                    value_28 = value_28._value if not value_28._state else value_28.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l31_c45a39a612_6
                    value_31 = value_30
                    if math.isnan(value_31):
                        value_31 = 0
                    elif math.isinf(value_31):
                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                    else:
                        value_31 = int(value_31)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    if value_32 < 0 or value_32 >= len(value_29.cells):
                        raise PortableFault(1, None)
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    value_34 = value_27.capacity
                    try:
                        value_27.cells.append(_Cell(value_33))
                        value_35 = len(value_27.cells)
                        value_27.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                        if value_27.capacity != value_34:
                            value_27.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l31_c45a39a612_6
                value_37 = value_36 + 1.0
                local_t2p_l31_c45a39a612_6 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l30_f4b3324412_5
        state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f.value = value_38
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessEnviro_30d619922a(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_30d619922a"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    try:
        value_3 = local_t2p_l32_adacdc6612_0
        value_4 = value_3 == ""
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l32_adacdc6612_0
            value_7 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_6, 61.0, True)
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l32_adacdc6612_0
            value_10 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_9, 0.0, True)
            value_8 = value_10
        value_11 = value_8
        if not value_8:
            value_12 = local_t2p_l33_2273933e52_1
            value_13 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_12, 0.0, True)
            value_11 = value_13
        if value_11:
            return False
        else:
            pass
        value_14 = local_t2p_l32_adacdc6612_0
        value_15 = fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_14, True)
        local_t2p_l34_ff37ecc8ca_15 = value_15
        value_17 = local_t2p_l34_ff37ecc8ca_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        if value_19:
            local_t2p_l35_b2aa569bbd_19 = 0.0
            while True:
                value_21 = local_t2p_l35_b2aa569bbd_19
                value_22 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                value_22 = value_22._value if not value_22._state else value_22.get()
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
                    value_29 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                    value_29 = value_29._value if not value_29._state else value_29.get()
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l35_b2aa569bbd_19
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
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                    value_37 = local_t2p_l32_adacdc6612_0
                    value_38 = value_36 == value_37
                    if value_38:
                        value_39 = None
                        try:
                            value_41 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                            value_41 = value_41._value if not value_41._state else value_41.get()
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41._value if not value_41._state else value_41.get()
                            value_43 = local_t2p_l35_b2aa569bbd_19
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
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46._value if not value_46._state else value_46.get()
                            value_40 = value_47
                        except PortableFault as value_48:
                            value_39 = value_48
                            value_40 = None
                        value_49 = local_t2p_l33_2273933e52_1
                        if value_39 is not None:
                            raise value_39
                        value_40._cell(1).value = value_49
                        return True
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_50 = local_t2p_l35_b2aa569bbd_19
                    value_51 = value_50 + 1.0
                    local_t2p_l35_b2aa569bbd_19 = value_51
                except _Continue:
                    continue
                except _Break:
                    break
            value_52 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
            value_52 = value_52._value if not value_52._state else value_52.get()
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = local_t2p_l32_adacdc6612_0
            value_55 = local_t2p_l33_2273933e52_1
            value_56 = Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(value_54, value_55, True, False, True)
            local_t2p_l36_817f2a98e4_56 = _Cell(value_56)
            value_58 = local_t2p_l36_817f2a98e4_56
            value_59 = value_58
            value_60 = value_53.capacity
            try:
                value_53.cells.append(_Cell(value_59))
                value_61 = len(value_53.cells)
                value_53.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                if value_53.capacity != value_60:
                    value_53.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_62 = local_t2p_l32_adacdc6612_0
            value_63 = _host_process("environment", value_62, state._entry_mode, 1, "t2p: native environment lookup is unavailable")
            value_64 = _Tuple([_Cell(value_63[0]), _Cell(value_63[1])])
            local_t2p_l37_91a9f6584d_64 = value_64
            value_66 = local_t2p_l37_91a9f6584d_64
            value_67 = value_66.cells[0]
            value_67 = value_67._value if not value_67._state else value_67.get()
            value_68 = local_t2p_l37_91a9f6584d_64
            value_69 = value_68.cells[1]
            value_69 = value_69._value if not value_69._state else value_69.get()
            value_70 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_67, value_69)
            local_t2p_l38_1ba6fabe56_70 = _Cell(value_70)
            value_72 = local_t2p_l38_1ba6fabe56_70
            value_73 = value_72
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
            local_t2p_l39_f5e4bdac94_75 = value_75
            value_77 = local_t2p_l32_adacdc6612_0
            value_78 = fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a(state, value_77, True)
            value_79 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
            value_79 = value_79._value if not value_79._state else value_79.get()
            if value_79 is None:
                raise PortableFault(1, None)
            value_80 = value_79._value if not value_79._state else value_79.get()
            value_81 = local_t2p_l32_adacdc6612_0
            value_82 = local_t2p_l33_2273933e52_1
            value_83 = local_t2p_l39_f5e4bdac94_75
            value_84 = Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(value_81, value_82, True, True, value_83)
            local_t2p_l40_8779ef86a9_84 = _Cell(value_84)
            value_86 = local_t2p_l40_8779ef86a9_84
            value_87 = value_86
            value_88 = value_80.capacity
            try:
                value_80.cells.append(_Cell(value_87))
                value_89 = len(value_80.cells)
                value_80.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                if value_80.capacity != value_88:
                    value_80.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessEnviro_06322ac05b(state, local_t2p_l41_2e65edf862_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessEnviro_06322ac05b"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
    try:
        value_2 = local_t2p_l41_2e65edf862_0
        value_3 = value_2 == ""
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l41_2e65edf862_0
            value_6 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_5, 61.0, True)
            value_4 = value_6
        value_7 = value_4
        if not value_4:
            value_8 = local_t2p_l41_2e65edf862_0
            value_9 = fn_t2p_rt_host_process_ts_environmentContai_da06c38d36(state, value_8, 0.0, True)
            value_7 = value_9
        if value_7:
            return None
        else:
            pass
        local_t2p_l42_cf6373f4d7_9 = 0.0
        while True:
            value_11 = local_t2p_l42_cf6373f4d7_9
            value_12 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
            value_12 = value_12._value if not value_12._state else value_12.get()
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
                value_19 = value_19._value if not value_19._state else value_19.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l42_cf6373f4d7_9
                value_22 = value_21
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                local_t2p_l43_afdf41e8b9_24 = value_24
                value_26 = local_t2p_l43_afdf41e8b9_24
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = local_t2p_l41_2e65edf862_0
                value_30 = value_28 == value_29
                if value_30:
                    value_31 = local_t2p_l43_afdf41e8b9_24
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                    if value_33:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l43_afdf41e8b9_24
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36._value if not value_36._state else value_36.get()
                            value_35 = value_37
                        except PortableFault as value_38:
                            value_34 = value_38
                            value_35 = None
                        if value_34 is not None:
                            raise value_34
                        value_35._cell(2).value = False
                        value_39 = None
                        try:
                            value_41 = local_t2p_l43_afdf41e8b9_24
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41._value if not value_41._state else value_41.get()
                            value_40 = value_42
                        except PortableFault as value_43:
                            value_39 = value_43
                            value_40 = None
                        if value_39 is not None:
                            raise value_39
                        value_40._cell(1).value = ""
                    else:
                        value_44 = local_t2p_l41_2e65edf862_0
                        value_45 = fn_t2p_rt_host_process_ts_environmentForget_66cbc9db9a(state, value_44, True)
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l42_cf6373f4d7_9
                value_47 = value_46 + 1.0
                local_t2p_l42_cf6373f4d7_9 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = local_t2p_l41_2e65edf862_0
        value_49 = _host_process("environment", value_48, state._entry_mode, 1, "t2p: native environment lookup is unavailable")
        value_50 = _Tuple([_Cell(value_49[0]), _Cell(value_49[1])])
        local_t2p_l44_98e87f3811_50 = value_50
        value_52 = local_t2p_l44_98e87f3811_50
        value_53 = value_52.cells[0]
        value_53 = value_53._value if not value_53._state else value_53.get()
        value_54 = local_t2p_l44_98e87f3811_50
        value_55 = value_54.cells[1]
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_53, value_55)
        local_t2p_l45_43479e4ff3_56 = _Cell(value_56)
        value_58 = local_t2p_l45_43479e4ff3_56
        value_59 = value_58
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
        if value_61:
            value_62 = state.global_t2p_rt_host_process_ts_environmentChange_55d33fb06f
            value_62 = value_62._value if not value_62._state else value_62.get()
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = local_t2p_l41_2e65edf862_0
            value_65 = Type_t2p_rt_host_process_ts_HostEnvironmentCh_29f7d2bc23(value_64, "", False, False, True)
            local_t2p_l46_1d7e83e9bb_65 = _Cell(value_65)
            value_67 = local_t2p_l46_1d7e83e9bb_65
            value_68 = value_67
            value_69 = value_63.capacity
            try:
                value_63.cells.append(_Cell(value_68))
                value_70 = len(value_63.cells)
                value_63.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                if value_63.capacity != value_69:
                    value_63.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessWorkin_8c1f50a311"
    try:
        value_1 = _host_process("cwd", None, state._entry_mode, 1, "t2p: native working directory is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84"
    try:
        value_1 = _host_process("platform", None, state._entry_mode, 1, "t2p: executing-provider platform is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessMachin_31f9f12900(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessMachin_31f9f12900"
    try:
        value_1 = _host_process("machine", None, state._entry_mode, 1, "t2p: executing-provider instruction set is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostOperatingSyst_03b02fbb9c(state) -> str:
    "Generated function: fn_t2p_rt_host_process_ts_hostOperatingSyst_03b02fbb9c"
    try:
        value_1 = _host_process("os_release", None, state._entry_mode, 1, "t2p: executing-provider OS release is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessId_553_8426ab8a8e(state) -> float:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessId_553_8426ab8a8e"
    try:
        value_1 = _host_process("pid", None, state._entry_mode, 1, "t2p: native process identity is unavailable")
        value_2 = value_1
        value_3 = float(value_2)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff"
    try:
        value_1 = _host_process("entry", None, state._entry_mode, 1, "t2p: artifact entry/import mode is not supported by this host")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessExit_5_0ed1a6f1cf(state, local_t2p_l47_e24738c294_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessExit_5_0ed1a6f1cf"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
    try:
        value_2 = local_t2p_l47_e24738c294_0
        local_t2p_l48_6e13c3f6c3_2 = value_2
        value_4 = local_t2p_l48_6e13c3f6c3_2
        value_5 = value_4
        if math.isnan(value_5):
            value_5 = 0
        elif math.isinf(value_5):
            value_5 = ((1 << 31) - 1) if value_5 > 0 else -(1 << 31)
        else:
            value_5 = int(value_5)
        value_6 = int(value_5) & ((1 << 32) - 1)
        if value_6 >= (1 << 31):
            value_6 -= (1 << 32)
        local_t2p_l49_dfa465f779_6 = value_6
        value_8 = local_t2p_l49_dfa465f779_6
        value_9 = float(value_8)
        value_10 = local_t2p_l48_6e13c3f6c3_2
        value_11 = value_9 != value_10
        if value_11:
            raise PortableFault(1, "t2p: host process exit requires an exact signed32 code")
        else:
            pass
        value_12 = local_t2p_l49_dfa465f779_6
        raise _Exit(value_12)
        value_13 = None
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostProcessFinish_4c502ab049(state) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostProcessFinish_4c502ab049"
    try:
        state._native.finish()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStdoutText_61_9aa02de85a(state, local_t2p_l50_a93244f920_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutText_61_9aa02de85a"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
    try:
        value_2 = local_t2p_l50_a93244f920_0
        local_t2p_l51_495981ac44_2 = value_2
        value_4 = local_t2p_l51_495981ac44_2
        value_5 = local_t2p_l51_495981ac44_2
        value_6 = len(value_5.encode('utf-8'))
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = value_4.encode('utf-8')
        if 0 < 0 or value_7 < 0 or 0 > len(value_8) or value_7 > len(value_8) - 0:
            raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
        value_9 = []
        for value_10 in range(0, 0 + value_7):
            value_11 = value_8[value_10]
            if not (0 <= value_11 <= 255) or value_11 % 1 != 0:
                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
            value_9.append(_Cell(int(value_11)))
        value_12 = _Vector(value_9, len(value_9))
        value_13 = bytes(cell.get() for cell in value_12.cells)
        if value_13:
            try:
                sys.stdout.flush()
                value_14 = sys.stdout.buffer.fileno()
                value_15 = 0
                while value_15 < len(value_13):
                    value_16 = os.write(value_14, value_13[value_15:])
                    if value_16 is None or value_16 <= 0:
                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    value_15 += value_16
            except (OSError, AttributeError, ValueError):
                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
        value_17 = None
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3(state, local_t2p_l52_4223434bf1_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrText_62_3b67e0ecf3"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
    try:
        value_2 = local_t2p_l52_4223434bf1_0
        local_t2p_l53_5fc9cb59f5_2 = value_2
        value_4 = local_t2p_l53_5fc9cb59f5_2
        value_5 = local_t2p_l53_5fc9cb59f5_2
        value_6 = len(value_5.encode('utf-8'))
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = value_4.encode('utf-8')
        if 0 < 0 or value_7 < 0 or 0 > len(value_8) or value_7 > len(value_8) - 0:
            raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
        value_9 = []
        for value_10 in range(0, 0 + value_7):
            value_11 = value_8[value_10]
            if not (0 <= value_11 <= 255) or value_11 % 1 != 0:
                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
            value_9.append(_Cell(int(value_11)))
        value_12 = _Vector(value_9, len(value_9))
        value_13 = bytes(cell.get() for cell in value_12.cells)
        if value_13:
            try:
                sys.stderr.flush()
                value_14 = sys.stderr.buffer.fileno()
                value_15 = 0
                while value_15 < len(value_13):
                    value_16 = os.write(value_14, value_13[value_15:])
                    if value_16 is None or value_16 <= 0:
                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    value_15 += value_16
            except (OSError, AttributeError, ValueError):
                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
        value_17 = None
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStdoutIsTermi_c0ff242a4f(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutIsTermi_c0ff242a4f"
    try:
        value_1 = _host_process("terminal", 1, state._entry_mode, 1, "t2p: native standard-stream terminal query is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStdoutIsPipe__07a66b231b(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutIsPipe__07a66b231b"
    try:
        value_1 = _host_process("pipe", 1, state._entry_mode, 1, "t2p: native standard-stream type query is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStdoutBytes_6_c92135afd5(state, local_t2p_l54_0591951947_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStdoutBytes_6_c92135afd5"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
    try:
        value_2 = local_t2p_l54_0591951947_0
        local_t2p_l55_88de113ff7_2 = value_2
        value_4 = local_t2p_l55_88de113ff7_2
        if value_4 is None:
            raise PortableFault(1, "t2p: native standard-stream output requires octets")
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l55_88de113ff7_2
        if value_6 is None:
            raise PortableFault(1, "t2p: native standard-stream output requires octets")
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if 0 < 0 or value_9 < 0 or 0 > len(value_5.cells) or value_9 > len(value_5.cells) - 0:
            raise PortableFault(1, "t2p: native standard-stream output requires octets")
        value_10 = []
        for value_11 in range(0, 0 + value_9):
            value_12 = value_5.cells[value_11]
            value_12 = value_12._value if not value_12._state else value_12.get()
            if not (0 <= value_12 <= 255) or value_12 % 1 != 0:
                raise PortableFault(1, "t2p: native standard-stream output requires octets")
            value_10.append(_Cell(int(value_12)))
        value_13 = _Vector(value_10, len(value_10))
        value_14 = bytes(cell.get() for cell in value_13.cells)
        if value_14:
            try:
                sys.stdout.flush()
                value_15 = sys.stdout.buffer.fileno()
                value_16 = 0
                while value_16 < len(value_14):
                    value_17 = os.write(value_15, value_14[value_16:])
                    if value_17 is None or value_17 <= 0:
                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    value_16 += value_17
            except (OSError, AttributeError, ValueError):
                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
        value_18 = None
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStderrBytes_6_e659dc1ba8(state, local_t2p_l56_3eec12e389_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrBytes_6_e659dc1ba8"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
    try:
        value_2 = local_t2p_l56_3eec12e389_0
        local_t2p_l57_b6d032597d_2 = value_2
        value_4 = local_t2p_l57_b6d032597d_2
        if value_4 is None:
            raise PortableFault(1, "t2p: native standard-stream output requires octets")
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l57_b6d032597d_2
        if value_6 is None:
            raise PortableFault(1, "t2p: native standard-stream output requires octets")
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if 0 < 0 or value_9 < 0 or 0 > len(value_5.cells) or value_9 > len(value_5.cells) - 0:
            raise PortableFault(1, "t2p: native standard-stream output requires octets")
        value_10 = []
        for value_11 in range(0, 0 + value_9):
            value_12 = value_5.cells[value_11]
            value_12 = value_12._value if not value_12._state else value_12.get()
            if not (0 <= value_12 <= 255) or value_12 % 1 != 0:
                raise PortableFault(1, "t2p: native standard-stream output requires octets")
            value_10.append(_Cell(int(value_12)))
        value_13 = _Vector(value_10, len(value_10))
        value_14 = bytes(cell.get() for cell in value_13.cells)
        if value_14:
            try:
                sys.stderr.flush()
                value_15 = sys.stderr.buffer.fileno()
                value_16 = 0
                while value_16 < len(value_14):
                    value_17 = os.write(value_15, value_14[value_16:])
                    if value_17 is None or value_17 <= 0:
                        raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
                    value_16 += value_17
            except (OSError, AttributeError, ValueError):
                raise PortableFault(1, "t2p: native standard-stream output failed; source stream error handling is not translated yet")
        value_18 = None
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStderrIsPipe__778b974eed(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrIsPipe__778b974eed"
    try:
        value_1 = _host_process("pipe", 2, state._entry_mode, 1, "t2p: native standard-stream type query is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostStderrIsTermi_b671fa432a(state) -> bool:
    "Generated function: fn_t2p_rt_host_process_ts_hostStderrIsTermi_b671fa432a"
    try:
        value_1 = _host_process("terminal", 2, state._entry_mode, 1, "t2p: native standard-stream terminal query is unavailable")
        value_2 = value_1
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_hostLaunchEnviron_6494e26da8(state, local_t2p_l58_6c79e4146d_0, _by_value=False):
    "Generated function: fn_t2p_rt_host_process_ts_hostLaunchEnviron_6494e26da8"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
    try:
        value_2 = local_t2p_l58_6c79e4146d_0
        value_3 = _host_process("environment", value_2, state._entry_mode, 1, "t2p: native environment lookup is unavailable")
        value_4 = _Tuple([_Cell(value_3[0]), _Cell(value_3[1])])
        local_t2p_l59_1390630493_4 = value_4
        value_6 = local_t2p_l59_1390630493_4
        value_7 = value_6.cells[0]
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l59_1390630493_4
        value_9 = value_8.cells[1]
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = Type_t2p_rt_host_process_ts_HostEnvironmentRe_48a0f134f0(value_7, value_9)
        local_t2p_l60_9f8a8b22eb_10 = _Cell(value_10)
        value_12 = local_t2p_l60_9f8a8b22eb_10
        value_13 = value_12
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_host_process_ts_environmentChange_3e7a538461(state):
    "Generated function: fn_t2p_rt_host_process_ts_environmentChange_3e7a538461"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
