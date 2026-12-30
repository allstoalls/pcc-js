# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2 >= 65.0
        value_4 = value_3
        if value_3:
            value_5 = local_t2p_l0_f2d30b3280_0
            value_6 = value_5 <= 90.0
            value_4 = value_6
        if value_4:
            value_8 = local_t2p_l0_f2d30b3280_0
            value_9 = value_8 + 32.0
            value_7 = value_9
        else:
            value_10 = local_t2p_l0_f2d30b3280_0
            value_7 = value_10
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e = False
def fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e(state, local_t2p_l1_135d58562b_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e, unit_a15cf9477fc1
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e:
        from pcc_js.runtime.units.runtime_source import intl_time_zones_7c8137a87a as unit_a15cf9477fc1
        _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l2_2f5406a576_5 = _Cell(value_5)
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7
        local_t2p_l3_4724bf89c3_8 = value_8
        value_10 = local_t2p_l3_4724bf89c3_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            return ""
        else:
            pass
        local_t2p_l4_683efe3e44_15 = 0.0
        while True:
            value_17 = local_t2p_l4_683efe3e44_15
            value_18 = state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4
            value_18 = value_18._value if not value_18._state else value_18.get()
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
                value_25 = state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4
                value_25 = value_25._value if not value_25._state else value_25.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l4_683efe3e44_15
                value_28 = value_27
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                value_31 = value_30.encode('utf-16-le')
                def value_32(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_33 = value_32(value_31)
                local_t2p_l5_b0cb50bf84_33 = _Cell(value_33)
                value_35 = local_t2p_l5_b0cb50bf84_33
                value_36 = value_35
                local_t2p_l6_67104717c4_36 = value_36
                local_t2p_l7_cf2c831fd4_37 = 0.0
                local_t2p_l8_73d7c64049_38 = 0.0
                while True:
                    value_40 = local_t2p_l8_73d7c64049_38
                    value_41 = local_t2p_l6_67104717c4_36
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
                        value_48 = local_t2p_l8_73d7c64049_38
                        value_49 = local_t2p_l6_67104717c4_36
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = len(value_50.cells)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = float(value_52)
                        value_54 = value_48 < value_53
                        value_55 = value_54
                        if value_54:
                            value_56 = local_t2p_l6_67104717c4_36
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = local_t2p_l8_73d7c64049_38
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
                        value_63 = local_t2p_l8_73d7c64049_38
                        value_64 = local_t2p_l7_cf2c831fd4_37
                        value_65 = value_63 - value_64
                        value_66 = local_t2p_l3_4724bf89c3_8
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66._value if not value_66._state else value_66.get()
                        value_68 = len(value_67.cells)
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        value_70 = float(value_69)
                        value_71 = value_65 == value_70
                        local_t2p_l9_48b1474cb7_71 = value_71
                        local_t2p_l10_bfb1783f2d_72 = 0.0
                        while True:
                            value_74 = local_t2p_l9_48b1474cb7_71
                            value_75 = value_74
                            if value_74:
                                value_76 = local_t2p_l10_bfb1783f2d_72
                                value_77 = local_t2p_l3_4724bf89c3_8
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77._value if not value_77._state else value_77.get()
                                value_79 = len(value_78.cells)
                                value_80 = int(value_79) & ((1 << 64) - 1)
                                value_81 = float(value_80)
                                value_82 = value_76 < value_81
                                value_75 = value_82
                            value_83 = value_75
                            if not value_83:
                                break
                            try:
                                def value_84():
                                    nonlocal local_t2p_l10_bfb1783f2d_72, local_t2p_l1_135d58562b_0, local_t2p_l4_683efe3e44_15, local_t2p_l7_cf2c831fd4_37, local_t2p_l8_73d7c64049_38, local_t2p_l9_48b1474cb7_71
                                    value_85 = local_t2p_l6_67104717c4_36
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85._value if not value_85._state else value_85.get()
                                    value_87 = local_t2p_l7_cf2c831fd4_37
                                    value_88 = local_t2p_l10_bfb1783f2d_72
                                    value_89 = value_87 + value_88
                                    value_90 = value_89
                                    if math.isnan(value_90):
                                        value_90 = 0
                                    elif math.isinf(value_90):
                                        value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                    else:
                                        value_90 = int(value_90)
                                    value_91 = int(value_90) & ((1 << 64) - 1)
                                    if value_91 < 0 or value_91 >= len(value_86.cells):
                                        raise PortableFault(1, None)
                                    value_92 = value_86.cells[value_91]
                                    value_92 = value_92._value if not value_92._state else value_92.get()
                                    value_93 = fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395(state, value_92, True)
                                    value_94 = local_t2p_l3_4724bf89c3_8
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94._value if not value_94._state else value_94.get()
                                    value_96 = local_t2p_l10_bfb1783f2d_72
                                    value_97 = value_96
                                    if math.isnan(value_97):
                                        value_97 = 0
                                    elif math.isinf(value_97):
                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                    else:
                                        value_97 = int(value_97)
                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                    if value_98 < 0 or value_98 >= len(value_95.cells):
                                        raise PortableFault(1, None)
                                    value_99 = value_95.cells[value_98]
                                    value_99 = value_99._value if not value_99._state else value_99.get()
                                    value_100 = fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395(state, value_99, True)
                                    value_101 = value_93 == value_100
                                    local_t2p_l9_48b1474cb7_71 = value_101
                                value_84()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_102():
                                    nonlocal local_t2p_l10_bfb1783f2d_72, local_t2p_l1_135d58562b_0, local_t2p_l4_683efe3e44_15, local_t2p_l7_cf2c831fd4_37, local_t2p_l8_73d7c64049_38, local_t2p_l9_48b1474cb7_71
                                    value_103 = local_t2p_l10_bfb1783f2d_72
                                    value_104 = value_103 + 1.0
                                    local_t2p_l10_bfb1783f2d_72 = value_104
                                value_102()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_105 = local_t2p_l9_48b1474cb7_71
                        if value_105:
                            local_t2p_l11_3de17e38ad_105 = 0.0
                            while True:
                                value_107 = local_t2p_l11_3de17e38ad_105
                                value_108 = local_t2p_l6_67104717c4_36
                                if value_108 is None:
                                    raise PortableFault(1, None)
                                value_109 = value_108._value if not value_108._state else value_108.get()
                                value_110 = len(value_109.cells)
                                value_111 = int(value_110) & ((1 << 64) - 1)
                                value_112 = float(value_111)
                                value_113 = value_107 < value_112
                                value_114 = value_113
                                if value_113:
                                    value_115 = local_t2p_l6_67104717c4_36
                                    if value_115 is None:
                                        raise PortableFault(1, None)
                                    value_116 = value_115._value if not value_115._state else value_115.get()
                                    value_117 = local_t2p_l11_3de17e38ad_105
                                    value_118 = value_117
                                    if math.isnan(value_118):
                                        value_118 = 0
                                    elif math.isinf(value_118):
                                        value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                                    else:
                                        value_118 = int(value_118)
                                    value_119 = int(value_118) & ((1 << 64) - 1)
                                    if value_119 < 0 or value_119 >= len(value_116.cells):
                                        raise PortableFault(1, None)
                                    value_120 = value_116.cells[value_119]
                                    value_120 = value_120._value if not value_120._state else value_120.get()
                                    value_121 = value_120 != 32.0
                                    value_114 = value_121
                                value_122 = value_114
                                if not value_122:
                                    break
                                try:
                                    def value_123():
                                        nonlocal local_t2p_l11_3de17e38ad_105, local_t2p_l1_135d58562b_0, local_t2p_l4_683efe3e44_15, local_t2p_l7_cf2c831fd4_37, local_t2p_l8_73d7c64049_38, local_t2p_l9_48b1474cb7_71
                                        value_124 = local_t2p_l11_3de17e38ad_105
                                        value_125 = value_124 + 1.0
                                        local_t2p_l11_3de17e38ad_105 = value_125
                                    value_123()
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
                            value_126 = local_t2p_l6_67104717c4_36
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_128 = 0.0
                            if math.isnan(value_128):
                                value_128 = 0
                            elif math.isinf(value_128):
                                value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                            else:
                                value_128 = int(value_128)
                            value_129 = int(value_128) & ((1 << 64) - 1)
                            value_130 = local_t2p_l11_3de17e38ad_105
                            value_131 = value_130
                            if math.isnan(value_131):
                                value_131 = 0
                            elif math.isinf(value_131):
                                value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                            else:
                                value_131 = int(value_131)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            if value_129 < 0 or value_132 < value_129 or value_132 > len(value_127.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_133 = bytearray()
                            for value_134 in range(value_129, value_132):
                                value_135 = value_127.cells[value_134]
                                value_135 = value_135._value if not value_135._state else value_135.get()
                                if not (0 <= value_135 <= 65535) or int(value_135) != value_135:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_136 = int(value_135)
                                value_133.append(value_136 & 255)
                                value_133.append(value_136 >> 8)
                            try:
                                value_137 = value_133.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            return value_137
                        else:
                            pass
                        value_138 = local_t2p_l8_73d7c64049_38
                        value_139 = value_138 + 1.0
                        local_t2p_l7_cf2c831fd4_37 = value_139
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_140 = local_t2p_l8_73d7c64049_38
                        value_141 = value_140 + 1.0
                        local_t2p_l8_73d7c64049_38 = value_141
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_142 = local_t2p_l4_683efe3e44_15
                value_143 = value_142 + 1.0
                local_t2p_l4_683efe3e44_15 = value_143
            except _Continue:
                continue
            except _Break:
                break
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17 = False
def fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17(state) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17, unit_978244ecfe9e, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17 = True
    try:
        value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TZ", True)
        local_t2p_l12_ce5cecb714_1 = value_1
        value_3 = local_t2p_l12_ce5cecb714_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5:
            value_7 = local_t2p_l12_ce5cecb714_1
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
            value_10 = fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e(state, value_9, True)
            value_6 = value_10
        else:
            value_6 = ""
        local_t2p_l13_7c5e0b83ce_10 = value_6
        value_12 = local_t2p_l13_7c5e0b83ce_10
        value_13 = value_12 == ""
        if value_13:
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.DateTimeFormat needs an IANA time zone from its host", True)
        else:
            pass
        value_15 = local_t2p_l13_7c5e0b83ce_10
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75 = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75(state, local_t2p_l14_1e0578a88a_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75 = True
    try:
        value_2 = local_t2p_l14_1e0578a88a_0
        value_3 = value_2.tag
        value_4 = value_3 == 1
        if value_4:
            value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Intl.DateTimeFormat called on null or undefined", True)
            return ""
        else:
            pass
        value_6 = local_t2p_l14_1e0578a88a_0
        value_7 = value_6.tag
        value_8 = value_7 == 0
        if value_8:
            value_9 = fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17(state)
            return value_9
        else:
            pass
        value_10 = local_t2p_l14_1e0578a88a_0
        value_11 = value_10.tag
        value_12 = value_11 != 7
        if value_12:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.DateTimeFormat primitive format options need object conversion", True)
            return ""
        else:
            pass
        value_14 = [_Cell(item) for item in ("localeMatcher", "calendar", "numberingSystem", "hour12", "hourCycle", "timeZone", "weekday", "era", "year", "month", "day", "dayPeriod", "hour", "minute", "second", "fractionalSecondDigits", "timeZoneName", "formatMatcher", "dateStyle", "timeStyle",)]
        value_15 = _Vector(value_14, 20)
        local_t2p_l15_c11a0aeb31_15 = _Cell(value_15)
        value_17 = local_t2p_l15_c11a0aeb31_15
        value_18 = value_17
        local_t2p_l16_0ee134e0ea_18 = value_18
        local_t2p_l17_abcbcd630c_19 = ""
        local_t2p_l18_8601e4b9fd_20 = 0.0
        while True:
            value_22 = local_t2p_l18_8601e4b9fd_20
            value_23 = local_t2p_l16_0ee134e0ea_18
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_22 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l14_1e0578a88a_0
                value_31 = local_t2p_l16_0ee134e0ea_18
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l18_8601e4b9fd_20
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
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_36, True)
                local_t2p_l19_4c1a73dcb3_37 = value_37
                value_39 = local_t2p_l19_4c1a73dcb3_37
                value_40 = value_39.tag
                value_41 = value_40 == 0
                if value_41:
                    raise _Continue()
                else:
                    pass
                value_42 = local_t2p_l16_0ee134e0ea_18
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l18_8601e4b9fd_20
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_47 = value_43.cells[value_46]
                value_47 = value_47._value if not value_47._state else value_47.get()
                value_48 = value_47 != "timeZone"
                if value_48:
                    value_49 = local_t2p_l16_0ee134e0ea_18
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l18_8601e4b9fd_20
                    value_52 = value_51
                    if math.isnan(value_52):
                        value_52 = 0
                    elif math.isinf(value_52):
                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                    else:
                        value_52 = int(value_52)
                    value_53 = int(value_52) & ((1 << 64) - 1)
                    if value_53 < 0 or value_53 >= len(value_50.cells):
                        raise PortableFault(1, None)
                    value_54 = value_50.cells[value_53]
                    value_54 = value_54._value if not value_54._state else value_54.get()
                    value_55 = "t2p: Intl.DateTimeFormat option " + value_54
                    value_56 = value_55 + " is not translated yet"
                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_56, True)
                    return ""
                else:
                    pass
                value_58 = local_t2p_l19_4c1a73dcb3_37
                value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_58, True)
                local_t2p_l20_414de710bd_59 = value_59
                value_61 = local_t2p_l20_414de710bd_59
                value_62 = value_61.encode('utf-16-le')
                def value_63(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_64 = value_63(value_62)
                local_t2p_l21_5df930dc86_64 = _Cell(value_64)
                value_66 = local_t2p_l21_5df930dc86_64
                value_67 = value_66
                local_t2p_l22_ac72df1520_67 = value_67
                value_69 = local_t2p_l22_ac72df1520_67
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = len(value_70.cells)
                value_72 = int(value_71) & ((1 << 64) - 1)
                value_73 = float(value_72)
                value_74 = value_73 > 0.0
                value_75 = value_74
                if value_74:
                    value_76 = local_t2p_l22_ac72df1520_67
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = 0.0
                    if math.isnan(value_78):
                        value_78 = 0
                    elif math.isinf(value_78):
                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                    else:
                        value_78 = int(value_78)
                    value_79 = int(value_78) & ((1 << 64) - 1)
                    if value_79 < 0 or value_79 >= len(value_77.cells):
                        raise PortableFault(1, None)
                    value_80 = value_77.cells[value_79]
                    value_80 = value_80._value if not value_80._state else value_80.get()
                    value_81 = value_80 == 43.0
                    value_82 = value_81
                    if not value_81:
                        value_83 = local_t2p_l22_ac72df1520_67
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_85 = 0.0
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
                        value_88 = value_87 == 45.0
                        value_82 = value_88
                    value_75 = value_82
                if value_75:
                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.DateTimeFormat with a UTC offset is not translated yet", True)
                    return ""
                else:
                    pass
                value_90 = local_t2p_l20_414de710bd_59
                value_91 = fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e(state, value_90, True)
                local_t2p_l17_abcbcd630c_19 = value_91
                value_92 = local_t2p_l17_abcbcd630c_19
                value_93 = value_92 == ""
                if value_93:
                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                    value_95 = local_t2p_l20_414de710bd_59
                    value_96 = "Invalid time zone specified: " + value_95
                    value_97 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_94, value_96, True)
                    value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_97, True)
                    return ""
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_99 = local_t2p_l18_8601e4b9fd_20
                value_100 = value_99 + 1.0
                local_t2p_l18_8601e4b9fd_20 = value_100
            except _Continue:
                continue
            except _Break:
                break
        value_101 = local_t2p_l17_abcbcd630c_19
        value_102 = value_101 == ""
        if value_102:
            value_104 = fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17(state)
            value_103 = value_104
        else:
            value_105 = local_t2p_l17_abcbcd630c_19
            value_103 = value_105
        return value_103
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769 = False
def fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769 = True
    try:
        value_3 = local_t2p_l24_80c640f929_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l25_e68f9c066f_4 = value_4
        value_6 = local_t2p_l25_e68f9c066f_4
        value_7 = value_6.tag
        value_8 = value_7 != 0
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l25_e68f9c066f_4
            value_11 = value_10.tag
            value_12 = value_11 != 4
            value_13 = value_12
            if not value_12:
                value_14 = local_t2p_l25_e68f9c066f_4
                if value_14.tag != 4:
                    raise PortableFault(1, None)
                value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
                value_16 = value_15 != "en-US"
                value_13 = value_16
            value_9 = value_13
        if value_9:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.DateTimeFormat admits only the en-US locale", True)
            return None
        else:
            pass
        value_18 = state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = local_t2p_l23_70c7383ef8_0
        value_20 = local_t2p_l24_80c640f929_1
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75(state, value_21, True)
        if not isinstance(value_18, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_18.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
        value_18.set_entry(value_19, value_22)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c = False
def fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c = True
    try:
        value_3 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_4,))
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        local_t2p_l28_fa5f01525c_7 = value_7
        value_9 = local_t2p_l28_fa5f01525c_7
        value_10 = local_t2p_l27_bbe1d21ecf_1
        value_11 = fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769(state, value_9, value_10, True)
        value_12 = local_t2p_l28_fa5f01525c_7
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_13,))
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l30_f4b3324412_1 = local_t2p_l30_f4b3324412_1._value if not local_t2p_l30_f4b3324412_1._state else local_t2p_l30_f4b3324412_1.get()
    try:
        value_3 = local_t2p_l29_4c5d1997b2_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l29_4c5d1997b2_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = local_t2p_l30_f4b3324412_1
            value_9 = fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769(state, value_7, value_8, True)
        else:
            pass
        value_10 = local_t2p_l29_4c5d1997b2_0
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569 = False
def fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569 = True
    try:
        value_3 = local_t2p_l31_c45a39a612_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l31_c45a39a612_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_11 = not (value_10)
            value_6 = value_11
        if value_6:
            value_12 = local_t2p_l31_c45a39a612_0
            value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, value_12, True)
            value_14 = "Method UnwrapDateTimeFormat called on incompatible receiver " + value_13
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_14, True)
            return value_15
        else:
            pass
        value_16 = [_Cell(item) for item in ("locale", "calendar", "numberingSystem", "timeZone", "year", "month", "day",)]
        value_17 = _Vector(value_16, 7)
        local_t2p_l33_2273933e52_17 = _Cell(value_17)
        value_19 = local_t2p_l33_2273933e52_17
        value_20 = value_19
        local_t2p_l34_ff37ecc8ca_20 = value_20
        value_22 = _Cell("en-US")
        value_23 = _Cell("gregory")
        value_24 = _Cell("latn")
        value_25 = state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = local_t2p_l31_c45a39a612_0
        if value_26.tag != 7:
            raise PortableFault(1, None)
        value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
        if not isinstance(value_25, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
        value_28 = value_25.entries.get(id(value_27))
        if value_28 is None:
            value_29 = ""
        else:
            value_29 = value_28[1]
        value_30 = value_29
        value_31 = _Cell(value_30)
        value_32 = _Cell("numeric")
        value_33 = _Cell("numeric")
        value_34 = _Cell("numeric")
        value_35 = _Vector([value_22, value_23, value_24, value_31, value_32, value_33, value_34], 7)
        local_t2p_l35_b2aa569bbd_35 = _Cell(value_35)
        value_37 = local_t2p_l35_b2aa569bbd_35
        value_38 = value_37
        local_t2p_l36_817f2a98e4_38 = value_38
        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l37_91a9f6584d_40 = value_40
        local_t2p_l38_1ba6fabe56_41 = 0.0
        while True:
            value_43 = local_t2p_l38_1ba6fabe56_41
            value_44 = local_t2p_l34_ff37ecc8ca_20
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
                value_51 = local_t2p_l37_91a9f6584d_40
                value_52 = local_t2p_l34_ff37ecc8ca_20
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l38_1ba6fabe56_41
                value_55 = value_54
                if math.isnan(value_55):
                    value_55 = 0
                elif math.isinf(value_55):
                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                else:
                    value_55 = int(value_55)
                value_56 = int(value_55) & ((1 << 64) - 1)
                if value_56 < 0 or value_56 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_57 = value_53.cells[value_56]
                value_57 = value_57._value if not value_57._state else value_57.get()
                value_58 = local_t2p_l36_817f2a98e4_38
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = local_t2p_l38_1ba6fabe56_41
                value_61 = value_60
                if math.isnan(value_61):
                    value_61 = 0
                elif math.isinf(value_61):
                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                else:
                    value_61 = int(value_61)
                value_62 = int(value_61) & ((1 << 64) - 1)
                if value_62 < 0 or value_62 >= len(value_59.cells):
                    raise PortableFault(1, None)
                value_63 = value_59.cells[value_62]
                value_63 = value_63._value if not value_63._state else value_63.get()
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_51, value_57, value_65, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_67 = local_t2p_l38_1ba6fabe56_41
                value_68 = value_67 + 1.0
                local_t2p_l38_1ba6fabe56_41 = value_68
            except _Continue:
                continue
            except _Break:
                break
        value_69 = local_t2p_l37_91a9f6584d_40
        return value_69
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57 = False
def fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57 = True
    try:
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l42_cf6373f4d7_4 = value_4
        value_6 = local_t2p_l39_f5e4bdac94_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l40_8779ef86a9_1
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = local_t2p_l42_cf6373f4d7_4
        value_14 = local_t2p_l42_cf6373f4d7_4
        value_15 = local_t2p_l42_cf6373f4d7_4
        value_16 = local_t2p_l41_2e65edf862_2
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_12, value_13, value_14, value_15, False, False, True, True, value_16)
        local_t2p_l43_afdf41e8b9_17 = _Cell(value_17)
        value_19 = local_t2p_l43_afdf41e8b9_17
        value_20 = value_19
        value_21 = value_9.capacity
        try:
            value_9.cells.append(_Cell(value_20))
            value_22 = len(value_9.cells)
            value_9.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
            if value_9.capacity != value_21:
                value_9.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9 = False
def fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l46_1d7e83e9bb_2 = local_t2p_l46_1d7e83e9bb_2._value if not local_t2p_l46_1d7e83e9bb_2._state else local_t2p_l46_1d7e83e9bb_2.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9 = True
    try:
        value_4 = local_t2p_l44_98e87f3811_0
        value_5 = local_t2p_l46_1d7e83e9bb_2
        value_6 = local_t2p_l46_1d7e83e9bb_2
        value_7 = local_t2p_l45_43479e4ff3_1
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l46_1d7e83e9bb_2
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_6, 1.0, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_4, value_5, value_17, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c = True
    try:
        value_1 = state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        local_t2p_l47_e24738c294_4 = "Intl.DurationFormat"
        def value_6():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_6()
            return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455), (state, ))
        value_7 = value_6()
        def value_8():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_8()
            return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54), (state, ))
        value_9 = value_8()
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "DurationFormat", 0.0, value_7, value_9, True)
        local_t2p_l48_6e13c3f6c3_10 = value_10
        value_12 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_13,))
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_14, value_15, True)
        local_t2p_l49_dfa465f779_16 = value_16
        value_18 = local_t2p_l49_dfa465f779_16
        value_19 = local_t2p_l48_6e13c3f6c3_10
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, "constructor", value_19, False, True, True, True)
        value_21 = local_t2p_l49_dfa465f779_16
        value_22 = local_t2p_l47_e24738c294_4
        value_23 = value_22 + ".prototype.resolvedOptions"
        value_24 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_21, "resolvedOptions", value_23, True)
        value_25 = local_t2p_l49_dfa465f779_16
        value_26 = local_t2p_l47_e24738c294_4
        value_27 = value_26 + ".prototype"
        value_28 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_25, value_27, "format", True)
        value_29 = local_t2p_l49_dfa465f779_16
        value_30 = local_t2p_l47_e24738c294_4
        value_31 = value_30 + ".prototype"
        value_32 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_29, value_31, "formatToParts", True)
        value_33 = local_t2p_l49_dfa465f779_16
        value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_35 = local_t2p_l47_e24738c294_4
        value_36 = value_35
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_33, value_34, value_37, False, False, True, True)
        value_39 = local_t2p_l48_6e13c3f6c3_10
        value_40 = value_39.tag
        value_41 = value_40 == 7
        if value_41:
            value_42 = local_t2p_l48_6e13c3f6c3_10
            if value_42.tag != 7:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
            value_44 = local_t2p_l49_dfa465f779_16
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_45,))
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, "prototype", value_46, False, False, False, True)
            value_48 = local_t2p_l48_6e13c3f6c3_10
            if value_48.tag != 7:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            value_50 = local_t2p_l47_e24738c294_4
            value_51 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_49, value_50, "supportedLocalesOf", True)
        else:
            pass
        value_52 = local_t2p_l48_6e13c3f6c3_10
        state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.value = value_52
        value_53 = state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f
        value_53 = value_53._value if not value_53._state else value_53.get()
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57 = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57 = True
    try:
        value_1 = state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        def value_5():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f), (state, ))
        value_8 = value_7()
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "DateTimeFormat", 0.0, value_6, value_8, True)
        local_t2p_l50_a93244f920_9 = value_9
        local_t2p_l51_495981ac44_10 = "Intl.DateTimeFormat"
        value_12 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = local_t2p_l50_a93244f920_9
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_12, "constructor", value_13, False, True, True, True)
        value_15 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_15 = value_15._value if not value_15._state else value_15.get()
        def value_16():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_16()
            return _Function(fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569), (state, ))
        value_17 = value_16()
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "resolvedOptions", 0.0, value_17, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, "resolvedOptions", value_18, False, True, True, True)
        value_20 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l51_495981ac44_10
        value_22 = value_21 + ".prototype.formatToParts"
        value_23 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_20, "formatToParts", value_22, True)
        value_24 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_24 = value_24._value if not value_24._state else value_24.get()
        def value_25():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_25()
            return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1), (state, ))
        value_26 = value_25()
        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get format", 0.0, value_26, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_24, "format", value_27, value_28, False, True)
        value_30 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = local_t2p_l51_495981ac44_10
        value_32 = value_31 + ".prototype.formatRange"
        value_33 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_30, "formatRange", value_32, True)
        value_34 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = local_t2p_l51_495981ac44_10
        value_36 = value_35 + ".prototype.formatRangeToParts"
        value_37 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_34, "formatRangeToParts", value_36, True)
        value_38 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_40 = local_t2p_l51_495981ac44_10
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_38, value_39, value_42, False, False, True, True)
        value_44 = local_t2p_l50_a93244f920_9
        value_45 = value_44.tag
        value_46 = value_45 == 7
        if value_46:
            value_47 = local_t2p_l50_a93244f920_9
            if value_47.tag != 7:
                raise PortableFault(1, None)
            value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
            value_49 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead
            value_49 = value_49._value if not value_49._state else value_49.get()
            value_50 = value_49
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_50,))
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_48, "prototype", value_51, False, False, False, True)
            value_53 = local_t2p_l50_a93244f920_9
            if value_53.tag != 7:
                raise PortableFault(1, None)
            value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
            value_55 = local_t2p_l51_495981ac44_10
            value_56 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_54, value_55, "supportedLocalesOf", True)
        else:
            pass
        value_57 = local_t2p_l50_a93244f920_9
        state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.value = value_57
        value_58 = state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea
        value_58 = value_58._value if not value_58._state else value_58.get()
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40 = True
    try:
        value_5 = local_t2p_l52_4223434bf1_0
        value_6 = "t2p: " + value_5
        value_7 = value_6 + "."
        value_8 = local_t2p_l53_5fc9cb59f5_1
        value_9 = value_7 + value_8
        value_10 = value_9 + " is not translated yet"
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Constructor Intl.DurationFormat requires 'new'", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.DurationFormat is not translated yet", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.DateTimeFormat.prototype.format is not translated yet", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_date_time_format_ts_zones_12_537724d9ef(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_zones_12_537724d9ef"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413 = False
def fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413 = True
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

_linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e = False
def fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe = False
def fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value
