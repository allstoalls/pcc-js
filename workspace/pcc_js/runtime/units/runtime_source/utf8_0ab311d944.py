# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(_RecordFields):
    "Source record: t2p_u7432705f72745f757466385f7473_s557466384465636f6465725f313936"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_remaining_43e3ece73f(self):
        return self._cell(1)

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(2)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(3)

def fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = local_t2p_l1_135d58562b_2
        value_6 = len(value_5.encode('utf-8'))
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = value_4.encode('utf-8')
        if 0 < 0 or value_7 < 0 or 0 > len(value_8) or value_7 > len(value_8) - 0:
            raise PortableFault(1, "t2p: invalid native filesystem request")
        value_9 = []
        for value_10 in range(0, 0 + value_7):
            value_11 = value_8[value_10]
            if not (0 <= value_11 <= 255) or value_11 % 1 != 0:
                raise PortableFault(1, "t2p: invalid native filesystem request")
            value_9.append(_Cell(float(value_11)))
        value_12 = _Vector(value_9, len(value_9))
        local_t2p_l2_2f5406a576_12 = _Cell(value_12)
        value_14 = local_t2p_l2_2f5406a576_12
        value_15 = value_14
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state):
    "Generated function: fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a"
    try:
        value_1 = Type_t2p_rt_utf8_ts_Utf8Decoder_196____2de4a845c8(0.0, 0.0, 128.0, 191.0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        value_4 = value_3
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_utf8_ts_scalar_646____a59a837417(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_utf8_ts_scalar_646____a59a837417"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l5_b0cb50bf84_1
        value_4 = value_3 < 65536.0
        if value_4:
            value_5 = local_t2p_l4_683efe3e44_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = local_t2p_l5_b0cb50bf84_1
            value_8 = value_6.capacity
            try:
                value_6.cells.append(_Cell(value_7))
                value_9 = len(value_6.cells)
                value_6.capacity = value_8 if value_9 <= value_8 else max(value_9, max(1, value_8 * 2))
                if value_6.capacity != value_8:
                    value_6.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_10 = local_t2p_l5_b0cb50bf84_1
            value_11 = value_10 - 65536.0
            local_t2p_l6_67104717c4_11 = value_11
            value_13 = local_t2p_l4_683efe3e44_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = local_t2p_l6_67104717c4_11
            value_16 = local_t2p_l6_67104717c4_11
            if 1024.0 == 0.0:
                value_17 = float('nan')
            else:
                try:
                    value_17 = math.fmod(value_16, 1024.0)
                except ValueError:
                    value_17 = float('nan')
            value_18 = value_15 - value_17
            if 1024.0 == 0.0:
                value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 1024.0))
            else:
                value_19 = value_18 / 1024.0
            value_20 = 55296.0 + value_19
            value_21 = value_14.capacity
            try:
                value_14.cells.append(_Cell(value_20))
                value_22 = len(value_14.cells)
                value_14.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                if value_14.capacity != value_21:
                    value_14.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_23 = local_t2p_l4_683efe3e44_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = local_t2p_l6_67104717c4_11
            if 1024.0 == 0.0:
                value_26 = float('nan')
            else:
                try:
                    value_26 = math.fmod(value_25, 1024.0)
                except ValueError:
                    value_26 = float('nan')
            value_27 = 56320.0 + value_26
            value_28 = value_24.capacity
            try:
                value_24.cells.append(_Cell(value_27))
                value_29 = len(value_24.cells)
                value_24.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                if value_24.capacity != value_28:
                    value_24.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
    try:
        value_4 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_4 = _Cell(value_4)
        value_6 = local_t2p_l10_bfb1783f2d_4
        value_7 = value_6
        local_t2p_l11_3de17e38ad_7 = value_7
        local_t2p_l12_ce5cecb714_8 = 0.0
        while True:
            value_10 = local_t2p_l12_ce5cecb714_8
            value_11 = local_t2p_l8_73d7c64049_1
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l8_73d7c64049_1
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l12_ce5cecb714_8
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
                local_t2p_l13_7c5e0b83ce_23 = value_23
                value_25 = local_t2p_l13_7c5e0b83ce_23
                value_26 = value_25 < 0.0
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l13_7c5e0b83ce_23
                    value_29 = value_28 > 255.0
                    value_27 = value_29
                value_30 = value_27
                if not value_27:
                    value_31 = local_t2p_l13_7c5e0b83ce_23
                    if 1.0 == 0.0:
                        value_32 = float('nan')
                    else:
                        try:
                            value_32 = math.fmod(value_31, 1.0)
                        except ValueError:
                            value_32 = float('nan')
                    value_33 = value_32 != 0.0
                    value_30 = value_33
                if value_30:
                    raise PortableFault(1, "t2p: UTF8 decoder requires UInt8 values")
                else:
                    pass
                value_34 = local_t2p_l7_cf2c831fd4_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                value_37 = value_36 != 0.0
                if value_37:
                    value_38 = local_t2p_l13_7c5e0b83ce_23
                    value_39 = local_t2p_l7_cf2c831fd4_0
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                    value_42 = value_38 < value_41
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l13_7c5e0b83ce_23
                        value_45 = local_t2p_l7_cf2c831fd4_0
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                        value_48 = value_44 > value_47
                        value_43 = value_48
                    if value_43:
                        value_49 = local_t2p_l11_3de17e38ad_7
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = value_50.capacity
                        try:
                            value_50.cells.append(_Cell(65533.0))
                            value_52 = len(value_50.cells)
                            value_50.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                            if value_50.capacity != value_51:
                                value_50.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_53 = None
                        try:
                            value_55 = local_t2p_l7_cf2c831fd4_0
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55._value if not value_55._state else value_55.get()
                            value_54 = value_56
                        except PortableFault as value_57:
                            value_53 = value_57
                            value_54 = None
                        if value_53 is not None:
                            raise value_53
                        value_54._cell(1).value = 0.0
                        value_58 = None
                        try:
                            value_60 = local_t2p_l7_cf2c831fd4_0
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60._value if not value_60._state else value_60.get()
                            value_59 = value_61
                        except PortableFault as value_62:
                            value_58 = value_62
                            value_59 = None
                        if value_58 is not None:
                            raise value_58
                        value_59._cell(0).value = 0.0
                        value_63 = None
                        try:
                            value_65 = local_t2p_l7_cf2c831fd4_0
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65._value if not value_65._state else value_65.get()
                            value_64 = value_66
                        except PortableFault as value_67:
                            value_63 = value_67
                            value_64 = None
                        if value_63 is not None:
                            raise value_63
                        value_64._cell(2).value = 128.0
                        value_68 = None
                        try:
                            value_70 = local_t2p_l7_cf2c831fd4_0
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70._value if not value_70._state else value_70.get()
                            value_69 = value_71
                        except PortableFault as value_72:
                            value_68 = value_72
                            value_69 = None
                        if value_68 is not None:
                            raise value_68
                        value_69._cell(3).value = 191.0
                        value_73 = local_t2p_l12_ce5cecb714_8
                        value_74 = value_73 - 1.0
                        local_t2p_l12_ce5cecb714_8 = value_74
                        raise _Continue()
                    else:
                        pass
                    value_75 = None
                    try:
                        value_77 = local_t2p_l7_cf2c831fd4_0
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_76 = value_78
                    except PortableFault as value_79:
                        value_75 = value_79
                        value_76 = None
                    value_80 = local_t2p_l7_cf2c831fd4_0
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                    value_83 = value_82 * 64.0
                    value_84 = local_t2p_l13_7c5e0b83ce_23
                    value_85 = value_83 + value_84
                    value_86 = value_85 - 128.0
                    if value_75 is not None:
                        raise value_75
                    value_76._cell(0).value = value_86
                    value_87 = None
                    try:
                        value_89 = local_t2p_l7_cf2c831fd4_0
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_88 = value_90
                    except PortableFault as value_91:
                        value_87 = value_91
                        value_88 = None
                    value_92 = local_t2p_l7_cf2c831fd4_0
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                    value_95 = value_94 - 1.0
                    if value_87 is not None:
                        raise value_87
                    value_88._cell(1).value = value_95
                    value_96 = None
                    try:
                        value_98 = local_t2p_l7_cf2c831fd4_0
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98._value if not value_98._state else value_98.get()
                        value_97 = value_99
                    except PortableFault as value_100:
                        value_96 = value_100
                        value_97 = None
                    if value_96 is not None:
                        raise value_96
                    value_97._cell(2).value = 128.0
                    value_101 = None
                    try:
                        value_103 = local_t2p_l7_cf2c831fd4_0
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_102 = value_104
                    except PortableFault as value_105:
                        value_101 = value_105
                        value_102 = None
                    if value_101 is not None:
                        raise value_101
                    value_102._cell(3).value = 191.0
                    value_106 = local_t2p_l7_cf2c831fd4_0
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106._value if not value_106._state else value_106.get()
                    value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                    value_109 = value_108 == 0.0
                    if value_109:
                        value_110 = local_t2p_l11_3de17e38ad_7
                        value_111 = local_t2p_l7_cf2c831fd4_0
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111._value if not value_111._state else value_111.get()
                        value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                        value_114 = fn_t2p_rt_utf8_ts_scalar_646____a59a837417(state, value_110, value_113, True)
                        value_115 = None
                        try:
                            value_117 = local_t2p_l7_cf2c831fd4_0
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_116 = value_118
                        except PortableFault as value_119:
                            value_115 = value_119
                            value_116 = None
                        if value_115 is not None:
                            raise value_115
                        value_116._cell(0).value = 0.0
                    else:
                        pass
                else:
                    value_120 = local_t2p_l13_7c5e0b83ce_23
                    value_121 = value_120 < 128.0
                    if value_121:
                        value_122 = local_t2p_l11_3de17e38ad_7
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122._value if not value_122._state else value_122.get()
                        value_124 = local_t2p_l13_7c5e0b83ce_23
                        value_125 = value_123.capacity
                        try:
                            value_123.cells.append(_Cell(value_124))
                            value_126 = len(value_123.cells)
                            value_123.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                            if value_123.capacity != value_125:
                                value_123.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_127 = local_t2p_l13_7c5e0b83ce_23
                        value_128 = value_127 >= 194.0
                        value_129 = value_128
                        if value_128:
                            value_130 = local_t2p_l13_7c5e0b83ce_23
                            value_131 = value_130 <= 223.0
                            value_129 = value_131
                        if value_129:
                            value_132 = None
                            try:
                                value_134 = local_t2p_l7_cf2c831fd4_0
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134._value if not value_134._state else value_134.get()
                                value_133 = value_135
                            except PortableFault as value_136:
                                value_132 = value_136
                                value_133 = None
                            value_137 = local_t2p_l13_7c5e0b83ce_23
                            value_138 = value_137 - 192.0
                            if value_132 is not None:
                                raise value_132
                            value_133._cell(0).value = value_138
                            value_139 = None
                            try:
                                value_141 = local_t2p_l7_cf2c831fd4_0
                                if value_141 is None:
                                    raise PortableFault(1, None)
                                value_142 = value_141._value if not value_141._state else value_141.get()
                                value_140 = value_142
                            except PortableFault as value_143:
                                value_139 = value_143
                                value_140 = None
                            if value_139 is not None:
                                raise value_139
                            value_140._cell(1).value = 1.0
                        else:
                            value_144 = local_t2p_l13_7c5e0b83ce_23
                            value_145 = value_144 >= 224.0
                            value_146 = value_145
                            if value_145:
                                value_147 = local_t2p_l13_7c5e0b83ce_23
                                value_148 = value_147 <= 239.0
                                value_146 = value_148
                            if value_146:
                                value_149 = None
                                try:
                                    value_151 = local_t2p_l7_cf2c831fd4_0
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151._value if not value_151._state else value_151.get()
                                    value_150 = value_152
                                except PortableFault as value_153:
                                    value_149 = value_153
                                    value_150 = None
                                value_154 = local_t2p_l13_7c5e0b83ce_23
                                value_155 = value_154 - 224.0
                                if value_149 is not None:
                                    raise value_149
                                value_150._cell(0).value = value_155
                                value_156 = None
                                try:
                                    value_158 = local_t2p_l7_cf2c831fd4_0
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158._value if not value_158._state else value_158.get()
                                    value_157 = value_159
                                except PortableFault as value_160:
                                    value_156 = value_160
                                    value_157 = None
                                if value_156 is not None:
                                    raise value_156
                                value_157._cell(1).value = 2.0
                                value_161 = None
                                try:
                                    value_163 = local_t2p_l7_cf2c831fd4_0
                                    if value_163 is None:
                                        raise PortableFault(1, None)
                                    value_164 = value_163._value if not value_163._state else value_163.get()
                                    value_162 = value_164
                                except PortableFault as value_165:
                                    value_161 = value_165
                                    value_162 = None
                                value_166 = local_t2p_l13_7c5e0b83ce_23
                                value_167 = value_166 == 224.0
                                if value_167:
                                    value_168 = 160.0
                                else:
                                    value_168 = 128.0
                                if value_161 is not None:
                                    raise value_161
                                value_162._cell(2).value = value_168
                                value_169 = None
                                try:
                                    value_171 = local_t2p_l7_cf2c831fd4_0
                                    if value_171 is None:
                                        raise PortableFault(1, None)
                                    value_172 = value_171._value if not value_171._state else value_171.get()
                                    value_170 = value_172
                                except PortableFault as value_173:
                                    value_169 = value_173
                                    value_170 = None
                                value_174 = local_t2p_l13_7c5e0b83ce_23
                                value_175 = value_174 == 237.0
                                if value_175:
                                    value_176 = 159.0
                                else:
                                    value_176 = 191.0
                                if value_169 is not None:
                                    raise value_169
                                value_170._cell(3).value = value_176
                            else:
                                value_177 = local_t2p_l13_7c5e0b83ce_23
                                value_178 = value_177 >= 240.0
                                value_179 = value_178
                                if value_178:
                                    value_180 = local_t2p_l13_7c5e0b83ce_23
                                    value_181 = value_180 <= 244.0
                                    value_179 = value_181
                                if value_179:
                                    def value_182():
                                        nonlocal local_t2p_l12_ce5cecb714_8, local_t2p_l13_7c5e0b83ce_23, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2
                                        value_183 = None
                                        try:
                                            value_185 = local_t2p_l7_cf2c831fd4_0
                                            if value_185 is None:
                                                raise PortableFault(1, None)
                                            value_186 = value_185._value if not value_185._state else value_185.get()
                                            value_184 = value_186
                                        except PortableFault as value_187:
                                            value_183 = value_187
                                            value_184 = None
                                        value_188 = local_t2p_l13_7c5e0b83ce_23
                                        value_189 = value_188 - 240.0
                                        if value_183 is not None:
                                            raise value_183
                                        value_184._cell(0).value = value_189
                                        value_190 = None
                                        try:
                                            value_192 = local_t2p_l7_cf2c831fd4_0
                                            if value_192 is None:
                                                raise PortableFault(1, None)
                                            value_193 = value_192._value if not value_192._state else value_192.get()
                                            value_191 = value_193
                                        except PortableFault as value_194:
                                            value_190 = value_194
                                            value_191 = None
                                        if value_190 is not None:
                                            raise value_190
                                        value_191._cell(1).value = 3.0
                                        value_195 = None
                                        try:
                                            value_197 = local_t2p_l7_cf2c831fd4_0
                                            if value_197 is None:
                                                raise PortableFault(1, None)
                                            value_198 = value_197._value if not value_197._state else value_197.get()
                                            value_196 = value_198
                                        except PortableFault as value_199:
                                            value_195 = value_199
                                            value_196 = None
                                        value_200 = local_t2p_l13_7c5e0b83ce_23
                                        value_201 = value_200 == 240.0
                                        if value_201:
                                            value_202 = 144.0
                                        else:
                                            value_202 = 128.0
                                        if value_195 is not None:
                                            raise value_195
                                        value_196._cell(2).value = value_202
                                        value_203 = None
                                        try:
                                            value_205 = local_t2p_l7_cf2c831fd4_0
                                            if value_205 is None:
                                                raise PortableFault(1, None)
                                            value_206 = value_205._value if not value_205._state else value_205.get()
                                            value_204 = value_206
                                        except PortableFault as value_207:
                                            value_203 = value_207
                                            value_204 = None
                                        value_208 = local_t2p_l13_7c5e0b83ce_23
                                        value_209 = value_208 == 244.0
                                        if value_209:
                                            value_210 = 143.0
                                        else:
                                            value_210 = 191.0
                                        if value_203 is not None:
                                            raise value_203
                                        value_204._cell(3).value = value_210
                                    value_182()
                                else:
                                    def value_211():
                                        nonlocal local_t2p_l12_ce5cecb714_8, local_t2p_l13_7c5e0b83ce_23, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2
                                        value_212 = local_t2p_l11_3de17e38ad_7
                                        if value_212 is None:
                                            raise PortableFault(1, None)
                                        value_213 = value_212._value if not value_212._state else value_212.get()
                                        value_214 = value_213.capacity
                                        try:
                                            value_213.cells.append(_Cell(65533.0))
                                            value_215 = len(value_213.cells)
                                            value_213.capacity = value_214 if value_215 <= value_214 else max(value_215, max(1, value_214 * 2))
                                            if value_213.capacity != value_214:
                                                value_213.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_211()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_216 = local_t2p_l12_ce5cecb714_8
                value_217 = value_216 + 1.0
                local_t2p_l12_ce5cecb714_8 = value_217
            except _Continue:
                continue
            except _Break:
                break
        value_218 = local_t2p_l9_48b1474cb7_2
        value_219 = value_218
        if value_218:
            value_220 = local_t2p_l7_cf2c831fd4_0
            if value_220 is None:
                raise PortableFault(1, None)
            value_221 = value_220._value if not value_220._state else value_220.get()
            value_222 = (value_221._fields[1].get() if value_221._addressed & (1 << 1) else value_221._fields[1])
            value_223 = value_222 != 0.0
            value_219 = value_223
        if value_219:
            value_224 = local_t2p_l11_3de17e38ad_7
            if value_224 is None:
                raise PortableFault(1, None)
            value_225 = value_224._value if not value_224._state else value_224.get()
            value_226 = value_225.capacity
            try:
                value_225.cells.append(_Cell(65533.0))
                value_227 = len(value_225.cells)
                value_225.capacity = value_226 if value_227 <= value_226 else max(value_227, max(1, value_226 * 2))
                if value_225.capacity != value_226:
                    value_225.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_228 = None
            try:
                value_230 = local_t2p_l7_cf2c831fd4_0
                if value_230 is None:
                    raise PortableFault(1, None)
                value_231 = value_230._value if not value_230._state else value_230.get()
                value_229 = value_231
            except PortableFault as value_232:
                value_228 = value_232
                value_229 = None
            if value_228 is not None:
                raise value_228
            value_229._cell(1).value = 0.0
            value_233 = None
            try:
                value_235 = local_t2p_l7_cf2c831fd4_0
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235._value if not value_235._state else value_235.get()
                value_234 = value_236
            except PortableFault as value_237:
                value_233 = value_237
                value_234 = None
            if value_233 is not None:
                raise value_233
            value_234._cell(0).value = 0.0
            value_238 = None
            try:
                value_240 = local_t2p_l7_cf2c831fd4_0
                if value_240 is None:
                    raise PortableFault(1, None)
                value_241 = value_240._value if not value_240._state else value_240.get()
                value_239 = value_241
            except PortableFault as value_242:
                value_238 = value_242
                value_239 = None
            if value_238 is not None:
                raise value_238
            value_239._cell(2).value = 128.0
            value_243 = None
            try:
                value_245 = local_t2p_l7_cf2c831fd4_0
                if value_245 is None:
                    raise PortableFault(1, None)
                value_246 = value_245._value if not value_245._state else value_245.get()
                value_244 = value_246
            except PortableFault as value_247:
                value_243 = value_247
                value_244 = None
            if value_243 is not None:
                raise value_243
            value_244._cell(3).value = 191.0
        else:
            pass
        value_248 = local_t2p_l11_3de17e38ad_7
        if value_248 is None:
            raise PortableFault(1, None)
        value_249 = value_248._value if not value_248._state else value_248.get()
        value_250 = 0.0
        if math.isnan(value_250):
            value_250 = 0
        elif math.isinf(value_250):
            value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
        else:
            value_250 = int(value_250)
        value_251 = int(value_250) & ((1 << 64) - 1)
        value_252 = local_t2p_l11_3de17e38ad_7
        if value_252 is None:
            raise PortableFault(1, None)
        value_253 = value_252._value if not value_252._state else value_252.get()
        value_254 = len(value_253.cells)
        value_255 = int(value_254) & ((1 << 64) - 1)
        value_256 = float(value_255)
        value_257 = value_256
        if math.isnan(value_257):
            value_257 = 0
        elif math.isinf(value_257):
            value_257 = ((1 << 64) - 1) if value_257 > 0 else 0
        else:
            value_257 = int(value_257)
        value_258 = int(value_257) & ((1 << 64) - 1)
        if value_251 < 0 or value_258 < value_251 or value_258 > len(value_249.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_259 = bytearray()
        for value_260 in range(value_251, value_258):
            value_261 = value_249.cells[value_260]
            value_261 = value_261._value if not value_261._state else value_261.get()
            if not (0 <= value_261 <= 65535) or int(value_261) != value_261:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_262 = int(value_261)
            value_259.append(value_262 & 255)
            value_259.append(value_262 >> 8)
        try:
            value_263 = value_259.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_263
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_utf8_ts_t2p_inert_static_bootstra_82690f7260(state) -> None:
    "Generated function: fn_t2p_rt_utf8_ts_t2p_inert_static_bootstra_82690f7260"
    try:
        return None
    except _Return as returned:
        return returned.value
