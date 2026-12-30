# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, local_t2p_l20_414de710bd_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
    _leaf_result = None
    value_2 = local_t2p_l20_414de710bd_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l20_414de710bd_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60 = False
def fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, local_t2p_l322_de35ee4485_0, local_t2p_l323_ed570822ba_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60"
    if not _by_value:
        local_t2p_l322_de35ee4485_0 = local_t2p_l322_de35ee4485_0._value if not local_t2p_l322_de35ee4485_0._state else local_t2p_l322_de35ee4485_0.get()
        local_t2p_l323_ed570822ba_1 = local_t2p_l323_ed570822ba_1._value if not local_t2p_l323_ed570822ba_1._state else local_t2p_l323_ed570822ba_1.get()
    global _linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60 = True
    try:
        value_3 = local_t2p_l322_de35ee4485_0
        value_4 = local_t2p_l323_ed570822ba_1
        value_5 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, value_3, value_4, False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9 = False
def fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9(state, local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9"
    if not _by_value:
        local_t2p_l346_6915abd1f2_0 = local_t2p_l346_6915abd1f2_0._value if not local_t2p_l346_6915abd1f2_0._state else local_t2p_l346_6915abd1f2_0.get()
        local_t2p_l347_8684e3be51_1 = local_t2p_l347_8684e3be51_1._value if not local_t2p_l347_8684e3be51_1._state else local_t2p_l347_8684e3be51_1.get()
        local_t2p_l348_5ae7dcd2e8_2 = local_t2p_l348_5ae7dcd2e8_2._value if not local_t2p_l348_5ae7dcd2e8_2._state else local_t2p_l348_5ae7dcd2e8_2.get()
        local_t2p_l349_5e2d6d5316_3 = local_t2p_l349_5e2d6d5316_3._value if not local_t2p_l349_5e2d6d5316_3._state else local_t2p_l349_5e2d6d5316_3.get()
        local_t2p_l350_8dda48208b_4 = local_t2p_l350_8dda48208b_4._value if not local_t2p_l350_8dda48208b_4._state else local_t2p_l350_8dda48208b_4.get()
        local_t2p_l351_b2d5fd1391_5 = local_t2p_l351_b2d5fd1391_5._value if not local_t2p_l351_b2d5fd1391_5._state else local_t2p_l351_b2d5fd1391_5.get()
        local_t2p_l352_a99d0414e6_6 = local_t2p_l352_a99d0414e6_6._value if not local_t2p_l352_a99d0414e6_6._state else local_t2p_l352_a99d0414e6_6.get()
    global _linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9, unit_851cbb19034b, unit_881de94e997a, unit_ba81cffc06f1, unit_db2dacd70e19, unit_e6652cdee45c, unit_ea7d341df42a, unit_efc399a19347, unit_f5a25cf338b8, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9 = True
    try:
        value_8 = local_t2p_l346_6915abd1f2_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        local_t2p_l353_e7ab0aad91_10 = value_10
        value_12 = local_t2p_l347_8684e3be51_1
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        local_t2p_l354_3cc7795cc5_16 = value_16
        value_18 = local_t2p_l346_6915abd1f2_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
        local_t2p_l355_f589554cb5_20 = value_20
        value_22 = local_t2p_l348_5ae7dcd2e8_2
        local_t2p_l356_bd67c8ae33_22 = value_22
        value_24 = local_t2p_l349_5e2d6d5316_3
        local_t2p_l357_942e417ea2_24 = value_24
        while True:
            value_26 = True
            if not value_26:
                break
            try:
                value_27 = local_t2p_l353_e7ab0aad91_10
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l356_bd67c8ae33_22
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                local_t2p_l358_0a0b7adb78_32 = value_32
                value_34 = local_t2p_l352_a99d0414e6_6
                value_35 = value_34 > 0.0
                if value_35:
                    value_37 = local_t2p_l357_942e417ea2_24
                    value_36 = value_37
                else:
                    value_38 = local_t2p_l347_8684e3be51_1
                    value_39 = local_t2p_l357_942e417ea2_24
                    value_40 = local_t2p_l355_f589554cb5_20
                    value_41 = unit_efc399a19347.fn_t2p_rt_regexp_ts_previousPosition_36803__c4a8cedcb5(state, value_38, value_39, value_40, True)
                    value_36 = value_41
                local_t2p_l359_4d42653e51_41 = value_36
                local_t2p_l360_0fb3d2e78f_42 = True
                value_44 = local_t2p_l358_0a0b7adb78_32
                value_45 = value_44 == 0.0
                if value_45:
                    value_46 = local_t2p_l357_942e417ea2_24
                    return value_46
                else:
                    value_47 = local_t2p_l358_0a0b7adb78_32
                    value_48 = value_47 == 1.0
                    if value_48:
                        value_49 = local_t2p_l359_4d42653e51_41
                        value_50 = value_49 >= 0.0
                        value_51 = value_50
                        if value_50:
                            value_52 = local_t2p_l359_4d42653e51_41
                            value_53 = local_t2p_l354_3cc7795cc5_16
                            value_54 = value_52 < value_53
                            value_51 = value_54
                        value_55 = value_51
                        if value_51:
                            value_56 = local_t2p_l347_8684e3be51_1
                            value_57 = local_t2p_l359_4d42653e51_41
                            value_58 = local_t2p_l355_f589554cb5_20
                            value_59 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_56, value_57, value_58, True)
                            value_60 = local_t2p_l353_e7ab0aad91_10
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60._value if not value_60._state else value_60.get()
                            value_62 = local_t2p_l356_bd67c8ae33_22
                            value_63 = value_62 + 1.0
                            value_64 = value_63
                            if math.isnan(value_64):
                                value_64 = 0
                            elif math.isinf(value_64):
                                value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                            else:
                                value_64 = int(value_64)
                            value_65 = int(value_64) & ((1 << 64) - 1)
                            if value_65 < 0 or value_65 >= len(value_61.cells):
                                raise PortableFault(1, None)
                            value_66 = value_61.cells[value_65]
                            value_66 = value_66._value if not value_66._state else value_66.get()
                            value_67 = value_59 == value_66
                            value_55 = value_67
                        if value_55:
                            value_68 = local_t2p_l352_a99d0414e6_6
                            value_69 = value_68 > 0.0
                            if value_69:
                                value_71 = local_t2p_l357_942e417ea2_24
                                value_72 = local_t2p_l347_8684e3be51_1
                                value_73 = local_t2p_l359_4d42653e51_41
                                value_74 = local_t2p_l355_f589554cb5_20
                                value_75 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_72, value_73, value_74, True)
                                value_76 = value_71 + value_75
                                value_70 = value_76
                            else:
                                value_77 = local_t2p_l359_4d42653e51_41
                                value_70 = value_77
                            local_t2p_l357_942e417ea2_24 = value_70
                            value_78 = local_t2p_l356_bd67c8ae33_22
                            value_79 = value_78 + 2.0
                            local_t2p_l356_bd67c8ae33_22 = value_79
                        else:
                            local_t2p_l360_0fb3d2e78f_42 = False
                    else:
                        value_80 = local_t2p_l358_0a0b7adb78_32
                        value_81 = value_80 == 2.0
                        if value_81:
                            value_82 = local_t2p_l359_4d42653e51_41
                            value_83 = value_82 >= 0.0
                            value_84 = value_83
                            if value_83:
                                value_85 = local_t2p_l359_4d42653e51_41
                                value_86 = local_t2p_l354_3cc7795cc5_16
                                value_87 = value_85 < value_86
                                value_84 = value_87
                            value_88 = value_84
                            if value_84:
                                value_89 = local_t2p_l353_e7ab0aad91_10
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89._value if not value_89._state else value_89.get()
                                value_91 = local_t2p_l356_bd67c8ae33_22
                                value_92 = value_91 + 1.0
                                value_93 = value_92
                                if math.isnan(value_93):
                                    value_93 = 0
                                elif math.isinf(value_93):
                                    value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                else:
                                    value_93 = int(value_93)
                                value_94 = int(value_93) & ((1 << 64) - 1)
                                if value_94 < 0 or value_94 >= len(value_90.cells):
                                    raise PortableFault(1, None)
                                value_95 = value_90.cells[value_94]
                                value_95 = value_95._value if not value_95._state else value_95.get()
                                value_96 = value_95 == 1.0
                                value_97 = value_96
                                if not value_96:
                                    value_98 = local_t2p_l347_8684e3be51_1
                                    value_99 = local_t2p_l359_4d42653e51_41
                                    value_100 = local_t2p_l355_f589554cb5_20
                                    value_101 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_98, value_99, value_100, True)
                                    value_102 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, value_101, True)
                                    value_103 = not (value_102)
                                    value_97 = value_103
                                value_88 = value_97
                            if value_88:
                                value_104 = local_t2p_l352_a99d0414e6_6
                                value_105 = value_104 > 0.0
                                if value_105:
                                    value_107 = local_t2p_l357_942e417ea2_24
                                    value_108 = local_t2p_l347_8684e3be51_1
                                    value_109 = local_t2p_l359_4d42653e51_41
                                    value_110 = local_t2p_l355_f589554cb5_20
                                    value_111 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_108, value_109, value_110, True)
                                    value_112 = value_107 + value_111
                                    value_106 = value_112
                                else:
                                    value_113 = local_t2p_l359_4d42653e51_41
                                    value_106 = value_113
                                local_t2p_l357_942e417ea2_24 = value_106
                                value_114 = local_t2p_l356_bd67c8ae33_22
                                value_115 = value_114 + 2.0
                                local_t2p_l356_bd67c8ae33_22 = value_115
                            else:
                                local_t2p_l360_0fb3d2e78f_42 = False
                        else:
                            value_116 = local_t2p_l358_0a0b7adb78_32
                            value_117 = value_116 == 3.0
                            value_118 = value_117
                            if not value_117:
                                value_119 = local_t2p_l358_0a0b7adb78_32
                                value_120 = value_119 == 17.0
                                value_118 = value_120
                            if value_118:
                                value_121 = local_t2p_l359_4d42653e51_41
                                value_122 = value_121 < 0.0
                                value_123 = value_122
                                if not value_122:
                                    value_124 = local_t2p_l359_4d42653e51_41
                                    value_125 = local_t2p_l354_3cc7795cc5_16
                                    value_126 = value_124 >= value_125
                                    value_123 = value_126
                                if value_123:
                                    def value_127():
                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                        local_t2p_l360_0fb3d2e78f_42 = False
                                    value_127()
                                else:
                                    def value_128():
                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                        value_129 = local_t2p_l347_8684e3be51_1
                                        value_130 = local_t2p_l359_4d42653e51_41
                                        value_131 = local_t2p_l355_f589554cb5_20
                                        value_132 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_129, value_130, value_131, True)
                                        local_t2p_l361_5f6d7b4964_132 = value_132
                                        value_134 = local_t2p_l353_e7ab0aad91_10
                                        value_135 = local_t2p_l356_bd67c8ae33_22
                                        value_136 = local_t2p_l353_e7ab0aad91_10
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136._value if not value_136._state else value_136.get()
                                        value_138 = local_t2p_l356_bd67c8ae33_22
                                        value_139 = value_138 + 1.0
                                        value_140 = value_139
                                        if math.isnan(value_140):
                                            value_140 = 0
                                        elif math.isinf(value_140):
                                            value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                        else:
                                            value_140 = int(value_140)
                                        value_141 = int(value_140) & ((1 << 64) - 1)
                                        if value_141 < 0 or value_141 >= len(value_137.cells):
                                            raise PortableFault(1, None)
                                        value_142 = value_137.cells[value_141]
                                        value_142 = value_142._value if not value_142._state else value_142.get()
                                        value_143 = local_t2p_l361_5f6d7b4964_132
                                        value_144 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859(state, value_134, value_135, value_142, value_143, True)
                                        local_t2p_l362_879b73cb89_144 = value_144
                                        value_146 = local_t2p_l362_879b73cb89_144
                                        value_147 = not (value_146)
                                        value_148 = value_147
                                        if value_147:
                                            value_149 = local_t2p_l358_0a0b7adb78_32
                                            value_150 = value_149 == 17.0
                                            value_148 = value_150
                                        if value_148:
                                            value_151 = local_t2p_l361_5f6d7b4964_132
                                            value_152 = local_t2p_l355_f589554cb5_20
                                            value_153 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, value_151, value_152, True, True)
                                            local_t2p_l363_609a962c3d_153 = value_153
                                            while True:
                                                value_155 = local_t2p_l363_609a962c3d_153
                                                value_156 = local_t2p_l361_5f6d7b4964_132
                                                value_157 = value_155 != value_156
                                                value_158 = value_157
                                                if not value_158:
                                                    break
                                                try:
                                                    value_159 = local_t2p_l353_e7ab0aad91_10
                                                    value_160 = local_t2p_l356_bd67c8ae33_22
                                                    value_161 = local_t2p_l353_e7ab0aad91_10
                                                    if value_161 is None:
                                                        raise PortableFault(1, None)
                                                    value_162 = value_161._value if not value_161._state else value_161.get()
                                                    value_163 = local_t2p_l356_bd67c8ae33_22
                                                    value_164 = value_163 + 1.0
                                                    value_165 = value_164
                                                    if math.isnan(value_165):
                                                        value_165 = 0
                                                    elif math.isinf(value_165):
                                                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                                    else:
                                                        value_165 = int(value_165)
                                                    value_166 = int(value_165) & ((1 << 64) - 1)
                                                    if value_166 < 0 or value_166 >= len(value_162.cells):
                                                        raise PortableFault(1, None)
                                                    value_167 = value_162.cells[value_166]
                                                    value_167 = value_167._value if not value_167._state else value_167.get()
                                                    value_168 = local_t2p_l363_609a962c3d_153
                                                    value_169 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_inRanges_37290____c7351ec859(state, value_159, value_160, value_167, value_168, True)
                                                    if value_169:
                                                        local_t2p_l362_879b73cb89_144 = True
                                                        raise _Break()
                                                    else:
                                                        pass
                                                    value_170 = local_t2p_l363_609a962c3d_153
                                                    value_171 = local_t2p_l355_f589554cb5_20
                                                    value_172 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, value_170, value_171, True, True)
                                                    local_t2p_l363_609a962c3d_153 = value_172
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
                                        value_173 = local_t2p_l362_879b73cb89_144
                                        value_174 = local_t2p_l353_e7ab0aad91_10
                                        if value_174 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_174._value if not value_174._state else value_174.get()
                                        value_176 = local_t2p_l356_bd67c8ae33_22
                                        value_177 = value_176 + 2.0
                                        value_178 = value_177
                                        if math.isnan(value_178):
                                            value_178 = 0
                                        elif math.isinf(value_178):
                                            value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                                        else:
                                            value_178 = int(value_178)
                                        value_179 = int(value_178) & ((1 << 64) - 1)
                                        if value_179 < 0 or value_179 >= len(value_175.cells):
                                            raise PortableFault(1, None)
                                        value_180 = value_175.cells[value_179]
                                        value_180 = value_180._value if not value_180._state else value_180.get()
                                        value_181 = value_180 == 1.0
                                        value_182 = value_173 != value_181
                                        if value_182:
                                            value_183 = local_t2p_l352_a99d0414e6_6
                                            value_184 = value_183 > 0.0
                                            if value_184:
                                                value_186 = local_t2p_l357_942e417ea2_24
                                                value_187 = local_t2p_l347_8684e3be51_1
                                                value_188 = local_t2p_l359_4d42653e51_41
                                                value_189 = local_t2p_l355_f589554cb5_20
                                                value_190 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_187, value_188, value_189, True)
                                                value_191 = value_186 + value_190
                                                value_185 = value_191
                                            else:
                                                value_192 = local_t2p_l359_4d42653e51_41
                                                value_185 = value_192
                                            local_t2p_l357_942e417ea2_24 = value_185
                                            value_193 = local_t2p_l356_bd67c8ae33_22
                                            value_194 = local_t2p_l353_e7ab0aad91_10
                                            if value_194 is None:
                                                raise PortableFault(1, None)
                                            value_195 = value_194._value if not value_194._state else value_194.get()
                                            value_196 = local_t2p_l356_bd67c8ae33_22
                                            value_197 = value_196 + 1.0
                                            value_198 = value_197
                                            if math.isnan(value_198):
                                                value_198 = 0
                                            elif math.isinf(value_198):
                                                value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                            else:
                                                value_198 = int(value_198)
                                            value_199 = int(value_198) & ((1 << 64) - 1)
                                            if value_199 < 0 or value_199 >= len(value_195.cells):
                                                raise PortableFault(1, None)
                                            value_200 = value_195.cells[value_199]
                                            value_200 = value_200._value if not value_200._state else value_200.get()
                                            value_201 = 2.0 * value_200
                                            value_202 = 3.0 + value_201
                                            value_203 = value_193 + value_202
                                            local_t2p_l356_bd67c8ae33_22 = value_203
                                        else:
                                            local_t2p_l360_0fb3d2e78f_42 = False
                                    value_128()
                            else:
                                value_204 = local_t2p_l358_0a0b7adb78_32
                                value_205 = value_204 == 4.0
                                if value_205:
                                    def value_206():
                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                        value_207 = local_t2p_l350_8dda48208b_4
                                        if value_207 is None:
                                            raise PortableFault(1, None)
                                        value_208 = value_207._value if not value_207._state else value_207.get()
                                        value_209 = (value_208._fields[2].get() if value_208._addressed & (1 << 2) else value_208._fields[2])
                                        if value_209 is None:
                                            raise PortableFault(1, None)
                                        value_210 = value_209._value if not value_209._state else value_209.get()
                                        value_211 = local_t2p_l356_bd67c8ae33_22
                                        value_212 = local_t2p_l353_e7ab0aad91_10
                                        if value_212 is None:
                                            raise PortableFault(1, None)
                                        value_213 = value_212._value if not value_212._state else value_212.get()
                                        value_214 = local_t2p_l356_bd67c8ae33_22
                                        value_215 = value_214 + 2.0
                                        value_216 = value_215
                                        if math.isnan(value_216):
                                            value_216 = 0
                                        elif math.isinf(value_216):
                                            value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                                        else:
                                            value_216 = int(value_216)
                                        value_217 = int(value_216) & ((1 << 64) - 1)
                                        if value_217 < 0 or value_217 >= len(value_213.cells):
                                            raise PortableFault(1, None)
                                        value_218 = value_213.cells[value_217]
                                        value_218 = value_218._value if not value_218._state else value_218.get()
                                        value_219 = value_211 + value_218
                                        value_220 = value_210.capacity
                                        try:
                                            value_210.cells.append(_Cell(value_219))
                                            value_221 = len(value_210.cells)
                                            value_210.capacity = value_220 if value_221 <= value_220 else max(value_221, max(1, value_220 * 2))
                                            if value_210.capacity != value_220:
                                                value_210.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                        value_222 = local_t2p_l350_8dda48208b_4
                                        if value_222 is None:
                                            raise PortableFault(1, None)
                                        value_223 = value_222._value if not value_222._state else value_222.get()
                                        value_224 = (value_223._fields[2].get() if value_223._addressed & (1 << 2) else value_223._fields[2])
                                        if value_224 is None:
                                            raise PortableFault(1, None)
                                        value_225 = value_224._value if not value_224._state else value_224.get()
                                        value_226 = local_t2p_l357_942e417ea2_24
                                        value_227 = value_225.capacity
                                        try:
                                            value_225.cells.append(_Cell(value_226))
                                            value_228 = len(value_225.cells)
                                            value_225.capacity = value_227 if value_228 <= value_227 else max(value_228, max(1, value_227 * 2))
                                            if value_225.capacity != value_227:
                                                value_225.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                        value_229 = local_t2p_l350_8dda48208b_4
                                        if value_229 is None:
                                            raise PortableFault(1, None)
                                        value_230 = value_229._value if not value_229._state else value_229.get()
                                        value_231 = (value_230._fields[2].get() if value_230._addressed & (1 << 2) else value_230._fields[2])
                                        if value_231 is None:
                                            raise PortableFault(1, None)
                                        value_232 = value_231._value if not value_231._state else value_231.get()
                                        value_233 = local_t2p_l350_8dda48208b_4
                                        if value_233 is None:
                                            raise PortableFault(1, None)
                                        value_234 = value_233._value if not value_233._state else value_233.get()
                                        value_235 = (value_234._fields[3].get() if value_234._addressed & (1 << 3) else value_234._fields[3])
                                        if value_235 is None:
                                            raise PortableFault(1, None)
                                        value_236 = value_235._value if not value_235._state else value_235.get()
                                        value_237 = len(value_236.cells)
                                        value_238 = int(value_237) & ((1 << 64) - 1)
                                        value_239 = float(value_238)
                                        value_240 = value_232.capacity
                                        try:
                                            value_232.cells.append(_Cell(value_239))
                                            value_241 = len(value_232.cells)
                                            value_232.capacity = value_240 if value_241 <= value_240 else max(value_241, max(1, value_240 * 2))
                                            if value_232.capacity != value_240:
                                                value_232.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                        value_242 = local_t2p_l356_bd67c8ae33_22
                                        value_243 = local_t2p_l353_e7ab0aad91_10
                                        if value_243 is None:
                                            raise PortableFault(1, None)
                                        value_244 = value_243._value if not value_243._state else value_243.get()
                                        value_245 = local_t2p_l356_bd67c8ae33_22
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
                                        value_250 = value_242 + value_249
                                        local_t2p_l356_bd67c8ae33_22 = value_250
                                    value_206()
                                else:
                                    def value_251():
                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                        value_252 = local_t2p_l358_0a0b7adb78_32
                                        value_253 = value_252 == 5.0
                                        if value_253:
                                            value_254 = local_t2p_l356_bd67c8ae33_22
                                            value_255 = local_t2p_l353_e7ab0aad91_10
                                            if value_255 is None:
                                                raise PortableFault(1, None)
                                            value_256 = value_255._value if not value_255._state else value_255.get()
                                            value_257 = local_t2p_l356_bd67c8ae33_22
                                            value_258 = value_257 + 1.0
                                            value_259 = value_258
                                            if math.isnan(value_259):
                                                value_259 = 0
                                            elif math.isinf(value_259):
                                                value_259 = ((1 << 64) - 1) if value_259 > 0 else 0
                                            else:
                                                value_259 = int(value_259)
                                            value_260 = int(value_259) & ((1 << 64) - 1)
                                            if value_260 < 0 or value_260 >= len(value_256.cells):
                                                raise PortableFault(1, None)
                                            value_261 = value_256.cells[value_260]
                                            value_261 = value_261._value if not value_261._state else value_261.get()
                                            value_262 = value_254 + value_261
                                            local_t2p_l356_bd67c8ae33_22 = value_262
                                        else:
                                            value_263 = local_t2p_l358_0a0b7adb78_32
                                            value_264 = value_263 == 6.0
                                            if value_264:
                                                value_265 = local_t2p_l350_8dda48208b_4
                                                value_266 = local_t2p_l353_e7ab0aad91_10
                                                if value_266 is None:
                                                    raise PortableFault(1, None)
                                                value_267 = value_266._value if not value_266._state else value_266.get()
                                                value_268 = local_t2p_l356_bd67c8ae33_22
                                                value_269 = value_268 + 1.0
                                                value_270 = value_269
                                                if math.isnan(value_270):
                                                    value_270 = 0
                                                elif math.isinf(value_270):
                                                    value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                                                else:
                                                    value_270 = int(value_270)
                                                value_271 = int(value_270) & ((1 << 64) - 1)
                                                if value_271 < 0 or value_271 >= len(value_267.cells):
                                                    raise PortableFault(1, None)
                                                value_272 = value_267.cells[value_271]
                                                value_272 = value_272._value if not value_272._state else value_272.get()
                                                value_273 = local_t2p_l357_942e417ea2_24
                                                value_274 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_265, value_272, value_273, True)
                                                value_275 = local_t2p_l356_bd67c8ae33_22
                                                value_276 = value_275 + 2.0
                                                local_t2p_l356_bd67c8ae33_22 = value_276
                                            else:
                                                value_277 = local_t2p_l358_0a0b7adb78_32
                                                value_278 = value_277 == 7.0
                                                if value_278:
                                                    value_279 = local_t2p_l357_942e417ea2_24
                                                    value_280 = value_279 == 0.0
                                                    value_281 = value_280
                                                    if not value_280:
                                                        value_282 = local_t2p_l353_e7ab0aad91_10
                                                        if value_282 is None:
                                                            raise PortableFault(1, None)
                                                        value_283 = value_282._value if not value_282._state else value_282.get()
                                                        value_284 = local_t2p_l356_bd67c8ae33_22
                                                        value_285 = value_284 + 1.0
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
                                                        value_289 = value_288 == 1.0
                                                        value_290 = value_289
                                                        if value_289:
                                                            value_291 = local_t2p_l347_8684e3be51_1
                                                            if value_291 is None:
                                                                raise PortableFault(1, None)
                                                            value_292 = value_291._value if not value_291._state else value_291.get()
                                                            value_293 = local_t2p_l357_942e417ea2_24
                                                            value_294 = value_293 - 1.0
                                                            value_295 = value_294
                                                            if math.isnan(value_295):
                                                                value_295 = 0
                                                            elif math.isinf(value_295):
                                                                value_295 = ((1 << 64) - 1) if value_295 > 0 else 0
                                                            else:
                                                                value_295 = int(value_295)
                                                            value_296 = int(value_295) & ((1 << 64) - 1)
                                                            if value_296 < 0 or value_296 >= len(value_292.cells):
                                                                raise PortableFault(1, None)
                                                            value_297 = value_292.cells[value_296]
                                                            value_297 = value_297._value if not value_297._state else value_297.get()
                                                            value_298 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, value_297, True)
                                                            value_290 = value_298
                                                        value_281 = value_290
                                                    if value_281:
                                                        value_299 = local_t2p_l356_bd67c8ae33_22
                                                        value_300 = value_299 + 2.0
                                                        local_t2p_l356_bd67c8ae33_22 = value_300
                                                    else:
                                                        local_t2p_l360_0fb3d2e78f_42 = False
                                                else:
                                                    value_301 = local_t2p_l358_0a0b7adb78_32
                                                    value_302 = value_301 == 8.0
                                                    if value_302:
                                                        value_303 = local_t2p_l357_942e417ea2_24
                                                        value_304 = local_t2p_l354_3cc7795cc5_16
                                                        value_305 = value_303 >= value_304
                                                        value_306 = value_305
                                                        if not value_305:
                                                            value_307 = local_t2p_l353_e7ab0aad91_10
                                                            if value_307 is None:
                                                                raise PortableFault(1, None)
                                                            value_308 = value_307._value if not value_307._state else value_307.get()
                                                            value_309 = local_t2p_l356_bd67c8ae33_22
                                                            value_310 = value_309 + 1.0
                                                            value_311 = value_310
                                                            if math.isnan(value_311):
                                                                value_311 = 0
                                                            elif math.isinf(value_311):
                                                                value_311 = ((1 << 64) - 1) if value_311 > 0 else 0
                                                            else:
                                                                value_311 = int(value_311)
                                                            value_312 = int(value_311) & ((1 << 64) - 1)
                                                            if value_312 < 0 or value_312 >= len(value_308.cells):
                                                                raise PortableFault(1, None)
                                                            value_313 = value_308.cells[value_312]
                                                            value_313 = value_313._value if not value_313._state else value_313.get()
                                                            value_314 = value_313 == 1.0
                                                            value_315 = value_314
                                                            if value_314:
                                                                value_316 = local_t2p_l347_8684e3be51_1
                                                                if value_316 is None:
                                                                    raise PortableFault(1, None)
                                                                value_317 = value_316._value if not value_316._state else value_316.get()
                                                                value_318 = local_t2p_l357_942e417ea2_24
                                                                value_319 = value_318
                                                                if math.isnan(value_319):
                                                                    value_319 = 0
                                                                elif math.isinf(value_319):
                                                                    value_319 = ((1 << 64) - 1) if value_319 > 0 else 0
                                                                else:
                                                                    value_319 = int(value_319)
                                                                value_320 = int(value_319) & ((1 << 64) - 1)
                                                                if value_320 < 0 or value_320 >= len(value_317.cells):
                                                                    raise PortableFault(1, None)
                                                                value_321 = value_317.cells[value_320]
                                                                value_321 = value_321._value if not value_321._state else value_321.get()
                                                                value_322 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, value_321, True)
                                                                value_315 = value_322
                                                            value_306 = value_315
                                                        if value_306:
                                                            value_323 = local_t2p_l356_bd67c8ae33_22
                                                            value_324 = value_323 + 2.0
                                                            local_t2p_l356_bd67c8ae33_22 = value_324
                                                        else:
                                                            local_t2p_l360_0fb3d2e78f_42 = False
                                                    else:
                                                        value_325 = local_t2p_l358_0a0b7adb78_32
                                                        value_326 = value_325 == 9.0
                                                        if value_326:
                                                            value_327 = local_t2p_l357_942e417ea2_24
                                                            value_328 = value_327 > 0.0
                                                            value_329 = value_328
                                                            if value_328:
                                                                value_330 = local_t2p_l353_e7ab0aad91_10
                                                                if value_330 is None:
                                                                    raise PortableFault(1, None)
                                                                value_331 = value_330._value if not value_330._state else value_330.get()
                                                                value_332 = local_t2p_l356_bd67c8ae33_22
                                                                value_333 = value_332 + 2.0
                                                                value_334 = value_333
                                                                if math.isnan(value_334):
                                                                    value_334 = 0
                                                                elif math.isinf(value_334):
                                                                    value_334 = ((1 << 64) - 1) if value_334 > 0 else 0
                                                                else:
                                                                    value_334 = int(value_334)
                                                                value_335 = int(value_334) & ((1 << 64) - 1)
                                                                if value_335 < 0 or value_335 >= len(value_331.cells):
                                                                    raise PortableFault(1, None)
                                                                value_336 = value_331.cells[value_335]
                                                                value_336 = value_336._value if not value_336._state else value_336.get()
                                                                value_337 = value_336 == 1.0
                                                                if value_337:
                                                                    value_339 = local_t2p_l347_8684e3be51_1
                                                                    if value_339 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_340 = value_339._value if not value_339._state else value_339.get()
                                                                    value_341 = local_t2p_l357_942e417ea2_24
                                                                    value_342 = value_341 - 1.0
                                                                    value_343 = value_342
                                                                    if math.isnan(value_343):
                                                                        value_343 = 0
                                                                    elif math.isinf(value_343):
                                                                        value_343 = ((1 << 64) - 1) if value_343 > 0 else 0
                                                                    else:
                                                                        value_343 = int(value_343)
                                                                    value_344 = int(value_343) & ((1 << 64) - 1)
                                                                    if value_344 < 0 or value_344 >= len(value_340.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_345 = value_340.cells[value_344]
                                                                    value_345 = value_345._value if not value_345._state else value_345.get()
                                                                    value_346 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_345, True, True)
                                                                    value_338 = value_346
                                                                else:
                                                                    value_347 = local_t2p_l347_8684e3be51_1
                                                                    if value_347 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_348 = value_347._value if not value_347._state else value_347.get()
                                                                    value_349 = local_t2p_l357_942e417ea2_24
                                                                    value_350 = value_349 - 1.0
                                                                    value_351 = value_350
                                                                    if math.isnan(value_351):
                                                                        value_351 = 0
                                                                    elif math.isinf(value_351):
                                                                        value_351 = ((1 << 64) - 1) if value_351 > 0 else 0
                                                                    else:
                                                                        value_351 = int(value_351)
                                                                    value_352 = int(value_351) & ((1 << 64) - 1)
                                                                    if value_352 < 0 or value_352 >= len(value_348.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_353 = value_348.cells[value_352]
                                                                    value_353 = value_353._value if not value_353._state else value_353.get()
                                                                    value_338 = value_353
                                                                value_354 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410(state, value_338, True)
                                                                value_329 = value_354
                                                            local_t2p_l364_986e6144f4_354 = value_329
                                                            value_356 = local_t2p_l357_942e417ea2_24
                                                            value_357 = local_t2p_l354_3cc7795cc5_16
                                                            value_358 = value_356 < value_357
                                                            value_359 = value_358
                                                            if value_358:
                                                                value_360 = local_t2p_l353_e7ab0aad91_10
                                                                if value_360 is None:
                                                                    raise PortableFault(1, None)
                                                                value_361 = value_360._value if not value_360._state else value_360.get()
                                                                value_362 = local_t2p_l356_bd67c8ae33_22
                                                                value_363 = value_362 + 2.0
                                                                value_364 = value_363
                                                                if math.isnan(value_364):
                                                                    value_364 = 0
                                                                elif math.isinf(value_364):
                                                                    value_364 = ((1 << 64) - 1) if value_364 > 0 else 0
                                                                else:
                                                                    value_364 = int(value_364)
                                                                value_365 = int(value_364) & ((1 << 64) - 1)
                                                                if value_365 < 0 or value_365 >= len(value_361.cells):
                                                                    raise PortableFault(1, None)
                                                                value_366 = value_361.cells[value_365]
                                                                value_366 = value_366._value if not value_366._state else value_366.get()
                                                                value_367 = value_366 == 1.0
                                                                if value_367:
                                                                    value_369 = local_t2p_l347_8684e3be51_1
                                                                    if value_369 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_370 = value_369._value if not value_369._state else value_369.get()
                                                                    value_371 = local_t2p_l357_942e417ea2_24
                                                                    value_372 = value_371
                                                                    if math.isnan(value_372):
                                                                        value_372 = 0
                                                                    elif math.isinf(value_372):
                                                                        value_372 = ((1 << 64) - 1) if value_372 > 0 else 0
                                                                    else:
                                                                        value_372 = int(value_372)
                                                                    value_373 = int(value_372) & ((1 << 64) - 1)
                                                                    if value_373 < 0 or value_373 >= len(value_370.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_374 = value_370.cells[value_373]
                                                                    value_374 = value_374._value if not value_374._state else value_374.get()
                                                                    value_375 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_374, True, True)
                                                                    value_368 = value_375
                                                                else:
                                                                    value_376 = local_t2p_l347_8684e3be51_1
                                                                    if value_376 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_377 = value_376._value if not value_376._state else value_376.get()
                                                                    value_378 = local_t2p_l357_942e417ea2_24
                                                                    value_379 = value_378
                                                                    if math.isnan(value_379):
                                                                        value_379 = 0
                                                                    elif math.isinf(value_379):
                                                                        value_379 = ((1 << 64) - 1) if value_379 > 0 else 0
                                                                    else:
                                                                        value_379 = int(value_379)
                                                                    value_380 = int(value_379) & ((1 << 64) - 1)
                                                                    if value_380 < 0 or value_380 >= len(value_377.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_381 = value_377.cells[value_380]
                                                                    value_381 = value_381._value if not value_381._state else value_381.get()
                                                                    value_368 = value_381
                                                                value_382 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410(state, value_368, True)
                                                                value_359 = value_382
                                                            local_t2p_l365_dc11485d25_382 = value_359
                                                            value_384 = local_t2p_l364_986e6144f4_354
                                                            value_385 = local_t2p_l365_dc11485d25_382
                                                            value_386 = value_384 != value_385
                                                            value_387 = local_t2p_l353_e7ab0aad91_10
                                                            if value_387 is None:
                                                                raise PortableFault(1, None)
                                                            value_388 = value_387._value if not value_387._state else value_387.get()
                                                            value_389 = local_t2p_l356_bd67c8ae33_22
                                                            value_390 = value_389 + 1.0
                                                            value_391 = value_390
                                                            if math.isnan(value_391):
                                                                value_391 = 0
                                                            elif math.isinf(value_391):
                                                                value_391 = ((1 << 64) - 1) if value_391 > 0 else 0
                                                            else:
                                                                value_391 = int(value_391)
                                                            value_392 = int(value_391) & ((1 << 64) - 1)
                                                            if value_392 < 0 or value_392 >= len(value_388.cells):
                                                                raise PortableFault(1, None)
                                                            value_393 = value_388.cells[value_392]
                                                            value_393 = value_393._value if not value_393._state else value_393.get()
                                                            value_394 = value_393 == 1.0
                                                            value_395 = value_386 != value_394
                                                            if value_395:
                                                                value_396 = local_t2p_l356_bd67c8ae33_22
                                                                value_397 = value_396 + 3.0
                                                                local_t2p_l356_bd67c8ae33_22 = value_397
                                                            else:
                                                                local_t2p_l360_0fb3d2e78f_42 = False
                                                        else:
                                                            value_398 = local_t2p_l358_0a0b7adb78_32
                                                            value_399 = value_398 == 10.0
                                                            value_400 = value_399
                                                            if not value_399:
                                                                value_401 = local_t2p_l358_0a0b7adb78_32
                                                                value_402 = value_401 == 18.0
                                                                value_400 = value_402
                                                            if value_400:
                                                                value_403 = local_t2p_l350_8dda48208b_4
                                                                if value_403 is None:
                                                                    raise PortableFault(1, None)
                                                                value_404 = value_403._value if not value_403._state else value_403.get()
                                                                value_405 = (value_404._fields[0].get() if value_404._addressed & (1 << 0) else value_404._fields[0])
                                                                if value_405 is None:
                                                                    raise PortableFault(1, None)
                                                                value_406 = value_405._value if not value_405._state else value_405.get()
                                                                value_407 = local_t2p_l353_e7ab0aad91_10
                                                                if value_407 is None:
                                                                    raise PortableFault(1, None)
                                                                value_408 = value_407._value if not value_407._state else value_407.get()
                                                                value_409 = local_t2p_l356_bd67c8ae33_22
                                                                value_410 = value_409 + 1.0
                                                                value_411 = value_410
                                                                if math.isnan(value_411):
                                                                    value_411 = 0
                                                                elif math.isinf(value_411):
                                                                    value_411 = ((1 << 64) - 1) if value_411 > 0 else 0
                                                                else:
                                                                    value_411 = int(value_411)
                                                                value_412 = int(value_411) & ((1 << 64) - 1)
                                                                if value_412 < 0 or value_412 >= len(value_408.cells):
                                                                    raise PortableFault(1, None)
                                                                value_413 = value_408.cells[value_412]
                                                                value_413 = value_413._value if not value_413._state else value_413.get()
                                                                value_414 = value_413 * 2.0
                                                                value_415 = value_414
                                                                if math.isnan(value_415):
                                                                    value_415 = 0
                                                                elif math.isinf(value_415):
                                                                    value_415 = ((1 << 64) - 1) if value_415 > 0 else 0
                                                                else:
                                                                    value_415 = int(value_415)
                                                                value_416 = int(value_415) & ((1 << 64) - 1)
                                                                if value_416 < 0 or value_416 >= len(value_406.cells):
                                                                    raise PortableFault(1, None)
                                                                value_417 = value_406.cells[value_416]
                                                                value_417 = value_417._value if not value_417._state else value_417.get()
                                                                local_t2p_l366_a68c10f84e_417 = value_417
                                                                value_419 = local_t2p_l350_8dda48208b_4
                                                                if value_419 is None:
                                                                    raise PortableFault(1, None)
                                                                value_420 = value_419._value if not value_419._state else value_419.get()
                                                                value_421 = (value_420._fields[0].get() if value_420._addressed & (1 << 0) else value_420._fields[0])
                                                                if value_421 is None:
                                                                    raise PortableFault(1, None)
                                                                value_422 = value_421._value if not value_421._state else value_421.get()
                                                                value_423 = local_t2p_l353_e7ab0aad91_10
                                                                if value_423 is None:
                                                                    raise PortableFault(1, None)
                                                                value_424 = value_423._value if not value_423._state else value_423.get()
                                                                value_425 = local_t2p_l356_bd67c8ae33_22
                                                                value_426 = value_425 + 1.0
                                                                value_427 = value_426
                                                                if math.isnan(value_427):
                                                                    value_427 = 0
                                                                elif math.isinf(value_427):
                                                                    value_427 = ((1 << 64) - 1) if value_427 > 0 else 0
                                                                else:
                                                                    value_427 = int(value_427)
                                                                value_428 = int(value_427) & ((1 << 64) - 1)
                                                                if value_428 < 0 or value_428 >= len(value_424.cells):
                                                                    raise PortableFault(1, None)
                                                                value_429 = value_424.cells[value_428]
                                                                value_429 = value_429._value if not value_429._state else value_429.get()
                                                                value_430 = value_429 * 2.0
                                                                value_431 = value_430 + 1.0
                                                                value_432 = value_431
                                                                if math.isnan(value_432):
                                                                    value_432 = 0
                                                                elif math.isinf(value_432):
                                                                    value_432 = ((1 << 64) - 1) if value_432 > 0 else 0
                                                                else:
                                                                    value_432 = int(value_432)
                                                                value_433 = int(value_432) & ((1 << 64) - 1)
                                                                if value_433 < 0 or value_433 >= len(value_422.cells):
                                                                    raise PortableFault(1, None)
                                                                value_434 = value_422.cells[value_433]
                                                                value_434 = value_434._value if not value_434._state else value_434.get()
                                                                local_t2p_l367_14d9630820_434 = value_434
                                                                value_436 = local_t2p_l366_a68c10f84e_417
                                                                value_437 = value_436 < 0.0
                                                                value_438 = value_437
                                                                if not value_437:
                                                                    value_439 = local_t2p_l367_14d9630820_434
                                                                    value_440 = value_439 < 0.0
                                                                    value_438 = value_440
                                                                if value_438:
                                                                    value_441 = local_t2p_l356_bd67c8ae33_22
                                                                    value_442 = value_441 + 2.0
                                                                    local_t2p_l356_bd67c8ae33_22 = value_442
                                                                else:
                                                                    value_443 = local_t2p_l352_a99d0414e6_6
                                                                    value_444 = value_443 > 0.0
                                                                    if value_444:
                                                                        value_446 = local_t2p_l357_942e417ea2_24
                                                                        value_447 = local_t2p_l367_14d9630820_434
                                                                        value_448 = local_t2p_l366_a68c10f84e_417
                                                                        value_449 = value_447 - value_448
                                                                        value_450 = value_446 + value_449
                                                                        value_445 = value_450
                                                                    else:
                                                                        value_451 = local_t2p_l357_942e417ea2_24
                                                                        value_445 = value_451
                                                                    value_452 = local_t2p_l354_3cc7795cc5_16
                                                                    value_453 = value_445 > value_452
                                                                    value_454 = value_453
                                                                    if not value_453:
                                                                        value_455 = local_t2p_l352_a99d0414e6_6
                                                                        value_456 = value_455 < 0.0
                                                                        value_457 = value_456
                                                                        if value_456:
                                                                            value_458 = local_t2p_l357_942e417ea2_24
                                                                            value_459 = local_t2p_l367_14d9630820_434
                                                                            value_460 = local_t2p_l366_a68c10f84e_417
                                                                            value_461 = value_459 - value_460
                                                                            value_462 = value_458 - value_461
                                                                            value_463 = value_462 < 0.0
                                                                            value_457 = value_463
                                                                        value_454 = value_457
                                                                    if value_454:
                                                                        def value_464():
                                                                            nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42, local_t2p_l366_a68c10f84e_417, local_t2p_l367_14d9630820_434
                                                                            local_t2p_l360_0fb3d2e78f_42 = False
                                                                        value_464()
                                                                    else:
                                                                        def value_465():
                                                                            nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42, local_t2p_l366_a68c10f84e_417, local_t2p_l367_14d9630820_434
                                                                            local_t2p_l368_362cc58a57_465 = True
                                                                            value_467 = local_t2p_l352_a99d0414e6_6
                                                                            value_468 = value_467 > 0.0
                                                                            if value_468:
                                                                                value_470 = local_t2p_l357_942e417ea2_24
                                                                                value_469 = value_470
                                                                            else:
                                                                                value_471 = local_t2p_l357_942e417ea2_24
                                                                                value_472 = local_t2p_l367_14d9630820_434
                                                                                value_473 = local_t2p_l366_a68c10f84e_417
                                                                                value_474 = value_472 - value_473
                                                                                value_475 = value_471 - value_474
                                                                                value_469 = value_475
                                                                            local_t2p_l369_94f30f14f9_475 = value_469
                                                                            local_t2p_l370_2b87c65c33_476 = 0.0
                                                                            while True:
                                                                                value_478 = local_t2p_l370_2b87c65c33_476
                                                                                value_479 = local_t2p_l367_14d9630820_434
                                                                                value_480 = local_t2p_l366_a68c10f84e_417
                                                                                value_481 = value_479 - value_480
                                                                                value_482 = value_478 < value_481
                                                                                value_483 = value_482
                                                                                if value_482:
                                                                                    value_484 = local_t2p_l368_362cc58a57_465
                                                                                    value_483 = value_484
                                                                                value_485 = value_483
                                                                                if not value_485:
                                                                                    break
                                                                                try:
                                                                                    value_486 = local_t2p_l358_0a0b7adb78_32
                                                                                    value_487 = value_486 == 18.0
                                                                                    value_488 = value_487
                                                                                    if value_487:
                                                                                        value_489 = local_t2p_l355_f589554cb5_20
                                                                                        value_488 = value_489
                                                                                    if value_488:
                                                                                        value_491 = local_t2p_l347_8684e3be51_1
                                                                                        value_492 = local_t2p_l366_a68c10f84e_417
                                                                                        value_493 = local_t2p_l370_2b87c65c33_476
                                                                                        value_494 = value_492 + value_493
                                                                                        value_495 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_491, value_494, True, True)
                                                                                        value_490 = value_495
                                                                                    else:
                                                                                        value_496 = local_t2p_l347_8684e3be51_1
                                                                                        if value_496 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_497 = value_496._value if not value_496._state else value_496.get()
                                                                                        value_498 = local_t2p_l366_a68c10f84e_417
                                                                                        value_499 = local_t2p_l370_2b87c65c33_476
                                                                                        value_500 = value_498 + value_499
                                                                                        value_501 = value_500
                                                                                        if math.isnan(value_501):
                                                                                            value_501 = 0
                                                                                        elif math.isinf(value_501):
                                                                                            value_501 = ((1 << 64) - 1) if value_501 > 0 else 0
                                                                                        else:
                                                                                            value_501 = int(value_501)
                                                                                        value_502 = int(value_501) & ((1 << 64) - 1)
                                                                                        if value_502 < 0 or value_502 >= len(value_497.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_503 = value_497.cells[value_502]
                                                                                        value_503 = value_503._value if not value_503._state else value_503.get()
                                                                                        value_490 = value_503
                                                                                    local_t2p_l371_6ecd3c440e_503 = value_490
                                                                                    value_505 = local_t2p_l358_0a0b7adb78_32
                                                                                    value_506 = value_505 == 18.0
                                                                                    value_507 = value_506
                                                                                    if value_506:
                                                                                        value_508 = local_t2p_l355_f589554cb5_20
                                                                                        value_507 = value_508
                                                                                    if value_507:
                                                                                        value_510 = local_t2p_l347_8684e3be51_1
                                                                                        value_511 = local_t2p_l369_94f30f14f9_475
                                                                                        value_512 = local_t2p_l370_2b87c65c33_476
                                                                                        value_513 = value_511 + value_512
                                                                                        value_514 = unit_881de94e997a.fn_t2p_rt_regexp_ts_charAt_36497____6fb9f9aa6a(state, value_510, value_513, True, True)
                                                                                        value_509 = value_514
                                                                                    else:
                                                                                        value_515 = local_t2p_l347_8684e3be51_1
                                                                                        if value_515 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_516 = value_515._value if not value_515._state else value_515.get()
                                                                                        value_517 = local_t2p_l369_94f30f14f9_475
                                                                                        value_518 = local_t2p_l370_2b87c65c33_476
                                                                                        value_519 = value_517 + value_518
                                                                                        value_520 = value_519
                                                                                        if math.isnan(value_520):
                                                                                            value_520 = 0
                                                                                        elif math.isinf(value_520):
                                                                                            value_520 = ((1 << 64) - 1) if value_520 > 0 else 0
                                                                                        else:
                                                                                            value_520 = int(value_520)
                                                                                        value_521 = int(value_520) & ((1 << 64) - 1)
                                                                                        if value_521 < 0 or value_521 >= len(value_516.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_522 = value_516.cells[value_521]
                                                                                        value_522 = value_522._value if not value_522._state else value_522.get()
                                                                                        value_509 = value_522
                                                                                    local_t2p_l372_e9c71ca793_522 = value_509
                                                                                    value_524 = local_t2p_l371_6ecd3c440e_503
                                                                                    value_525 = local_t2p_l372_e9c71ca793_522
                                                                                    value_526 = value_524 != value_525
                                                                                    value_527 = value_526
                                                                                    if value_526:
                                                                                        value_528 = local_t2p_l358_0a0b7adb78_32
                                                                                        value_529 = value_528 == 10.0
                                                                                        value_530 = value_529
                                                                                        if not value_529:
                                                                                            value_531 = local_t2p_l371_6ecd3c440e_503
                                                                                            value_532 = local_t2p_l355_f589554cb5_20
                                                                                            value_533 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_531, value_532, True)
                                                                                            value_534 = local_t2p_l372_e9c71ca793_522
                                                                                            value_535 = local_t2p_l355_f589554cb5_20
                                                                                            value_536 = fn_t2p_rt_regexp_ts_canonical_36397____e5ab728d60(state, value_534, value_535, True)
                                                                                            value_537 = value_533 != value_536
                                                                                            value_530 = value_537
                                                                                        value_527 = value_530
                                                                                    if value_527:
                                                                                        local_t2p_l368_362cc58a57_465 = False
                                                                                    else:
                                                                                        pass
                                                                                    value_538 = local_t2p_l370_2b87c65c33_476
                                                                                    value_539 = local_t2p_l358_0a0b7adb78_32
                                                                                    value_540 = value_539 == 18.0
                                                                                    value_541 = value_540
                                                                                    if value_540:
                                                                                        value_542 = local_t2p_l355_f589554cb5_20
                                                                                        value_541 = value_542
                                                                                    if value_541:
                                                                                        value_544 = local_t2p_l347_8684e3be51_1
                                                                                        value_545 = local_t2p_l366_a68c10f84e_417
                                                                                        value_546 = local_t2p_l370_2b87c65c33_476
                                                                                        value_547 = value_545 + value_546
                                                                                        value_548 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_37077____78301cbda6(state, value_544, value_547, True, True)
                                                                                        value_543 = value_548
                                                                                    else:
                                                                                        value_543 = 1.0
                                                                                    value_549 = value_538 + value_543
                                                                                    local_t2p_l370_2b87c65c33_476 = value_549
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
                                                                            value_550 = local_t2p_l368_362cc58a57_465
                                                                            if value_550:
                                                                                value_551 = local_t2p_l357_942e417ea2_24
                                                                                value_552 = local_t2p_l352_a99d0414e6_6
                                                                                value_553 = local_t2p_l367_14d9630820_434
                                                                                value_554 = local_t2p_l366_a68c10f84e_417
                                                                                value_555 = value_553 - value_554
                                                                                value_556 = value_552 * value_555
                                                                                value_557 = value_551 + value_556
                                                                                local_t2p_l357_942e417ea2_24 = value_557
                                                                                value_558 = local_t2p_l356_bd67c8ae33_22
                                                                                value_559 = value_558 + 2.0
                                                                                local_t2p_l356_bd67c8ae33_22 = value_559
                                                                            else:
                                                                                local_t2p_l360_0fb3d2e78f_42 = False
                                                                        value_465()
                                                            else:
                                                                value_560 = local_t2p_l358_0a0b7adb78_32
                                                                value_561 = value_560 == 11.0
                                                                value_562 = value_561
                                                                if not value_561:
                                                                    value_563 = local_t2p_l358_0a0b7adb78_32
                                                                    value_564 = value_563 == 15.0
                                                                    value_562 = value_564
                                                                if value_562:
                                                                    def value_565():
                                                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                                                        value_566 = _Vector([], 0)
                                                                        local_t2p_l373_fd1ef3ff75_566 = _Cell(value_566)
                                                                        value_568 = local_t2p_l373_fd1ef3ff75_566
                                                                        value_569 = value_568
                                                                        value_570 = _Vector([], 0)
                                                                        local_t2p_l374_9ec5c4477e_570 = _Cell(value_570)
                                                                        value_572 = local_t2p_l374_9ec5c4477e_570
                                                                        value_573 = value_572
                                                                        value_574 = _Vector([], 0)
                                                                        local_t2p_l375_d66d67585e_574 = _Cell(value_574)
                                                                        value_576 = local_t2p_l375_d66d67585e_574
                                                                        value_577 = value_576
                                                                        value_578 = _Vector([], 0)
                                                                        local_t2p_l376_fb16f85676_578 = _Cell(value_578)
                                                                        value_580 = local_t2p_l376_fb16f85676_578
                                                                        value_581 = value_580
                                                                        value_582 = unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(value_569, value_573, value_577, value_581)
                                                                        local_t2p_l377_3c3776ac74_582 = _Cell(value_582)
                                                                        value_584 = local_t2p_l377_3c3776ac74_582
                                                                        value_585 = value_584
                                                                        return value_585
                                                                    value_586 = value_565()
                                                                    local_t2p_l378_4cbf8bf8ea_586 = value_586
                                                                    def value_588():
                                                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                                                        local_t2p_l379_bc5cb47596_588 = 0.0
                                                                        while True:
                                                                            value_590 = local_t2p_l379_bc5cb47596_588
                                                                            value_591 = local_t2p_l350_8dda48208b_4
                                                                            if value_591 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_592 = value_591._value if not value_591._state else value_591.get()
                                                                            value_593 = (value_592._fields[0].get() if value_592._addressed & (1 << 0) else value_592._fields[0])
                                                                            if value_593 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_594 = value_593._value if not value_593._state else value_593.get()
                                                                            value_595 = len(value_594.cells)
                                                                            value_596 = int(value_595) & ((1 << 64) - 1)
                                                                            value_597 = float(value_596)
                                                                            value_598 = value_590 < value_597
                                                                            value_599 = value_598
                                                                            if not value_599:
                                                                                break
                                                                            try:
                                                                                value_600 = local_t2p_l378_4cbf8bf8ea_586
                                                                                if value_600 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_601 = value_600._value if not value_600._state else value_600.get()
                                                                                value_602 = (value_601._fields[0].get() if value_601._addressed & (1 << 0) else value_601._fields[0])
                                                                                if value_602 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_603 = value_602._value if not value_602._state else value_602.get()
                                                                                value_604 = local_t2p_l350_8dda48208b_4
                                                                                if value_604 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_605 = value_604._value if not value_604._state else value_604.get()
                                                                                value_606 = (value_605._fields[0].get() if value_605._addressed & (1 << 0) else value_605._fields[0])
                                                                                if value_606 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_607 = value_606._value if not value_606._state else value_606.get()
                                                                                value_608 = local_t2p_l379_bc5cb47596_588
                                                                                value_609 = value_608
                                                                                if math.isnan(value_609):
                                                                                    value_609 = 0
                                                                                elif math.isinf(value_609):
                                                                                    value_609 = ((1 << 64) - 1) if value_609 > 0 else 0
                                                                                else:
                                                                                    value_609 = int(value_609)
                                                                                value_610 = int(value_609) & ((1 << 64) - 1)
                                                                                if value_610 < 0 or value_610 >= len(value_607.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_611 = value_607.cells[value_610]
                                                                                value_611 = value_611._value if not value_611._state else value_611.get()
                                                                                value_612 = value_603.capacity
                                                                                try:
                                                                                    value_603.cells.append(_Cell(value_611))
                                                                                    value_613 = len(value_603.cells)
                                                                                    value_603.capacity = value_612 if value_613 <= value_612 else max(value_613, max(1, value_612 * 2))
                                                                                    if value_603.capacity != value_612:
                                                                                        value_603.owner = object()
                                                                                except (MemoryError, OverflowError):
                                                                                    raise PortableFault(1, None)
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                value_614 = local_t2p_l379_bc5cb47596_588
                                                                                value_615 = value_614 + 1.0
                                                                                local_t2p_l379_bc5cb47596_588 = value_615
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                    value_588()
                                                                    def value_616():
                                                                        nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                                                        local_t2p_l380_2a14d53fa9_616 = 0.0
                                                                        while True:
                                                                            value_618 = local_t2p_l380_2a14d53fa9_616
                                                                            value_619 = local_t2p_l350_8dda48208b_4
                                                                            if value_619 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_620 = value_619._value if not value_619._state else value_619.get()
                                                                            value_621 = (value_620._fields[1].get() if value_620._addressed & (1 << 1) else value_620._fields[1])
                                                                            if value_621 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_622 = value_621._value if not value_621._state else value_621.get()
                                                                            value_623 = len(value_622.cells)
                                                                            value_624 = int(value_623) & ((1 << 64) - 1)
                                                                            value_625 = float(value_624)
                                                                            value_626 = value_618 < value_625
                                                                            value_627 = value_626
                                                                            if not value_627:
                                                                                break
                                                                            try:
                                                                                value_628 = local_t2p_l378_4cbf8bf8ea_586
                                                                                if value_628 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_629 = value_628._value if not value_628._state else value_628.get()
                                                                                value_630 = (value_629._fields[1].get() if value_629._addressed & (1 << 1) else value_629._fields[1])
                                                                                if value_630 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_631 = value_630._value if not value_630._state else value_630.get()
                                                                                value_632 = local_t2p_l350_8dda48208b_4
                                                                                if value_632 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_633 = value_632._value if not value_632._state else value_632.get()
                                                                                value_634 = (value_633._fields[1].get() if value_633._addressed & (1 << 1) else value_633._fields[1])
                                                                                if value_634 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_635 = value_634._value if not value_634._state else value_634.get()
                                                                                value_636 = local_t2p_l380_2a14d53fa9_616
                                                                                value_637 = value_636
                                                                                if math.isnan(value_637):
                                                                                    value_637 = 0
                                                                                elif math.isinf(value_637):
                                                                                    value_637 = ((1 << 64) - 1) if value_637 > 0 else 0
                                                                                else:
                                                                                    value_637 = int(value_637)
                                                                                value_638 = int(value_637) & ((1 << 64) - 1)
                                                                                if value_638 < 0 or value_638 >= len(value_635.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_639 = value_635.cells[value_638]
                                                                                value_639 = value_639._value if not value_639._state else value_639.get()
                                                                                value_640 = value_631.capacity
                                                                                try:
                                                                                    value_631.cells.append(_Cell(value_639))
                                                                                    value_641 = len(value_631.cells)
                                                                                    value_631.capacity = value_640 if value_641 <= value_640 else max(value_641, max(1, value_640 * 2))
                                                                                    if value_631.capacity != value_640:
                                                                                        value_631.owner = object()
                                                                                except (MemoryError, OverflowError):
                                                                                    raise PortableFault(1, None)
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                value_642 = local_t2p_l380_2a14d53fa9_616
                                                                                value_643 = value_642 + 1.0
                                                                                local_t2p_l380_2a14d53fa9_616 = value_643
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                                    value_616()
                                                                    local_t2p_l381_1f63369ed3_643 = False
                                                                    value_645 = local_t2p_l346_6915abd1f2_0
                                                                    value_646 = local_t2p_l347_8684e3be51_1
                                                                    value_647 = local_t2p_l356_bd67c8ae33_22
                                                                    value_648 = value_647 + 3.0
                                                                    value_649 = local_t2p_l357_942e417ea2_24
                                                                    value_650 = local_t2p_l378_4cbf8bf8ea_586
                                                                    value_651 = -(1.0)
                                                                    value_652 = local_t2p_l358_0a0b7adb78_32
                                                                    value_653 = value_652 == 11.0
                                                                    if value_653:
                                                                        value_654 = 1.0
                                                                    else:
                                                                        value_655 = -(1.0)
                                                                        value_654 = value_655
                                                                    value_656 = fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9(state, value_645, value_646, value_648, value_649, value_650, value_651, value_654, True)
                                                                    value_657 = value_656 >= 0.0
                                                                    local_t2p_l381_1f63369ed3_643 = value_657
                                                                    value_658 = local_t2p_l353_e7ab0aad91_10
                                                                    if value_658 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_659 = value_658._value if not value_658._state else value_658.get()
                                                                    value_660 = local_t2p_l356_bd67c8ae33_22
                                                                    value_661 = value_660 + 1.0
                                                                    value_662 = value_661
                                                                    if math.isnan(value_662):
                                                                        value_662 = 0
                                                                    elif math.isinf(value_662):
                                                                        value_662 = ((1 << 64) - 1) if value_662 > 0 else 0
                                                                    else:
                                                                        value_662 = int(value_662)
                                                                    value_663 = int(value_662) & ((1 << 64) - 1)
                                                                    if value_663 < 0 or value_663 >= len(value_659.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_664 = value_659.cells[value_663]
                                                                    value_664 = value_664._value if not value_664._state else value_664.get()
                                                                    value_665 = value_664 == 1.0
                                                                    if value_665:
                                                                        def value_666():
                                                                            nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42, local_t2p_l381_1f63369ed3_643
                                                                            value_667 = local_t2p_l381_1f63369ed3_643
                                                                            if value_667:
                                                                                local_t2p_l360_0fb3d2e78f_42 = False
                                                                            else:
                                                                                value_668 = local_t2p_l356_bd67c8ae33_22
                                                                                value_669 = local_t2p_l353_e7ab0aad91_10
                                                                                if value_669 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_670 = value_669._value if not value_669._state else value_669.get()
                                                                                value_671 = local_t2p_l356_bd67c8ae33_22
                                                                                value_672 = value_671 + 2.0
                                                                                value_673 = value_672
                                                                                if math.isnan(value_673):
                                                                                    value_673 = 0
                                                                                elif math.isinf(value_673):
                                                                                    value_673 = ((1 << 64) - 1) if value_673 > 0 else 0
                                                                                else:
                                                                                    value_673 = int(value_673)
                                                                                value_674 = int(value_673) & ((1 << 64) - 1)
                                                                                if value_674 < 0 or value_674 >= len(value_670.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_675 = value_670.cells[value_674]
                                                                                value_675 = value_675._value if not value_675._state else value_675.get()
                                                                                value_676 = 3.0 + value_675
                                                                                value_677 = value_668 + value_676
                                                                                local_t2p_l356_bd67c8ae33_22 = value_677
                                                                        value_666()
                                                                    else:
                                                                        def value_678():
                                                                            nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42, local_t2p_l381_1f63369ed3_643
                                                                            value_679 = local_t2p_l381_1f63369ed3_643
                                                                            if value_679:
                                                                                local_t2p_l382_eec980ca0d_679 = 0.0
                                                                                while True:
                                                                                    value_681 = local_t2p_l382_eec980ca0d_679
                                                                                    value_682 = local_t2p_l350_8dda48208b_4
                                                                                    if value_682 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_683 = value_682._value if not value_682._state else value_682.get()
                                                                                    value_684 = (value_683._fields[0].get() if value_683._addressed & (1 << 0) else value_683._fields[0])
                                                                                    if value_684 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_685 = value_684._value if not value_684._state else value_684.get()
                                                                                    value_686 = len(value_685.cells)
                                                                                    value_687 = int(value_686) & ((1 << 64) - 1)
                                                                                    value_688 = float(value_687)
                                                                                    value_689 = value_681 < value_688
                                                                                    value_690 = value_689
                                                                                    if not value_690:
                                                                                        break
                                                                                    try:
                                                                                        value_691 = local_t2p_l378_4cbf8bf8ea_586
                                                                                        if value_691 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_692 = value_691._value if not value_691._state else value_691.get()
                                                                                        value_693 = (value_692._fields[0].get() if value_692._addressed & (1 << 0) else value_692._fields[0])
                                                                                        if value_693 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_694 = value_693._value if not value_693._state else value_693.get()
                                                                                        value_695 = local_t2p_l382_eec980ca0d_679
                                                                                        value_696 = value_695
                                                                                        if math.isnan(value_696):
                                                                                            value_696 = 0
                                                                                        elif math.isinf(value_696):
                                                                                            value_696 = ((1 << 64) - 1) if value_696 > 0 else 0
                                                                                        else:
                                                                                            value_696 = int(value_696)
                                                                                        value_697 = int(value_696) & ((1 << 64) - 1)
                                                                                        if value_697 < 0 or value_697 >= len(value_694.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_698 = value_694.cells[value_697]
                                                                                        value_698 = value_698._value if not value_698._state else value_698.get()
                                                                                        value_699 = local_t2p_l350_8dda48208b_4
                                                                                        if value_699 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_700 = value_699._value if not value_699._state else value_699.get()
                                                                                        value_701 = (value_700._fields[0].get() if value_700._addressed & (1 << 0) else value_700._fields[0])
                                                                                        if value_701 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_702 = value_701._value if not value_701._state else value_701.get()
                                                                                        value_703 = local_t2p_l382_eec980ca0d_679
                                                                                        value_704 = value_703
                                                                                        if math.isnan(value_704):
                                                                                            value_704 = 0
                                                                                        elif math.isinf(value_704):
                                                                                            value_704 = ((1 << 64) - 1) if value_704 > 0 else 0
                                                                                        else:
                                                                                            value_704 = int(value_704)
                                                                                        value_705 = int(value_704) & ((1 << 64) - 1)
                                                                                        if value_705 < 0 or value_705 >= len(value_702.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_706 = value_702.cells[value_705]
                                                                                        value_706 = value_706._value if not value_706._state else value_706.get()
                                                                                        value_707 = value_698 != value_706
                                                                                        if value_707:
                                                                                            value_708 = local_t2p_l350_8dda48208b_4
                                                                                            value_709 = local_t2p_l382_eec980ca0d_679
                                                                                            value_710 = local_t2p_l378_4cbf8bf8ea_586
                                                                                            if value_710 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_711 = value_710._value if not value_710._state else value_710.get()
                                                                                            value_712 = (value_711._fields[0].get() if value_711._addressed & (1 << 0) else value_711._fields[0])
                                                                                            if value_712 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_713 = value_712._value if not value_712._state else value_712.get()
                                                                                            value_714 = local_t2p_l382_eec980ca0d_679
                                                                                            value_715 = value_714
                                                                                            if math.isnan(value_715):
                                                                                                value_715 = 0
                                                                                            elif math.isinf(value_715):
                                                                                                value_715 = ((1 << 64) - 1) if value_715 > 0 else 0
                                                                                            else:
                                                                                                value_715 = int(value_715)
                                                                                            value_716 = int(value_715) & ((1 << 64) - 1)
                                                                                            if value_716 < 0 or value_716 >= len(value_713.cells):
                                                                                                raise PortableFault(1, None)
                                                                                            value_717 = value_713.cells[value_716]
                                                                                            value_717 = value_717._value if not value_717._state else value_717.get()
                                                                                            value_718 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_708, value_709, value_717, True)
                                                                                        else:
                                                                                            pass
                                                                                    except _Continue:
                                                                                        pass
                                                                                    except _Break:
                                                                                        break
                                                                                    try:
                                                                                        value_719 = local_t2p_l382_eec980ca0d_679
                                                                                        value_720 = value_719 + 1.0
                                                                                        local_t2p_l382_eec980ca0d_679 = value_720
                                                                                    except _Continue:
                                                                                        continue
                                                                                    except _Break:
                                                                                        break
                                                                                value_721 = local_t2p_l356_bd67c8ae33_22
                                                                                value_722 = local_t2p_l353_e7ab0aad91_10
                                                                                if value_722 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_723 = value_722._value if not value_722._state else value_722.get()
                                                                                value_724 = local_t2p_l356_bd67c8ae33_22
                                                                                value_725 = value_724 + 2.0
                                                                                value_726 = value_725
                                                                                if math.isnan(value_726):
                                                                                    value_726 = 0
                                                                                elif math.isinf(value_726):
                                                                                    value_726 = ((1 << 64) - 1) if value_726 > 0 else 0
                                                                                else:
                                                                                    value_726 = int(value_726)
                                                                                value_727 = int(value_726) & ((1 << 64) - 1)
                                                                                if value_727 < 0 or value_727 >= len(value_723.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_728 = value_723.cells[value_727]
                                                                                value_728 = value_728._value if not value_728._state else value_728.get()
                                                                                value_729 = 3.0 + value_728
                                                                                value_730 = value_721 + value_729
                                                                                local_t2p_l356_bd67c8ae33_22 = value_730
                                                                            else:
                                                                                local_t2p_l360_0fb3d2e78f_42 = False
                                                                        value_678()
                                                                else:
                                                                    value_731 = local_t2p_l358_0a0b7adb78_32
                                                                    value_732 = value_731 == 12.0
                                                                    if value_732:
                                                                        def value_733():
                                                                            nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                                                            value_734 = local_t2p_l353_e7ab0aad91_10
                                                                            if value_734 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_735 = value_734._value if not value_734._state else value_734.get()
                                                                            value_736 = local_t2p_l356_bd67c8ae33_22
                                                                            value_737 = value_736 + 1.0
                                                                            value_738 = value_737
                                                                            if math.isnan(value_738):
                                                                                value_738 = 0
                                                                            elif math.isinf(value_738):
                                                                                value_738 = ((1 << 64) - 1) if value_738 > 0 else 0
                                                                            else:
                                                                                value_738 = int(value_738)
                                                                            value_739 = int(value_738) & ((1 << 64) - 1)
                                                                            if value_739 < 0 or value_739 >= len(value_735.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_740 = value_735.cells[value_739]
                                                                            value_740 = value_740._value if not value_740._state else value_740.get()
                                                                            local_t2p_l383_c3ad26a57c_740 = value_740
                                                                            while True:
                                                                                value_742 = local_t2p_l383_c3ad26a57c_740
                                                                                value_743 = local_t2p_l353_e7ab0aad91_10
                                                                                if value_743 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_744 = value_743._value if not value_743._state else value_743.get()
                                                                                value_745 = local_t2p_l356_bd67c8ae33_22
                                                                                value_746 = value_745 + 2.0
                                                                                value_747 = value_746
                                                                                if math.isnan(value_747):
                                                                                    value_747 = 0
                                                                                elif math.isinf(value_747):
                                                                                    value_747 = ((1 << 64) - 1) if value_747 > 0 else 0
                                                                                else:
                                                                                    value_747 = int(value_747)
                                                                                value_748 = int(value_747) & ((1 << 64) - 1)
                                                                                if value_748 < 0 or value_748 >= len(value_744.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_749 = value_744.cells[value_748]
                                                                                value_749 = value_749._value if not value_749._state else value_749.get()
                                                                                value_750 = value_742 < value_749
                                                                                value_751 = value_750
                                                                                if not value_751:
                                                                                    break
                                                                                try:
                                                                                    value_752 = local_t2p_l350_8dda48208b_4
                                                                                    value_753 = local_t2p_l383_c3ad26a57c_740
                                                                                    value_754 = -(1.0)
                                                                                    value_755 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_752, value_753, value_754, True)
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    value_756 = local_t2p_l383_c3ad26a57c_740
                                                                                    value_757 = value_756 + 1.0
                                                                                    local_t2p_l383_c3ad26a57c_740 = value_757
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                            value_758 = local_t2p_l356_bd67c8ae33_22
                                                                            value_759 = value_758 + 3.0
                                                                            local_t2p_l356_bd67c8ae33_22 = value_759
                                                                        value_733()
                                                                    else:
                                                                        def value_760():
                                                                            nonlocal local_t2p_l346_6915abd1f2_0, local_t2p_l347_8684e3be51_1, local_t2p_l348_5ae7dcd2e8_2, local_t2p_l349_5e2d6d5316_3, local_t2p_l350_8dda48208b_4, local_t2p_l351_b2d5fd1391_5, local_t2p_l352_a99d0414e6_6, local_t2p_l354_3cc7795cc5_16, local_t2p_l355_f589554cb5_20, local_t2p_l356_bd67c8ae33_22, local_t2p_l357_942e417ea2_24, local_t2p_l358_0a0b7adb78_32, local_t2p_l359_4d42653e51_41, local_t2p_l360_0fb3d2e78f_42
                                                                            value_761 = local_t2p_l358_0a0b7adb78_32
                                                                            value_762 = value_761 == 13.0
                                                                            if value_762:
                                                                                value_763 = local_t2p_l350_8dda48208b_4
                                                                                value_764 = local_t2p_l350_8dda48208b_4
                                                                                if value_764 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_765 = value_764._value if not value_764._state else value_764.get()
                                                                                value_766 = (value_765._fields[0].get() if value_765._addressed & (1 << 0) else value_765._fields[0])
                                                                                if value_766 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_767 = value_766._value if not value_766._state else value_766.get()
                                                                                value_768 = len(value_767.cells)
                                                                                value_769 = int(value_768) & ((1 << 64) - 1)
                                                                                value_770 = float(value_769)
                                                                                value_771 = local_t2p_l353_e7ab0aad91_10
                                                                                if value_771 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_772 = value_771._value if not value_771._state else value_771.get()
                                                                                value_773 = local_t2p_l356_bd67c8ae33_22
                                                                                value_774 = value_773 + 1.0
                                                                                value_775 = value_774
                                                                                if math.isnan(value_775):
                                                                                    value_775 = 0
                                                                                elif math.isinf(value_775):
                                                                                    value_775 = ((1 << 64) - 1) if value_775 > 0 else 0
                                                                                else:
                                                                                    value_775 = int(value_775)
                                                                                value_776 = int(value_775) & ((1 << 64) - 1)
                                                                                if value_776 < 0 or value_776 >= len(value_772.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_777 = value_772.cells[value_776]
                                                                                value_777 = value_777._value if not value_777._state else value_777.get()
                                                                                value_778 = value_770 + value_777
                                                                                value_779 = local_t2p_l357_942e417ea2_24
                                                                                value_780 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_763, value_778, value_779, True)
                                                                                value_781 = local_t2p_l356_bd67c8ae33_22
                                                                                value_782 = value_781 + 2.0
                                                                                local_t2p_l356_bd67c8ae33_22 = value_782
                                                                            else:
                                                                                value_783 = local_t2p_l358_0a0b7adb78_32
                                                                                value_784 = value_783 == 14.0
                                                                                if value_784:
                                                                                    value_785 = local_t2p_l350_8dda48208b_4
                                                                                    if value_785 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_786 = value_785._value if not value_785._state else value_785.get()
                                                                                    value_787 = (value_786._fields[1].get() if value_786._addressed & (1 << 1) else value_786._fields[1])
                                                                                    if value_787 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_788 = value_787._value if not value_787._state else value_787.get()
                                                                                    value_789 = local_t2p_l353_e7ab0aad91_10
                                                                                    if value_789 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_790 = value_789._value if not value_789._state else value_789.get()
                                                                                    value_791 = local_t2p_l356_bd67c8ae33_22
                                                                                    value_792 = value_791 + 1.0
                                                                                    value_793 = value_792
                                                                                    if math.isnan(value_793):
                                                                                        value_793 = 0
                                                                                    elif math.isinf(value_793):
                                                                                        value_793 = ((1 << 64) - 1) if value_793 > 0 else 0
                                                                                    else:
                                                                                        value_793 = int(value_793)
                                                                                    value_794 = int(value_793) & ((1 << 64) - 1)
                                                                                    if value_794 < 0 or value_794 >= len(value_790.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_795 = value_790.cells[value_794]
                                                                                    value_795 = value_795._value if not value_795._state else value_795.get()
                                                                                    value_796 = value_795
                                                                                    if math.isnan(value_796):
                                                                                        value_796 = 0
                                                                                    elif math.isinf(value_796):
                                                                                        value_796 = ((1 << 64) - 1) if value_796 > 0 else 0
                                                                                    else:
                                                                                        value_796 = int(value_796)
                                                                                    value_797 = int(value_796) & ((1 << 64) - 1)
                                                                                    if value_797 < 0 or value_797 >= len(value_788.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_798 = value_788.cells[value_797]
                                                                                    value_798 = value_798._value if not value_798._state else value_798.get()
                                                                                    value_799 = local_t2p_l357_942e417ea2_24
                                                                                    value_800 = value_798 == value_799
                                                                                    if value_800:
                                                                                        local_t2p_l360_0fb3d2e78f_42 = False
                                                                                    else:
                                                                                        value_801 = local_t2p_l356_bd67c8ae33_22
                                                                                        value_802 = value_801 + 2.0
                                                                                        local_t2p_l356_bd67c8ae33_22 = value_802
                                                                                else:
                                                                                    value_803 = local_t2p_l358_0a0b7adb78_32
                                                                                    value_804 = value_803 == 16.0
                                                                                    if value_804:
                                                                                        value_805 = local_t2p_l357_942e417ea2_24
                                                                                        value_806 = local_t2p_l351_b2d5fd1391_5
                                                                                        value_807 = value_805 == value_806
                                                                                        if value_807:
                                                                                            value_808 = local_t2p_l356_bd67c8ae33_22
                                                                                            value_809 = value_808 + 1.0
                                                                                            local_t2p_l356_bd67c8ae33_22 = value_809
                                                                                        else:
                                                                                            local_t2p_l360_0fb3d2e78f_42 = False
                                                                                    else:
                                                                                        value_810 = local_t2p_l358_0a0b7adb78_32
                                                                                        value_811 = value_810 == 19.0
                                                                                        if value_811:
                                                                                            value_812 = local_t2p_l350_8dda48208b_4
                                                                                            value_813 = local_t2p_l350_8dda48208b_4
                                                                                            if value_813 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_814 = value_813._value if not value_813._state else value_813.get()
                                                                                            value_815 = (value_814._fields[0].get() if value_814._addressed & (1 << 0) else value_814._fields[0])
                                                                                            if value_815 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_816 = value_815._value if not value_815._state else value_815.get()
                                                                                            value_817 = len(value_816.cells)
                                                                                            value_818 = int(value_817) & ((1 << 64) - 1)
                                                                                            value_819 = float(value_818)
                                                                                            value_820 = local_t2p_l353_e7ab0aad91_10
                                                                                            if value_820 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_821 = value_820._value if not value_820._state else value_820.get()
                                                                                            value_822 = local_t2p_l356_bd67c8ae33_22
                                                                                            value_823 = value_822 + 1.0
                                                                                            value_824 = value_823
                                                                                            if math.isnan(value_824):
                                                                                                value_824 = 0
                                                                                            elif math.isinf(value_824):
                                                                                                value_824 = ((1 << 64) - 1) if value_824 > 0 else 0
                                                                                            else:
                                                                                                value_824 = int(value_824)
                                                                                            value_825 = int(value_824) & ((1 << 64) - 1)
                                                                                            if value_825 < 0 or value_825 >= len(value_821.cells):
                                                                                                raise PortableFault(1, None)
                                                                                            value_826 = value_821.cells[value_825]
                                                                                            value_826 = value_826._value if not value_826._state else value_826.get()
                                                                                            value_827 = value_819 + value_826
                                                                                            value_828 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_812, value_827, 0.0, True)
                                                                                            value_829 = local_t2p_l356_bd67c8ae33_22
                                                                                            value_830 = value_829 + 2.0
                                                                                            local_t2p_l356_bd67c8ae33_22 = value_830
                                                                                        else:
                                                                                            value_831 = local_t2p_l358_0a0b7adb78_32
                                                                                            value_832 = value_831 == 20.0
                                                                                            if value_832:
                                                                                                value_833 = local_t2p_l350_8dda48208b_4
                                                                                                if value_833 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_834 = value_833._value if not value_833._state else value_833.get()
                                                                                                value_835 = (value_834._fields[1].get() if value_834._addressed & (1 << 1) else value_834._fields[1])
                                                                                                if value_835 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_836 = value_835._value if not value_835._state else value_835.get()
                                                                                                value_837 = local_t2p_l353_e7ab0aad91_10
                                                                                                if value_837 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_838 = value_837._value if not value_837._state else value_837.get()
                                                                                                value_839 = local_t2p_l356_bd67c8ae33_22
                                                                                                value_840 = value_839 + 1.0
                                                                                                value_841 = value_840
                                                                                                if math.isnan(value_841):
                                                                                                    value_841 = 0
                                                                                                elif math.isinf(value_841):
                                                                                                    value_841 = ((1 << 64) - 1) if value_841 > 0 else 0
                                                                                                else:
                                                                                                    value_841 = int(value_841)
                                                                                                value_842 = int(value_841) & ((1 << 64) - 1)
                                                                                                if value_842 < 0 or value_842 >= len(value_838.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_843 = value_838.cells[value_842]
                                                                                                value_843 = value_843._value if not value_843._state else value_843.get()
                                                                                                value_844 = value_843
                                                                                                if math.isnan(value_844):
                                                                                                    value_844 = 0
                                                                                                elif math.isinf(value_844):
                                                                                                    value_844 = ((1 << 64) - 1) if value_844 > 0 else 0
                                                                                                else:
                                                                                                    value_844 = int(value_844)
                                                                                                value_845 = int(value_844) & ((1 << 64) - 1)
                                                                                                if value_845 < 0 or value_845 >= len(value_836.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_846 = value_836.cells[value_845]
                                                                                                value_846 = value_846._value if not value_846._state else value_846.get()
                                                                                                local_t2p_l384_0b8bfe78f7_846 = value_846
                                                                                                value_848 = local_t2p_l384_0b8bfe78f7_846
                                                                                                value_849 = local_t2p_l353_e7ab0aad91_10
                                                                                                if value_849 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_850 = value_849._value if not value_849._state else value_849.get()
                                                                                                value_851 = local_t2p_l356_bd67c8ae33_22
                                                                                                value_852 = value_851 + 2.0
                                                                                                value_853 = value_852
                                                                                                if math.isnan(value_853):
                                                                                                    value_853 = 0
                                                                                                elif math.isinf(value_853):
                                                                                                    value_853 = ((1 << 64) - 1) if value_853 > 0 else 0
                                                                                                else:
                                                                                                    value_853 = int(value_853)
                                                                                                value_854 = int(value_853) & ((1 << 64) - 1)
                                                                                                if value_854 < 0 or value_854 >= len(value_850.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_855 = value_850.cells[value_854]
                                                                                                value_855 = value_855._value if not value_855._state else value_855.get()
                                                                                                value_856 = value_848 < value_855
                                                                                                if value_856:
                                                                                                    value_857 = local_t2p_l356_bd67c8ae33_22
                                                                                                    value_858 = value_857 + 6.0
                                                                                                    local_t2p_l356_bd67c8ae33_22 = value_858
                                                                                                else:
                                                                                                    value_859 = local_t2p_l353_e7ab0aad91_10
                                                                                                    if value_859 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_860 = value_859._value if not value_859._state else value_859.get()
                                                                                                    value_861 = local_t2p_l356_bd67c8ae33_22
                                                                                                    value_862 = value_861 + 3.0
                                                                                                    value_863 = value_862
                                                                                                    if math.isnan(value_863):
                                                                                                        value_863 = 0
                                                                                                    elif math.isinf(value_863):
                                                                                                        value_863 = ((1 << 64) - 1) if value_863 > 0 else 0
                                                                                                    else:
                                                                                                        value_863 = int(value_863)
                                                                                                    value_864 = int(value_863) & ((1 << 64) - 1)
                                                                                                    if value_864 < 0 or value_864 >= len(value_860.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_865 = value_860.cells[value_864]
                                                                                                    value_865 = value_865._value if not value_865._state else value_865.get()
                                                                                                    value_866 = value_865 >= 0.0
                                                                                                    value_867 = value_866
                                                                                                    if value_866:
                                                                                                        value_868 = local_t2p_l384_0b8bfe78f7_846
                                                                                                        value_869 = local_t2p_l353_e7ab0aad91_10
                                                                                                        if value_869 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_870 = value_869._value if not value_869._state else value_869.get()
                                                                                                        value_871 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_872 = value_871 + 3.0
                                                                                                        value_873 = value_872
                                                                                                        if math.isnan(value_873):
                                                                                                            value_873 = 0
                                                                                                        elif math.isinf(value_873):
                                                                                                            value_873 = ((1 << 64) - 1) if value_873 > 0 else 0
                                                                                                        else:
                                                                                                            value_873 = int(value_873)
                                                                                                        value_874 = int(value_873) & ((1 << 64) - 1)
                                                                                                        if value_874 < 0 or value_874 >= len(value_870.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_875 = value_870.cells[value_874]
                                                                                                        value_875 = value_875._value if not value_875._state else value_875.get()
                                                                                                        value_876 = value_868 >= value_875
                                                                                                        value_867 = value_876
                                                                                                    if value_867:
                                                                                                        value_877 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_878 = local_t2p_l353_e7ab0aad91_10
                                                                                                        if value_878 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_879 = value_878._value if not value_878._state else value_878.get()
                                                                                                        value_880 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_881 = value_880 + 5.0
                                                                                                        value_882 = value_881
                                                                                                        if math.isnan(value_882):
                                                                                                            value_882 = 0
                                                                                                        elif math.isinf(value_882):
                                                                                                            value_882 = ((1 << 64) - 1) if value_882 > 0 else 0
                                                                                                        else:
                                                                                                            value_882 = int(value_882)
                                                                                                        value_883 = int(value_882) & ((1 << 64) - 1)
                                                                                                        if value_883 < 0 or value_883 >= len(value_879.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_884 = value_879.cells[value_883]
                                                                                                        value_884 = value_884._value if not value_884._state else value_884.get()
                                                                                                        value_885 = value_877 + value_884
                                                                                                        local_t2p_l356_bd67c8ae33_22 = value_885
                                                                                                    else:
                                                                                                        value_886 = local_t2p_l353_e7ab0aad91_10
                                                                                                        if value_886 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_887 = value_886._value if not value_886._state else value_886.get()
                                                                                                        value_888 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_889 = value_888 + 4.0
                                                                                                        value_890 = value_889
                                                                                                        if math.isnan(value_890):
                                                                                                            value_890 = 0
                                                                                                        elif math.isinf(value_890):
                                                                                                            value_890 = ((1 << 64) - 1) if value_890 > 0 else 0
                                                                                                        else:
                                                                                                            value_890 = int(value_890)
                                                                                                        value_891 = int(value_890) & ((1 << 64) - 1)
                                                                                                        if value_891 < 0 or value_891 >= len(value_887.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_892 = value_887.cells[value_891]
                                                                                                        value_892 = value_892._value if not value_892._state else value_892.get()
                                                                                                        value_893 = value_892 == 1.0
                                                                                                        local_t2p_l385_56d5c46ce1_893 = value_893
                                                                                                        value_895 = local_t2p_l350_8dda48208b_4
                                                                                                        if value_895 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_896 = value_895._value if not value_895._state else value_895.get()
                                                                                                        value_897 = (value_896._fields[2].get() if value_896._addressed & (1 << 2) else value_896._fields[2])
                                                                                                        if value_897 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_898 = value_897._value if not value_897._state else value_897.get()
                                                                                                        value_899 = local_t2p_l385_56d5c46ce1_893
                                                                                                        if value_899:
                                                                                                            value_901 = local_t2p_l356_bd67c8ae33_22
                                                                                                            value_902 = local_t2p_l353_e7ab0aad91_10
                                                                                                            if value_902 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_903 = value_902._value if not value_902._state else value_902.get()
                                                                                                            value_904 = local_t2p_l356_bd67c8ae33_22
                                                                                                            value_905 = value_904 + 5.0
                                                                                                            value_906 = value_905
                                                                                                            if math.isnan(value_906):
                                                                                                                value_906 = 0
                                                                                                            elif math.isinf(value_906):
                                                                                                                value_906 = ((1 << 64) - 1) if value_906 > 0 else 0
                                                                                                            else:
                                                                                                                value_906 = int(value_906)
                                                                                                            value_907 = int(value_906) & ((1 << 64) - 1)
                                                                                                            if value_907 < 0 or value_907 >= len(value_903.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_908 = value_903.cells[value_907]
                                                                                                            value_908 = value_908._value if not value_908._state else value_908.get()
                                                                                                            value_909 = value_901 + value_908
                                                                                                            value_900 = value_909
                                                                                                        else:
                                                                                                            value_910 = local_t2p_l356_bd67c8ae33_22
                                                                                                            value_911 = value_910 + 6.0
                                                                                                            value_900 = value_911
                                                                                                        value_912 = value_898.capacity
                                                                                                        try:
                                                                                                            value_898.cells.append(_Cell(value_900))
                                                                                                            value_913 = len(value_898.cells)
                                                                                                            value_898.capacity = value_912 if value_913 <= value_912 else max(value_913, max(1, value_912 * 2))
                                                                                                            if value_898.capacity != value_912:
                                                                                                                value_898.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_914 = local_t2p_l350_8dda48208b_4
                                                                                                        if value_914 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_915 = value_914._value if not value_914._state else value_914.get()
                                                                                                        value_916 = (value_915._fields[2].get() if value_915._addressed & (1 << 2) else value_915._fields[2])
                                                                                                        if value_916 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_917 = value_916._value if not value_916._state else value_916.get()
                                                                                                        value_918 = local_t2p_l357_942e417ea2_24
                                                                                                        value_919 = value_917.capacity
                                                                                                        try:
                                                                                                            value_917.cells.append(_Cell(value_918))
                                                                                                            value_920 = len(value_917.cells)
                                                                                                            value_917.capacity = value_919 if value_920 <= value_919 else max(value_920, max(1, value_919 * 2))
                                                                                                            if value_917.capacity != value_919:
                                                                                                                value_917.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_921 = local_t2p_l350_8dda48208b_4
                                                                                                        if value_921 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_922 = value_921._value if not value_921._state else value_921.get()
                                                                                                        value_923 = (value_922._fields[2].get() if value_922._addressed & (1 << 2) else value_922._fields[2])
                                                                                                        if value_923 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_924 = value_923._value if not value_923._state else value_923.get()
                                                                                                        value_925 = local_t2p_l350_8dda48208b_4
                                                                                                        if value_925 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_926 = value_925._value if not value_925._state else value_925.get()
                                                                                                        value_927 = (value_926._fields[3].get() if value_926._addressed & (1 << 3) else value_926._fields[3])
                                                                                                        if value_927 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_928 = value_927._value if not value_927._state else value_927.get()
                                                                                                        value_929 = len(value_928.cells)
                                                                                                        value_930 = int(value_929) & ((1 << 64) - 1)
                                                                                                        value_931 = float(value_930)
                                                                                                        value_932 = value_924.capacity
                                                                                                        try:
                                                                                                            value_924.cells.append(_Cell(value_931))
                                                                                                            value_933 = len(value_924.cells)
                                                                                                            value_924.capacity = value_932 if value_933 <= value_932 else max(value_933, max(1, value_932 * 2))
                                                                                                            if value_924.capacity != value_932:
                                                                                                                value_924.owner = object()
                                                                                                        except (MemoryError, OverflowError):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_934 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_935 = local_t2p_l385_56d5c46ce1_893
                                                                                                        if value_935:
                                                                                                            value_936 = 6.0
                                                                                                        else:
                                                                                                            value_937 = local_t2p_l353_e7ab0aad91_10
                                                                                                            if value_937 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_938 = value_937._value if not value_937._state else value_937.get()
                                                                                                            value_939 = local_t2p_l356_bd67c8ae33_22
                                                                                                            value_940 = value_939 + 5.0
                                                                                                            value_941 = value_940
                                                                                                            if math.isnan(value_941):
                                                                                                                value_941 = 0
                                                                                                            elif math.isinf(value_941):
                                                                                                                value_941 = ((1 << 64) - 1) if value_941 > 0 else 0
                                                                                                            else:
                                                                                                                value_941 = int(value_941)
                                                                                                            value_942 = int(value_941) & ((1 << 64) - 1)
                                                                                                            if value_942 < 0 or value_942 >= len(value_938.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_943 = value_938.cells[value_942]
                                                                                                            value_943 = value_943._value if not value_943._state else value_943.get()
                                                                                                            value_936 = value_943
                                                                                                        value_944 = value_934 + value_936
                                                                                                        local_t2p_l356_bd67c8ae33_22 = value_944
                                                                                            else:
                                                                                                value_945 = local_t2p_l358_0a0b7adb78_32
                                                                                                value_946 = value_945 == 21.0
                                                                                                if value_946:
                                                                                                    value_947 = local_t2p_l350_8dda48208b_4
                                                                                                    if value_947 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_948 = value_947._value if not value_947._state else value_947.get()
                                                                                                    value_949 = (value_948._fields[1].get() if value_948._addressed & (1 << 1) else value_948._fields[1])
                                                                                                    if value_949 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_950 = value_949._value if not value_949._state else value_949.get()
                                                                                                    value_951 = local_t2p_l353_e7ab0aad91_10
                                                                                                    if value_951 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_952 = value_951._value if not value_951._state else value_951.get()
                                                                                                    value_953 = local_t2p_l356_bd67c8ae33_22
                                                                                                    value_954 = value_953 + 1.0
                                                                                                    value_955 = value_954
                                                                                                    if math.isnan(value_955):
                                                                                                        value_955 = 0
                                                                                                    elif math.isinf(value_955):
                                                                                                        value_955 = ((1 << 64) - 1) if value_955 > 0 else 0
                                                                                                    else:
                                                                                                        value_955 = int(value_955)
                                                                                                    value_956 = int(value_955) & ((1 << 64) - 1)
                                                                                                    if value_956 < 0 or value_956 >= len(value_952.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_957 = value_952.cells[value_956]
                                                                                                    value_957 = value_957._value if not value_957._state else value_957.get()
                                                                                                    value_958 = value_957
                                                                                                    if math.isnan(value_958):
                                                                                                        value_958 = 0
                                                                                                    elif math.isinf(value_958):
                                                                                                        value_958 = ((1 << 64) - 1) if value_958 > 0 else 0
                                                                                                    else:
                                                                                                        value_958 = int(value_958)
                                                                                                    value_959 = int(value_958) & ((1 << 64) - 1)
                                                                                                    if value_959 < 0 or value_959 >= len(value_950.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_960 = value_950.cells[value_959]
                                                                                                    value_960 = value_960._value if not value_960._state else value_960.get()
                                                                                                    local_t2p_l386_24bcf44e94_960 = value_960
                                                                                                    value_962 = local_t2p_l386_24bcf44e94_960
                                                                                                    value_963 = local_t2p_l353_e7ab0aad91_10
                                                                                                    if value_963 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_964 = value_963._value if not value_963._state else value_963.get()
                                                                                                    value_965 = local_t2p_l356_bd67c8ae33_22
                                                                                                    value_966 = value_965 + 2.0
                                                                                                    value_967 = value_966
                                                                                                    if math.isnan(value_967):
                                                                                                        value_967 = 0
                                                                                                    elif math.isinf(value_967):
                                                                                                        value_967 = ((1 << 64) - 1) if value_967 > 0 else 0
                                                                                                    else:
                                                                                                        value_967 = int(value_967)
                                                                                                    value_968 = int(value_967) & ((1 << 64) - 1)
                                                                                                    if value_968 < 0 or value_968 >= len(value_964.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_969 = value_964.cells[value_968]
                                                                                                    value_969 = value_969._value if not value_969._state else value_969.get()
                                                                                                    value_970 = value_962 >= value_969
                                                                                                    value_971 = value_970
                                                                                                    if value_970:
                                                                                                        value_972 = local_t2p_l350_8dda48208b_4
                                                                                                        if value_972 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_973 = value_972._value if not value_972._state else value_972.get()
                                                                                                        value_974 = (value_973._fields[1].get() if value_973._addressed & (1 << 1) else value_973._fields[1])
                                                                                                        if value_974 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_975 = value_974._value if not value_974._state else value_974.get()
                                                                                                        value_976 = local_t2p_l353_e7ab0aad91_10
                                                                                                        if value_976 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_977 = value_976._value if not value_976._state else value_976.get()
                                                                                                        value_978 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_979 = value_978 + 3.0
                                                                                                        value_980 = value_979
                                                                                                        if math.isnan(value_980):
                                                                                                            value_980 = 0
                                                                                                        elif math.isinf(value_980):
                                                                                                            value_980 = ((1 << 64) - 1) if value_980 > 0 else 0
                                                                                                        else:
                                                                                                            value_980 = int(value_980)
                                                                                                        value_981 = int(value_980) & ((1 << 64) - 1)
                                                                                                        if value_981 < 0 or value_981 >= len(value_977.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_982 = value_977.cells[value_981]
                                                                                                        value_982 = value_982._value if not value_982._state else value_982.get()
                                                                                                        value_983 = value_982
                                                                                                        if math.isnan(value_983):
                                                                                                            value_983 = 0
                                                                                                        elif math.isinf(value_983):
                                                                                                            value_983 = ((1 << 64) - 1) if value_983 > 0 else 0
                                                                                                        else:
                                                                                                            value_983 = int(value_983)
                                                                                                        value_984 = int(value_983) & ((1 << 64) - 1)
                                                                                                        if value_984 < 0 or value_984 >= len(value_975.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_985 = value_975.cells[value_984]
                                                                                                        value_985 = value_985._value if not value_985._state else value_985.get()
                                                                                                        value_986 = local_t2p_l357_942e417ea2_24
                                                                                                        value_987 = value_985 == value_986
                                                                                                        value_971 = value_987
                                                                                                    if value_971:
                                                                                                        local_t2p_l360_0fb3d2e78f_42 = False
                                                                                                    else:
                                                                                                        value_988 = local_t2p_l350_8dda48208b_4
                                                                                                        value_989 = local_t2p_l350_8dda48208b_4
                                                                                                        if value_989 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_990 = value_989._value if not value_989._state else value_989.get()
                                                                                                        value_991 = (value_990._fields[0].get() if value_990._addressed & (1 << 0) else value_990._fields[0])
                                                                                                        if value_991 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_992 = value_991._value if not value_991._state else value_991.get()
                                                                                                        value_993 = len(value_992.cells)
                                                                                                        value_994 = int(value_993) & ((1 << 64) - 1)
                                                                                                        value_995 = float(value_994)
                                                                                                        value_996 = local_t2p_l353_e7ab0aad91_10
                                                                                                        if value_996 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_997 = value_996._value if not value_996._state else value_996.get()
                                                                                                        value_998 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_999 = value_998 + 1.0
                                                                                                        value_1000 = value_999
                                                                                                        if math.isnan(value_1000):
                                                                                                            value_1000 = 0
                                                                                                        elif math.isinf(value_1000):
                                                                                                            value_1000 = ((1 << 64) - 1) if value_1000 > 0 else 0
                                                                                                        else:
                                                                                                            value_1000 = int(value_1000)
                                                                                                        value_1001 = int(value_1000) & ((1 << 64) - 1)
                                                                                                        if value_1001 < 0 or value_1001 >= len(value_997.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_1002 = value_997.cells[value_1001]
                                                                                                        value_1002 = value_1002._value if not value_1002._state else value_1002.get()
                                                                                                        value_1003 = value_995 + value_1002
                                                                                                        value_1004 = local_t2p_l386_24bcf44e94_960
                                                                                                        value_1005 = value_1004 + 1.0
                                                                                                        value_1006 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, value_988, value_1003, value_1005, True)
                                                                                                        value_1007 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_1008 = local_t2p_l353_e7ab0aad91_10
                                                                                                        if value_1008 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_1009 = value_1008._value if not value_1008._state else value_1008.get()
                                                                                                        value_1010 = local_t2p_l356_bd67c8ae33_22
                                                                                                        value_1011 = value_1010 + 4.0
                                                                                                        value_1012 = value_1011
                                                                                                        if math.isnan(value_1012):
                                                                                                            value_1012 = 0
                                                                                                        elif math.isinf(value_1012):
                                                                                                            value_1012 = ((1 << 64) - 1) if value_1012 > 0 else 0
                                                                                                        else:
                                                                                                            value_1012 = int(value_1012)
                                                                                                        value_1013 = int(value_1012) & ((1 << 64) - 1)
                                                                                                        if value_1013 < 0 or value_1013 >= len(value_1009.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_1014 = value_1009.cells[value_1013]
                                                                                                        value_1014 = value_1014._value if not value_1014._state else value_1014.get()
                                                                                                        value_1015 = value_1007 + value_1014
                                                                                                        local_t2p_l356_bd67c8ae33_22 = value_1015
                                                                                                else:
                                                                                                    local_t2p_l360_0fb3d2e78f_42 = False
                                                                        value_760()
                                    value_251()
                value_1016 = local_t2p_l360_0fb3d2e78f_42
                value_1017 = not (value_1016)
                if value_1017:
                    value_1018 = local_t2p_l350_8dda48208b_4
                    if value_1018 is None:
                        raise PortableFault(1, None)
                    value_1019 = value_1018._value if not value_1018._state else value_1018.get()
                    value_1020 = (value_1019._fields[2].get() if value_1019._addressed & (1 << 2) else value_1019._fields[2])
                    if value_1020 is None:
                        raise PortableFault(1, None)
                    value_1021 = value_1020._value if not value_1020._state else value_1020.get()
                    value_1022 = len(value_1021.cells)
                    value_1023 = int(value_1022) & ((1 << 64) - 1)
                    value_1024 = float(value_1023)
                    value_1025 = value_1024 == 0.0
                    if value_1025:
                        value_1026 = -(1.0)
                        return value_1026
                    else:
                        pass
                    value_1027 = local_t2p_l350_8dda48208b_4
                    if value_1027 is None:
                        raise PortableFault(1, None)
                    value_1028 = value_1027._value if not value_1027._state else value_1027.get()
                    value_1029 = (value_1028._fields[2].get() if value_1028._addressed & (1 << 2) else value_1028._fields[2])
                    if value_1029 is None:
                        raise PortableFault(1, None)
                    value_1030 = value_1029._value if not value_1029._state else value_1029.get()
                    value_1031 = local_t2p_l350_8dda48208b_4
                    if value_1031 is None:
                        raise PortableFault(1, None)
                    value_1032 = value_1031._value if not value_1031._state else value_1031.get()
                    value_1033 = (value_1032._fields[2].get() if value_1032._addressed & (1 << 2) else value_1032._fields[2])
                    if value_1033 is None:
                        raise PortableFault(1, None)
                    value_1034 = value_1033._value if not value_1033._state else value_1033.get()
                    value_1035 = len(value_1034.cells)
                    value_1036 = int(value_1035) & ((1 << 64) - 1)
                    value_1037 = float(value_1036)
                    value_1038 = value_1037 - 1.0
                    value_1039 = value_1038
                    if math.isnan(value_1039):
                        value_1039 = 0
                    elif math.isinf(value_1039):
                        value_1039 = ((1 << 64) - 1) if value_1039 > 0 else 0
                    else:
                        value_1039 = int(value_1039)
                    value_1040 = int(value_1039) & ((1 << 64) - 1)
                    if value_1040 < 0 or value_1040 >= len(value_1030.cells):
                        raise PortableFault(1, None)
                    value_1041 = value_1030.cells[value_1040]
                    value_1041 = value_1041._value if not value_1041._state else value_1041.get()
                    local_t2p_l387_4172b1a838_1041 = value_1041
                    value_1043 = local_t2p_l350_8dda48208b_4
                    if value_1043 is None:
                        raise PortableFault(1, None)
                    value_1044 = value_1043._value if not value_1043._state else value_1043.get()
                    value_1045 = (value_1044._fields[2].get() if value_1044._addressed & (1 << 2) else value_1044._fields[2])
                    if value_1045 is None:
                        raise PortableFault(1, None)
                    value_1046 = value_1045._value if not value_1045._state else value_1045.get()
                    value_1047 = local_t2p_l350_8dda48208b_4
                    if value_1047 is None:
                        raise PortableFault(1, None)
                    value_1048 = value_1047._value if not value_1047._state else value_1047.get()
                    value_1049 = (value_1048._fields[2].get() if value_1048._addressed & (1 << 2) else value_1048._fields[2])
                    if value_1049 is None:
                        raise PortableFault(1, None)
                    value_1050 = value_1049._value if not value_1049._state else value_1049.get()
                    value_1051 = len(value_1050.cells)
                    value_1052 = int(value_1051) & ((1 << 64) - 1)
                    value_1053 = float(value_1052)
                    value_1054 = value_1053 - 2.0
                    value_1055 = value_1054
                    if math.isnan(value_1055):
                        value_1055 = 0
                    elif math.isinf(value_1055):
                        value_1055 = ((1 << 64) - 1) if value_1055 > 0 else 0
                    else:
                        value_1055 = int(value_1055)
                    value_1056 = int(value_1055) & ((1 << 64) - 1)
                    if value_1056 < 0 or value_1056 >= len(value_1046.cells):
                        raise PortableFault(1, None)
                    value_1057 = value_1046.cells[value_1056]
                    value_1057 = value_1057._value if not value_1057._state else value_1057.get()
                    local_t2p_l357_942e417ea2_24 = value_1057
                    value_1058 = local_t2p_l350_8dda48208b_4
                    if value_1058 is None:
                        raise PortableFault(1, None)
                    value_1059 = value_1058._value if not value_1058._state else value_1058.get()
                    value_1060 = (value_1059._fields[2].get() if value_1059._addressed & (1 << 2) else value_1059._fields[2])
                    if value_1060 is None:
                        raise PortableFault(1, None)
                    value_1061 = value_1060._value if not value_1060._state else value_1060.get()
                    value_1062 = local_t2p_l350_8dda48208b_4
                    if value_1062 is None:
                        raise PortableFault(1, None)
                    value_1063 = value_1062._value if not value_1062._state else value_1062.get()
                    value_1064 = (value_1063._fields[2].get() if value_1063._addressed & (1 << 2) else value_1063._fields[2])
                    if value_1064 is None:
                        raise PortableFault(1, None)
                    value_1065 = value_1064._value if not value_1064._state else value_1064.get()
                    value_1066 = len(value_1065.cells)
                    value_1067 = int(value_1066) & ((1 << 64) - 1)
                    value_1068 = float(value_1067)
                    value_1069 = value_1068 - 3.0
                    value_1070 = value_1069
                    if math.isnan(value_1070):
                        value_1070 = 0
                    elif math.isinf(value_1070):
                        value_1070 = ((1 << 64) - 1) if value_1070 > 0 else 0
                    else:
                        value_1070 = int(value_1070)
                    value_1071 = int(value_1070) & ((1 << 64) - 1)
                    if value_1071 < 0 or value_1071 >= len(value_1061.cells):
                        raise PortableFault(1, None)
                    value_1072 = value_1061.cells[value_1071]
                    value_1072 = value_1072._value if not value_1072._state else value_1072.get()
                    local_t2p_l356_bd67c8ae33_22 = value_1072
                    value_1073 = local_t2p_l350_8dda48208b_4
                    if value_1073 is None:
                        raise PortableFault(1, None)
                    value_1074 = value_1073._value if not value_1073._state else value_1073.get()
                    value_1075 = (value_1074._fields[2].get() if value_1074._addressed & (1 << 2) else value_1074._fields[2])
                    if value_1075 is None:
                        raise PortableFault(1, None)
                    value_1076 = value_1075._value if not value_1075._state else value_1075.get()
                    value_1077 = len(value_1076.cells)
                    value_1078 = int(value_1077) & ((1 << 64) - 1)
                    value_1079 = value_1078 > 0
                    if value_1079:
                        value_1080 = local_t2p_l350_8dda48208b_4
                        if value_1080 is None:
                            raise PortableFault(1, None)
                        value_1081 = value_1080._value if not value_1080._state else value_1080.get()
                        value_1082 = (value_1081._fields[2].get() if value_1081._addressed & (1 << 2) else value_1081._fields[2])
                        value_1083 = local_t2p_l350_8dda48208b_4
                        if value_1083 is None:
                            raise PortableFault(1, None)
                        value_1084 = value_1083._value if not value_1083._state else value_1083.get()
                        value_1085 = (value_1084._fields[2].get() if value_1084._addressed & (1 << 2) else value_1084._fields[2])
                        if value_1085 is None:
                            raise PortableFault(1, None)
                        value_1086 = value_1085._value if not value_1085._state else value_1085.get()
                        value_1087 = len(value_1086.cells)
                        value_1088 = int(value_1087) & ((1 << 64) - 1)
                        value_1089 = value_1088 - 1
                        value_1090 = int(value_1089) & ((1 << 64) - 1)
                        if value_1082 is None:
                            raise PortableFault(1, None)
                        value_1091 = value_1082._value if not value_1082._state else value_1082.get()
                        if value_1090 < 0 or value_1090 > len(value_1091.cells):
                            raise PortableFault(1, None)
                        for value_1092 in value_1091.cells[value_1090:]:
                            value_1092.clear()
                        del value_1091.cells[value_1090:]
                    else:
                        pass
                    value_1093 = local_t2p_l350_8dda48208b_4
                    if value_1093 is None:
                        raise PortableFault(1, None)
                    value_1094 = value_1093._value if not value_1093._state else value_1093.get()
                    value_1095 = (value_1094._fields[2].get() if value_1094._addressed & (1 << 2) else value_1094._fields[2])
                    if value_1095 is None:
                        raise PortableFault(1, None)
                    value_1096 = value_1095._value if not value_1095._state else value_1095.get()
                    value_1097 = len(value_1096.cells)
                    value_1098 = int(value_1097) & ((1 << 64) - 1)
                    value_1099 = value_1098 > 0
                    if value_1099:
                        value_1100 = local_t2p_l350_8dda48208b_4
                        if value_1100 is None:
                            raise PortableFault(1, None)
                        value_1101 = value_1100._value if not value_1100._state else value_1100.get()
                        value_1102 = (value_1101._fields[2].get() if value_1101._addressed & (1 << 2) else value_1101._fields[2])
                        value_1103 = local_t2p_l350_8dda48208b_4
                        if value_1103 is None:
                            raise PortableFault(1, None)
                        value_1104 = value_1103._value if not value_1103._state else value_1103.get()
                        value_1105 = (value_1104._fields[2].get() if value_1104._addressed & (1 << 2) else value_1104._fields[2])
                        if value_1105 is None:
                            raise PortableFault(1, None)
                        value_1106 = value_1105._value if not value_1105._state else value_1105.get()
                        value_1107 = len(value_1106.cells)
                        value_1108 = int(value_1107) & ((1 << 64) - 1)
                        value_1109 = value_1108 - 1
                        value_1110 = int(value_1109) & ((1 << 64) - 1)
                        if value_1102 is None:
                            raise PortableFault(1, None)
                        value_1111 = value_1102._value if not value_1102._state else value_1102.get()
                        if value_1110 < 0 or value_1110 > len(value_1111.cells):
                            raise PortableFault(1, None)
                        for value_1112 in value_1111.cells[value_1110:]:
                            value_1112.clear()
                        del value_1111.cells[value_1110:]
                    else:
                        pass
                    value_1113 = local_t2p_l350_8dda48208b_4
                    if value_1113 is None:
                        raise PortableFault(1, None)
                    value_1114 = value_1113._value if not value_1113._state else value_1113.get()
                    value_1115 = (value_1114._fields[2].get() if value_1114._addressed & (1 << 2) else value_1114._fields[2])
                    if value_1115 is None:
                        raise PortableFault(1, None)
                    value_1116 = value_1115._value if not value_1115._state else value_1115.get()
                    value_1117 = len(value_1116.cells)
                    value_1118 = int(value_1117) & ((1 << 64) - 1)
                    value_1119 = value_1118 > 0
                    if value_1119:
                        value_1120 = local_t2p_l350_8dda48208b_4
                        if value_1120 is None:
                            raise PortableFault(1, None)
                        value_1121 = value_1120._value if not value_1120._state else value_1120.get()
                        value_1122 = (value_1121._fields[2].get() if value_1121._addressed & (1 << 2) else value_1121._fields[2])
                        value_1123 = local_t2p_l350_8dda48208b_4
                        if value_1123 is None:
                            raise PortableFault(1, None)
                        value_1124 = value_1123._value if not value_1123._state else value_1123.get()
                        value_1125 = (value_1124._fields[2].get() if value_1124._addressed & (1 << 2) else value_1124._fields[2])
                        if value_1125 is None:
                            raise PortableFault(1, None)
                        value_1126 = value_1125._value if not value_1125._state else value_1125.get()
                        value_1127 = len(value_1126.cells)
                        value_1128 = int(value_1127) & ((1 << 64) - 1)
                        value_1129 = value_1128 - 1
                        value_1130 = int(value_1129) & ((1 << 64) - 1)
                        if value_1122 is None:
                            raise PortableFault(1, None)
                        value_1131 = value_1122._value if not value_1122._state else value_1122.get()
                        if value_1130 < 0 or value_1130 > len(value_1131.cells):
                            raise PortableFault(1, None)
                        for value_1132 in value_1131.cells[value_1130:]:
                            value_1132.clear()
                        del value_1131.cells[value_1130:]
                    else:
                        pass
                    while True:
                        value_1133 = local_t2p_l350_8dda48208b_4
                        if value_1133 is None:
                            raise PortableFault(1, None)
                        value_1134 = value_1133._value if not value_1133._state else value_1133.get()
                        value_1135 = (value_1134._fields[3].get() if value_1134._addressed & (1 << 3) else value_1134._fields[3])
                        if value_1135 is None:
                            raise PortableFault(1, None)
                        value_1136 = value_1135._value if not value_1135._state else value_1135.get()
                        value_1137 = len(value_1136.cells)
                        value_1138 = int(value_1137) & ((1 << 64) - 1)
                        value_1139 = float(value_1138)
                        value_1140 = local_t2p_l387_4172b1a838_1041
                        value_1141 = value_1139 > value_1140
                        value_1142 = value_1141
                        if not value_1142:
                            break
                        try:
                            value_1143 = local_t2p_l350_8dda48208b_4
                            if value_1143 is None:
                                raise PortableFault(1, None)
                            value_1144 = value_1143._value if not value_1143._state else value_1143.get()
                            value_1145 = (value_1144._fields[3].get() if value_1144._addressed & (1 << 3) else value_1144._fields[3])
                            if value_1145 is None:
                                raise PortableFault(1, None)
                            value_1146 = value_1145._value if not value_1145._state else value_1145.get()
                            value_1147 = local_t2p_l350_8dda48208b_4
                            if value_1147 is None:
                                raise PortableFault(1, None)
                            value_1148 = value_1147._value if not value_1147._state else value_1147.get()
                            value_1149 = (value_1148._fields[3].get() if value_1148._addressed & (1 << 3) else value_1148._fields[3])
                            if value_1149 is None:
                                raise PortableFault(1, None)
                            value_1150 = value_1149._value if not value_1149._state else value_1149.get()
                            value_1151 = len(value_1150.cells)
                            value_1152 = int(value_1151) & ((1 << 64) - 1)
                            value_1153 = float(value_1152)
                            value_1154 = value_1153 - 1.0
                            value_1155 = value_1154
                            if math.isnan(value_1155):
                                value_1155 = 0
                            elif math.isinf(value_1155):
                                value_1155 = ((1 << 64) - 1) if value_1155 > 0 else 0
                            else:
                                value_1155 = int(value_1155)
                            value_1156 = int(value_1155) & ((1 << 64) - 1)
                            if value_1156 < 0 or value_1156 >= len(value_1146.cells):
                                raise PortableFault(1, None)
                            value_1157 = value_1146.cells[value_1156]
                            value_1157 = value_1157._value if not value_1157._state else value_1157.get()
                            local_t2p_l388_6f31287587_1157 = value_1157
                            value_1159 = local_t2p_l350_8dda48208b_4
                            if value_1159 is None:
                                raise PortableFault(1, None)
                            value_1160 = value_1159._value if not value_1159._state else value_1159.get()
                            value_1161 = (value_1160._fields[3].get() if value_1160._addressed & (1 << 3) else value_1160._fields[3])
                            if value_1161 is None:
                                raise PortableFault(1, None)
                            value_1162 = value_1161._value if not value_1161._state else value_1161.get()
                            value_1163 = local_t2p_l350_8dda48208b_4
                            if value_1163 is None:
                                raise PortableFault(1, None)
                            value_1164 = value_1163._value if not value_1163._state else value_1163.get()
                            value_1165 = (value_1164._fields[3].get() if value_1164._addressed & (1 << 3) else value_1164._fields[3])
                            if value_1165 is None:
                                raise PortableFault(1, None)
                            value_1166 = value_1165._value if not value_1165._state else value_1165.get()
                            value_1167 = len(value_1166.cells)
                            value_1168 = int(value_1167) & ((1 << 64) - 1)
                            value_1169 = float(value_1168)
                            value_1170 = value_1169 - 2.0
                            value_1171 = value_1170
                            if math.isnan(value_1171):
                                value_1171 = 0
                            elif math.isinf(value_1171):
                                value_1171 = ((1 << 64) - 1) if value_1171 > 0 else 0
                            else:
                                value_1171 = int(value_1171)
                            value_1172 = int(value_1171) & ((1 << 64) - 1)
                            if value_1172 < 0 or value_1172 >= len(value_1162.cells):
                                raise PortableFault(1, None)
                            value_1173 = value_1162.cells[value_1172]
                            value_1173 = value_1173._value if not value_1173._state else value_1173.get()
                            local_t2p_l389_3da7494dc8_1173 = value_1173
                            value_1175 = local_t2p_l350_8dda48208b_4
                            if value_1175 is None:
                                raise PortableFault(1, None)
                            value_1176 = value_1175._value if not value_1175._state else value_1175.get()
                            value_1177 = (value_1176._fields[3].get() if value_1176._addressed & (1 << 3) else value_1176._fields[3])
                            if value_1177 is None:
                                raise PortableFault(1, None)
                            value_1178 = value_1177._value if not value_1177._state else value_1177.get()
                            value_1179 = len(value_1178.cells)
                            value_1180 = int(value_1179) & ((1 << 64) - 1)
                            value_1181 = value_1180 > 0
                            if value_1181:
                                value_1182 = local_t2p_l350_8dda48208b_4
                                if value_1182 is None:
                                    raise PortableFault(1, None)
                                value_1183 = value_1182._value if not value_1182._state else value_1182.get()
                                value_1184 = (value_1183._fields[3].get() if value_1183._addressed & (1 << 3) else value_1183._fields[3])
                                value_1185 = local_t2p_l350_8dda48208b_4
                                if value_1185 is None:
                                    raise PortableFault(1, None)
                                value_1186 = value_1185._value if not value_1185._state else value_1185.get()
                                value_1187 = (value_1186._fields[3].get() if value_1186._addressed & (1 << 3) else value_1186._fields[3])
                                if value_1187 is None:
                                    raise PortableFault(1, None)
                                value_1188 = value_1187._value if not value_1187._state else value_1187.get()
                                value_1189 = len(value_1188.cells)
                                value_1190 = int(value_1189) & ((1 << 64) - 1)
                                value_1191 = value_1190 - 1
                                value_1192 = int(value_1191) & ((1 << 64) - 1)
                                if value_1184 is None:
                                    raise PortableFault(1, None)
                                value_1193 = value_1184._value if not value_1184._state else value_1184.get()
                                if value_1192 < 0 or value_1192 > len(value_1193.cells):
                                    raise PortableFault(1, None)
                                for value_1194 in value_1193.cells[value_1192:]:
                                    value_1194.clear()
                                del value_1193.cells[value_1192:]
                            else:
                                pass
                            value_1195 = local_t2p_l350_8dda48208b_4
                            if value_1195 is None:
                                raise PortableFault(1, None)
                            value_1196 = value_1195._value if not value_1195._state else value_1195.get()
                            value_1197 = (value_1196._fields[3].get() if value_1196._addressed & (1 << 3) else value_1196._fields[3])
                            if value_1197 is None:
                                raise PortableFault(1, None)
                            value_1198 = value_1197._value if not value_1197._state else value_1197.get()
                            value_1199 = len(value_1198.cells)
                            value_1200 = int(value_1199) & ((1 << 64) - 1)
                            value_1201 = value_1200 > 0
                            if value_1201:
                                value_1202 = local_t2p_l350_8dda48208b_4
                                if value_1202 is None:
                                    raise PortableFault(1, None)
                                value_1203 = value_1202._value if not value_1202._state else value_1202.get()
                                value_1204 = (value_1203._fields[3].get() if value_1203._addressed & (1 << 3) else value_1203._fields[3])
                                value_1205 = local_t2p_l350_8dda48208b_4
                                if value_1205 is None:
                                    raise PortableFault(1, None)
                                value_1206 = value_1205._value if not value_1205._state else value_1205.get()
                                value_1207 = (value_1206._fields[3].get() if value_1206._addressed & (1 << 3) else value_1206._fields[3])
                                if value_1207 is None:
                                    raise PortableFault(1, None)
                                value_1208 = value_1207._value if not value_1207._state else value_1207.get()
                                value_1209 = len(value_1208.cells)
                                value_1210 = int(value_1209) & ((1 << 64) - 1)
                                value_1211 = value_1210 - 1
                                value_1212 = int(value_1211) & ((1 << 64) - 1)
                                if value_1204 is None:
                                    raise PortableFault(1, None)
                                value_1213 = value_1204._value if not value_1204._state else value_1204.get()
                                if value_1212 < 0 or value_1212 > len(value_1213.cells):
                                    raise PortableFault(1, None)
                                for value_1214 in value_1213.cells[value_1212:]:
                                    value_1214.clear()
                                del value_1213.cells[value_1212:]
                            else:
                                pass
                            value_1215 = local_t2p_l389_3da7494dc8_1173
                            value_1216 = local_t2p_l350_8dda48208b_4
                            if value_1216 is None:
                                raise PortableFault(1, None)
                            value_1217 = value_1216._value if not value_1216._state else value_1216.get()
                            value_1218 = (value_1217._fields[0].get() if value_1217._addressed & (1 << 0) else value_1217._fields[0])
                            if value_1218 is None:
                                raise PortableFault(1, None)
                            value_1219 = value_1218._value if not value_1218._state else value_1218.get()
                            value_1220 = len(value_1219.cells)
                            value_1221 = int(value_1220) & ((1 << 64) - 1)
                            value_1222 = float(value_1221)
                            value_1223 = value_1215 < value_1222
                            if value_1223:
                                value_1224 = None
                                try:
                                    value_1226 = local_t2p_l350_8dda48208b_4
                                    if value_1226 is None:
                                        raise PortableFault(1, None)
                                    value_1227 = value_1226._value if not value_1226._state else value_1226.get()
                                    value_1228 = (value_1227._fields[0].get() if value_1227._addressed & (1 << 0) else value_1227._fields[0])
                                    if value_1228 is None:
                                        raise PortableFault(1, None)
                                    value_1229 = value_1228._value if not value_1228._state else value_1228.get()
                                    value_1225 = value_1229
                                except PortableFault as value_1230:
                                    value_1224 = value_1230
                                    value_1225 = None
                                value_1231 = local_t2p_l389_3da7494dc8_1173
                                value_1232 = value_1231
                                if math.isnan(value_1232):
                                    value_1232 = 0
                                elif math.isinf(value_1232):
                                    value_1232 = ((1 << 64) - 1) if value_1232 > 0 else 0
                                else:
                                    value_1232 = int(value_1232)
                                value_1233 = int(value_1232) & ((1 << 64) - 1)
                                value_1234 = local_t2p_l388_6f31287587_1157
                                if value_1224 is not None:
                                    raise value_1224
                                if value_1233 < 0 or value_1233 >= len(value_1225.cells):
                                    raise PortableFault(1, None)
                                value_1225.cells[value_1233].value = value_1234
                            else:
                                value_1235 = None
                                try:
                                    value_1237 = local_t2p_l350_8dda48208b_4
                                    if value_1237 is None:
                                        raise PortableFault(1, None)
                                    value_1238 = value_1237._value if not value_1237._state else value_1237.get()
                                    value_1239 = (value_1238._fields[1].get() if value_1238._addressed & (1 << 1) else value_1238._fields[1])
                                    if value_1239 is None:
                                        raise PortableFault(1, None)
                                    value_1240 = value_1239._value if not value_1239._state else value_1239.get()
                                    value_1236 = value_1240
                                except PortableFault as value_1241:
                                    value_1235 = value_1241
                                    value_1236 = None
                                value_1242 = local_t2p_l389_3da7494dc8_1173
                                value_1243 = local_t2p_l350_8dda48208b_4
                                if value_1243 is None:
                                    raise PortableFault(1, None)
                                value_1244 = value_1243._value if not value_1243._state else value_1243.get()
                                value_1245 = (value_1244._fields[0].get() if value_1244._addressed & (1 << 0) else value_1244._fields[0])
                                if value_1245 is None:
                                    raise PortableFault(1, None)
                                value_1246 = value_1245._value if not value_1245._state else value_1245.get()
                                value_1247 = len(value_1246.cells)
                                value_1248 = int(value_1247) & ((1 << 64) - 1)
                                value_1249 = float(value_1248)
                                value_1250 = value_1242 - value_1249
                                value_1251 = value_1250
                                if math.isnan(value_1251):
                                    value_1251 = 0
                                elif math.isinf(value_1251):
                                    value_1251 = ((1 << 64) - 1) if value_1251 > 0 else 0
                                else:
                                    value_1251 = int(value_1251)
                                value_1252 = int(value_1251) & ((1 << 64) - 1)
                                value_1253 = local_t2p_l388_6f31287587_1157
                                if value_1235 is not None:
                                    raise value_1235
                                if value_1252 < 0 or value_1252 >= len(value_1236.cells):
                                    raise PortableFault(1, None)
                                value_1236.cells[value_1252].value = value_1253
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

_linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4 = False
def fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4(state, local_t2p_l492_e3178678e3_0, local_t2p_l493_fa8f39ed4f_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4"
    if not _by_value:
        local_t2p_l492_e3178678e3_0 = local_t2p_l492_e3178678e3_0._value if not local_t2p_l492_e3178678e3_0._state else local_t2p_l492_e3178678e3_0.get()
        local_t2p_l493_fa8f39ed4f_1 = local_t2p_l493_fa8f39ed4f_1._value if not local_t2p_l493_fa8f39ed4f_1._state else local_t2p_l493_fa8f39ed4f_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4, unit_51fda80c043a, unit_978244ecfe9e, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4 = True
    try:
        value_3 = local_t2p_l492_e3178678e3_0
        value_4 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, value_3, "exec", True)
        value_5 = local_t2p_l492_e3178678e3_0
        value_6 = local_t2p_l493_fa8f39ed4f_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_7, True)
        value_9 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_execString_50040____f669c23148(state, value_5, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6 = False
def fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6(state, local_t2p_l567_87123bd059_0, local_t2p_l568_4d938ee070_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6"
    if not _by_value:
        local_t2p_l567_87123bd059_0 = local_t2p_l567_87123bd059_0._value if not local_t2p_l567_87123bd059_0._state else local_t2p_l567_87123bd059_0.get()
        local_t2p_l568_4d938ee070_1 = local_t2p_l568_4d938ee070_1._value if not local_t2p_l568_4d938ee070_1._state else local_t2p_l568_4d938ee070_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_ea7d341df42a, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_599_45a1fc17e6 = True
    try:
        value_3 = local_t2p_l568_4d938ee070_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l568_4d938ee070_1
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
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_9, True)
        local_t2p_l569_e4066fede4_16 = value_16
        value_18 = local_t2p_l568_4d938ee070_1
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = len(value_19.cells)
        value_21 = int(value_20) & ((1 << 64) - 1)
        value_22 = float(value_21)
        value_23 = value_22 > 1.0
        if value_23:
            value_25 = local_t2p_l568_4d938ee070_1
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
        local_t2p_l570_031a6232cd_30 = value_24
        value_32 = local_t2p_l570_031a6232cd_30
        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_32, True)
        local_t2p_l571_1d9b267f7c_33 = value_33
        value_35 = _Vector([], 0)
        local_t2p_l572_9c6a68fa26_35 = _Cell(value_35)
        value_37 = local_t2p_l572_9c6a68fa26_35
        value_38 = value_37
        local_t2p_l573_faea95a5e7_38 = _Cell(value_38)
        value_40 = local_t2p_l571_1d9b267f7c_33
        value_41 = not (value_40)
        if value_41:
            value_42 = local_t2p_l570_031a6232cd_30
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_42, True)
            value_44 = value_43.encode('utf-16-le')
            def value_45(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_46 = value_45(value_44)
            local_t2p_l574_0796ad2be3_46 = _Cell(value_46)
            value_48 = local_t2p_l574_0796ad2be3_46
            value_49 = value_48
            local_t2p_l573_faea95a5e7_38._value = value_49
            local_t2p_l573_faea95a5e7_38._state = 0
        else:
            pass
        value_50 = local_t2p_l567_87123bd059_0
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "global", True)
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
        local_t2p_l575_47f4bb310b_52 = value_52
        value_54 = local_t2p_l575_47f4bb310b_52
        value_55 = value_54
        if value_54:
            value_56 = local_t2p_l567_87123bd059_0
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "unicode", True)
            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
            value_59 = value_58
            if not value_58:
                value_60 = local_t2p_l567_87123bd059_0
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "unicodeSets", True)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
                value_59 = value_62
            value_55 = value_59
        local_t2p_l576_40d0b7954d_62 = value_55
        value_64 = local_t2p_l569_e4066fede4_16
        value_65 = value_64.encode('utf-16-le')
        def value_66(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_67 = value_66(value_65)
        local_t2p_l577_ad277bd12b_67 = _Cell(value_67)
        value_69 = local_t2p_l577_ad277bd12b_67
        value_70 = value_69
        local_t2p_l578_3cf192e1e4_70 = value_70
        value_72 = local_t2p_l575_47f4bb310b_52
        if value_72:
            value_73 = local_t2p_l567_87123bd059_0
            value_74 = 0.0
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
            value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_73, "lastIndex", value_75, True)
        else:
            pass
        value_77 = _Vector([], 0)
        local_t2p_l579_5663c96628_77 = _Cell(value_77)
        value_79 = local_t2p_l579_5663c96628_77
        value_80 = value_79
        local_t2p_l580_2e3b90f1e5_80 = value_80
        while True:
            value_82 = True
            if not value_82:
                break
            try:
                value_83 = local_t2p_l567_87123bd059_0
                value_84 = local_t2p_l569_e4066fede4_16
                value_85 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_83, value_84, True)
                local_t2p_l581_a21ccbd132_85 = value_85
                value_87 = local_t2p_l581_a21ccbd132_85
                value_88 = value_87.tag
                value_89 = value_88 == 1
                if value_89:
                    raise _Break()
                else:
                    pass
                value_90 = local_t2p_l580_2e3b90f1e5_80
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = local_t2p_l581_a21ccbd132_85
                value_93 = value_91.capacity
                try:
                    value_91.cells.append(_Cell(value_92))
                    value_94 = len(value_91.cells)
                    value_91.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                    if value_91.capacity != value_93:
                        value_91.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_95 = local_t2p_l575_47f4bb310b_52
                value_96 = not (value_95)
                if value_96:
                    raise _Break()
                else:
                    pass
                value_97 = local_t2p_l581_a21ccbd132_85
                value_98 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_97, True)
                value_99 = value_98 == ""
                if value_99:
                    value_100 = local_t2p_l567_87123bd059_0
                    value_101 = local_t2p_l578_3cf192e1e4_70
                    value_102 = local_t2p_l567_87123bd059_0
                    value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "lastIndex", True)
                    value_104 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_103, True)
                    value_105 = local_t2p_l576_40d0b7954d_62
                    value_106 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_101, value_104, value_105, True)
                    value_107 = value_106
                    value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_107,))
                    value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_100, "lastIndex", value_108, True)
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
        value_110 = _Vector([], 0)
        local_t2p_l582_9d7e92cd4c_110 = _Cell(value_110)
        value_112 = local_t2p_l582_9d7e92cd4c_110
        value_113 = value_112
        local_t2p_l583_86a49d153c_113 = value_113
        local_t2p_l584_57f02854f9_114 = 0.0
        local_t2p_l585_ac66cdd81c_115 = 0.0
        while True:
            value_117 = local_t2p_l585_ac66cdd81c_115
            value_118 = local_t2p_l580_2e3b90f1e5_80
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
                value_125 = local_t2p_l580_2e3b90f1e5_80
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125._value if not value_125._state else value_125.get()
                value_127 = local_t2p_l585_ac66cdd81c_115
                value_128 = value_127
                if math.isnan(value_128):
                    value_128 = 0
                elif math.isinf(value_128):
                    value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                else:
                    value_128 = int(value_128)
                value_129 = int(value_128) & ((1 << 64) - 1)
                if value_129 < 0 or value_129 >= len(value_126.cells):
                    raise PortableFault(1, None)
                value_130 = value_126.cells[value_129]
                value_130 = value_130._value if not value_130._state else value_130.get()
                local_t2p_l586_d888c7611e_130 = value_130
                value_132 = local_t2p_l586_d888c7611e_130
                value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_132, "length", True)
                value_134 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_133, True)
                local_t2p_l587_ef53ba7415_134 = value_134
                value_136 = local_t2p_l586_d888c7611e_130
                value_137 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_136, True)
                value_138 = value_137.encode('utf-16-le')
                def value_139(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_140 = value_139(value_138)
                local_t2p_l588_bc059e6636_140 = _Cell(value_140)
                value_142 = local_t2p_l588_bc059e6636_140
                value_143 = value_142
                local_t2p_l589_4a5b73129b_143 = value_143
                value_145 = local_t2p_l586_d888c7611e_130
                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, "index", True)
                value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_146, True)
                local_t2p_l590_c8a82b8591_147 = value_147
                value_149 = local_t2p_l590_c8a82b8591_147
                value_150 = value_149 < 0.0
                if value_150:
                    local_t2p_l590_c8a82b8591_147 = 0.0
                else:
                    pass
                value_151 = local_t2p_l590_c8a82b8591_147
                value_152 = local_t2p_l578_3cf192e1e4_70
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = len(value_153.cells)
                value_155 = int(value_154) & ((1 << 64) - 1)
                value_156 = float(value_155)
                value_157 = value_151 > value_156
                if value_157:
                    value_158 = local_t2p_l578_3cf192e1e4_70
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158._value if not value_158._state else value_158.get()
                    value_160 = len(value_159.cells)
                    value_161 = int(value_160) & ((1 << 64) - 1)
                    value_162 = float(value_161)
                    local_t2p_l590_c8a82b8591_147 = value_162
                else:
                    pass
                value_163 = _Vector([], 0)
                local_t2p_l591_f4ccb114d8_163 = _Cell(value_163)
                value_165 = local_t2p_l591_f4ccb114d8_163
                value_166 = value_165
                local_t2p_l592_8741627745_166 = value_166
                local_t2p_l593_49880a0aff_167 = 1.0
                while True:
                    value_169 = local_t2p_l593_49880a0aff_167
                    value_170 = local_t2p_l587_ef53ba7415_134
                    value_171 = value_169 < value_170
                    value_172 = value_171
                    if not value_172:
                        break
                    try:
                        value_173 = local_t2p_l586_d888c7611e_130
                        value_174 = local_t2p_l593_49880a0aff_167
                        local_t2p_l594_2eb9e74e20_174 = value_174
                        value_176 = local_t2p_l594_2eb9e74e20_174
                        value_177 = value_176 == 0.0
                        if value_177:
                            value_178 = "0"
                        else:
                            value_179 = local_t2p_l594_2eb9e74e20_174
                            value_180 = _t2p_float_text(value_179, 64, "Decimal")
                            value_178 = value_180
                        value_181 = value_178
                        value_182 = value_181 + ""
                        value_183 = "" + value_182
                        value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, value_183, True)
                        local_t2p_l595_702cd2a90c_184 = value_184
                        value_186 = local_t2p_l592_8741627745_166
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_187 = value_186._value if not value_186._state else value_186.get()
                        value_188 = local_t2p_l595_702cd2a90c_184
                        value_189 = value_188.tag
                        value_190 = value_189 == 0
                        if value_190:
                            value_192 = local_t2p_l595_702cd2a90c_184
                            value_191 = value_192
                        else:
                            value_193 = local_t2p_l595_702cd2a90c_184
                            value_194 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_193, True)
                            value_195 = value_194
                            value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                            value_191 = value_196
                        value_197 = value_187.capacity
                        try:
                            value_187.cells.append(_Cell(value_191))
                            value_198 = len(value_187.cells)
                            value_187.capacity = value_197 if value_198 <= value_197 else max(value_198, max(1, value_197 * 2))
                            if value_187.capacity != value_197:
                                value_187.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_199 = local_t2p_l593_49880a0aff_167
                        value_200 = value_199 + 1.0
                        local_t2p_l593_49880a0aff_167 = value_200
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_201 = local_t2p_l586_d888c7611e_130
                value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_201, "groups", True)
                local_t2p_l596_a29b823e1a_202 = value_202
                value_204 = _Vector([], 0)
                local_t2p_l597_1c17ea01e4_204 = _Cell(value_204)
                value_206 = local_t2p_l597_1c17ea01e4_204
                value_207 = value_206
                local_t2p_l598_9c43c683aa_207 = value_207
                value_209 = local_t2p_l571_1d9b267f7c_33
                if value_209:
                    value_210 = local_t2p_l589_4a5b73129b_143
                    if value_210 is None:
                        raise PortableFault(1, None)
                    value_211 = value_210._value if not value_210._state else value_210.get()
                    value_212 = 0.0
                    if math.isnan(value_212):
                        value_212 = 0
                    elif math.isinf(value_212):
                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                    else:
                        value_212 = int(value_212)
                    value_213 = int(value_212) & ((1 << 64) - 1)
                    value_214 = local_t2p_l589_4a5b73129b_143
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214._value if not value_214._state else value_214.get()
                    value_216 = len(value_215.cells)
                    value_217 = int(value_216) & ((1 << 64) - 1)
                    value_218 = float(value_217)
                    value_219 = value_218
                    if math.isnan(value_219):
                        value_219 = 0
                    elif math.isinf(value_219):
                        value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                    else:
                        value_219 = int(value_219)
                    value_220 = int(value_219) & ((1 << 64) - 1)
                    if value_213 < 0 or value_220 < value_213 or value_220 > len(value_211.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_221 = bytearray()
                    for value_222 in range(value_213, value_220):
                        value_223 = value_211.cells[value_222]
                        value_223 = value_223._value if not value_223._state else value_223.get()
                        if not (0 <= value_223 <= 65535) or int(value_223) != value_223:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_224 = int(value_223)
                        value_221.append(value_224 & 255)
                        value_221.append(value_224 >> 8)
                    try:
                        value_225 = value_221.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_226 = value_225
                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                    value_228 = _Cell(value_227)
                    value_229 = _Vector([value_228], 1)
                    local_t2p_l599_5709d435a3_229 = _Cell(value_229)
                    value_231 = local_t2p_l599_5709d435a3_229
                    value_232 = value_231
                    local_t2p_l600_fe6a3b0fe8_232 = value_232
                    local_t2p_l601_17bd24895f_233 = 0.0
                    while True:
                        value_235 = local_t2p_l601_17bd24895f_233
                        value_236 = local_t2p_l592_8741627745_166
                        if value_236 is None:
                            raise PortableFault(1, None)
                        value_237 = value_236._value if not value_236._state else value_236.get()
                        value_238 = len(value_237.cells)
                        value_239 = int(value_238) & ((1 << 64) - 1)
                        value_240 = float(value_239)
                        value_241 = value_235 < value_240
                        value_242 = value_241
                        if not value_242:
                            break
                        try:
                            value_243 = local_t2p_l600_fe6a3b0fe8_232
                            if value_243 is None:
                                raise PortableFault(1, None)
                            value_244 = value_243._value if not value_243._state else value_243.get()
                            value_245 = local_t2p_l592_8741627745_166
                            if value_245 is None:
                                raise PortableFault(1, None)
                            value_246 = value_245._value if not value_245._state else value_245.get()
                            value_247 = local_t2p_l601_17bd24895f_233
                            value_248 = value_247
                            if math.isnan(value_248):
                                value_248 = 0
                            elif math.isinf(value_248):
                                value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                            else:
                                value_248 = int(value_248)
                            value_249 = int(value_248) & ((1 << 64) - 1)
                            if value_249 < 0 or value_249 >= len(value_246.cells):
                                raise PortableFault(1, None)
                            value_250 = value_246.cells[value_249]
                            value_250 = value_250._value if not value_250._state else value_250.get()
                            value_251 = value_244.capacity
                            try:
                                value_244.cells.append(_Cell(value_250))
                                value_252 = len(value_244.cells)
                                value_244.capacity = value_251 if value_252 <= value_251 else max(value_252, max(1, value_251 * 2))
                                if value_244.capacity != value_251:
                                    value_244.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_253 = local_t2p_l601_17bd24895f_233
                            value_254 = value_253 + 1.0
                            local_t2p_l601_17bd24895f_233 = value_254
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_255 = local_t2p_l600_fe6a3b0fe8_232
                    if value_255 is None:
                        raise PortableFault(1, None)
                    value_256 = value_255._value if not value_255._state else value_255.get()
                    value_257 = local_t2p_l590_c8a82b8591_147
                    value_258 = value_257
                    value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_258,))
                    value_260 = value_256.capacity
                    try:
                        value_256.cells.append(_Cell(value_259))
                        value_261 = len(value_256.cells)
                        value_256.capacity = value_260 if value_261 <= value_260 else max(value_261, max(1, value_260 * 2))
                        if value_256.capacity != value_260:
                            value_256.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_262 = local_t2p_l600_fe6a3b0fe8_232
                    if value_262 is None:
                        raise PortableFault(1, None)
                    value_263 = value_262._value if not value_262._state else value_262.get()
                    value_264 = local_t2p_l569_e4066fede4_16
                    value_265 = value_264
                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                    value_267 = value_263.capacity
                    try:
                        value_263.cells.append(_Cell(value_266))
                        value_268 = len(value_263.cells)
                        value_263.capacity = value_267 if value_268 <= value_267 else max(value_268, max(1, value_267 * 2))
                        if value_263.capacity != value_267:
                            value_263.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_269 = local_t2p_l596_a29b823e1a_202
                    value_270 = value_269.tag
                    value_271 = value_270 != 0
                    if value_271:
                        value_272 = local_t2p_l600_fe6a3b0fe8_232
                        if value_272 is None:
                            raise PortableFault(1, None)
                        value_273 = value_272._value if not value_272._state else value_272.get()
                        value_274 = local_t2p_l596_a29b823e1a_202
                        value_275 = value_273.capacity
                        try:
                            value_273.cells.append(_Cell(value_274))
                            value_276 = len(value_273.cells)
                            value_273.capacity = value_275 if value_276 <= value_275 else max(value_276, max(1, value_275 * 2))
                            if value_273.capacity != value_275:
                                value_273.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                    value_277 = local_t2p_l598_9c43c683aa_207
                    value_278 = local_t2p_l570_031a6232cd_30
                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_280 = local_t2p_l600_fe6a3b0fe8_232
                    value_281 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_278, value_279, value_280, True)
                    value_282 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_281, True)
                    value_283 = value_282.encode('utf-16-le')
                    def value_284(raw):
                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                    value_285 = value_284(value_283)
                    local_t2p_l602_35ad8f350d_285 = _Cell(value_285)
                    value_287 = local_t2p_l602_35ad8f350d_285
                    value_288 = value_287
                    value_289 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_277, value_288, True)
                else:
                    value_290 = local_t2p_l596_a29b823e1a_202
                    value_291 = value_290.tag
                    value_292 = value_291 == 1
                    if value_292:
                        value_293 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert undefined or null to object", True)
                    else:
                        pass
                    value_294 = local_t2p_l589_4a5b73129b_143
                    value_295 = local_t2p_l578_3cf192e1e4_70
                    value_296 = local_t2p_l590_c8a82b8591_147
                    value_297 = local_t2p_l592_8741627745_166
                    value_298 = local_t2p_l596_a29b823e1a_202
                    value_299 = local_t2p_l573_faea95a5e7_38._value if not local_t2p_l573_faea95a5e7_38._state else local_t2p_l573_faea95a5e7_38.get()
                    value_300 = local_t2p_l598_9c43c683aa_207
                    value_301 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_substitute_58168____faffd6efa2(state, value_294, value_295, value_296, value_297, value_298, value_299, value_300, True)
                value_302 = local_t2p_l590_c8a82b8591_147
                value_303 = local_t2p_l584_57f02854f9_114
                value_304 = value_302 >= value_303
                if value_304:
                    value_305 = local_t2p_l584_57f02854f9_114
                    local_t2p_l603_659002e41b_305 = value_305
                    while True:
                        value_307 = local_t2p_l603_659002e41b_305
                        value_308 = local_t2p_l590_c8a82b8591_147
                        value_309 = value_307 < value_308
                        value_310 = value_309
                        if not value_310:
                            break
                        try:
                            value_311 = local_t2p_l583_86a49d153c_113
                            if value_311 is None:
                                raise PortableFault(1, None)
                            value_312 = value_311._value if not value_311._state else value_311.get()
                            value_313 = local_t2p_l578_3cf192e1e4_70
                            if value_313 is None:
                                raise PortableFault(1, None)
                            value_314 = value_313._value if not value_313._state else value_313.get()
                            value_315 = local_t2p_l603_659002e41b_305
                            value_316 = value_315
                            if math.isnan(value_316):
                                value_316 = 0
                            elif math.isinf(value_316):
                                value_316 = ((1 << 64) - 1) if value_316 > 0 else 0
                            else:
                                value_316 = int(value_316)
                            value_317 = int(value_316) & ((1 << 64) - 1)
                            if value_317 < 0 or value_317 >= len(value_314.cells):
                                raise PortableFault(1, None)
                            value_318 = value_314.cells[value_317]
                            value_318 = value_318._value if not value_318._state else value_318.get()
                            value_319 = value_312.capacity
                            try:
                                value_312.cells.append(_Cell(value_318))
                                value_320 = len(value_312.cells)
                                value_312.capacity = value_319 if value_320 <= value_319 else max(value_320, max(1, value_319 * 2))
                                if value_312.capacity != value_319:
                                    value_312.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_321 = local_t2p_l603_659002e41b_305
                            value_322 = value_321 + 1.0
                            local_t2p_l603_659002e41b_305 = value_322
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_323 = local_t2p_l583_86a49d153c_113
                    value_324 = local_t2p_l598_9c43c683aa_207
                    value_325 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_323, value_324, True)
                    value_326 = local_t2p_l590_c8a82b8591_147
                    value_327 = local_t2p_l589_4a5b73129b_143
                    if value_327 is None:
                        raise PortableFault(1, None)
                    value_328 = value_327._value if not value_327._state else value_327.get()
                    value_329 = len(value_328.cells)
                    value_330 = int(value_329) & ((1 << 64) - 1)
                    value_331 = float(value_330)
                    value_332 = value_326 + value_331
                    local_t2p_l584_57f02854f9_114 = value_332
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_333 = local_t2p_l585_ac66cdd81c_115
                value_334 = value_333 + 1.0
                local_t2p_l585_ac66cdd81c_115 = value_334
            except _Continue:
                continue
            except _Break:
                break
        value_335 = local_t2p_l584_57f02854f9_114
        local_t2p_l604_5c73495b6a_335 = value_335
        while True:
            value_337 = local_t2p_l604_5c73495b6a_335
            value_338 = local_t2p_l578_3cf192e1e4_70
            if value_338 is None:
                raise PortableFault(1, None)
            value_339 = value_338._value if not value_338._state else value_338.get()
            value_340 = len(value_339.cells)
            value_341 = int(value_340) & ((1 << 64) - 1)
            value_342 = float(value_341)
            value_343 = value_337 < value_342
            value_344 = value_343
            if not value_344:
                break
            try:
                value_345 = local_t2p_l583_86a49d153c_113
                if value_345 is None:
                    raise PortableFault(1, None)
                value_346 = value_345._value if not value_345._state else value_345.get()
                value_347 = local_t2p_l578_3cf192e1e4_70
                if value_347 is None:
                    raise PortableFault(1, None)
                value_348 = value_347._value if not value_347._state else value_347.get()
                value_349 = local_t2p_l604_5c73495b6a_335
                value_350 = value_349
                if math.isnan(value_350):
                    value_350 = 0
                elif math.isinf(value_350):
                    value_350 = ((1 << 64) - 1) if value_350 > 0 else 0
                else:
                    value_350 = int(value_350)
                value_351 = int(value_350) & ((1 << 64) - 1)
                if value_351 < 0 or value_351 >= len(value_348.cells):
                    raise PortableFault(1, None)
                value_352 = value_348.cells[value_351]
                value_352 = value_352._value if not value_352._state else value_352.get()
                value_353 = value_346.capacity
                try:
                    value_346.cells.append(_Cell(value_352))
                    value_354 = len(value_346.cells)
                    value_346.capacity = value_353 if value_354 <= value_353 else max(value_354, max(1, value_353 * 2))
                    if value_346.capacity != value_353:
                        value_346.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_355 = local_t2p_l604_5c73495b6a_335
                value_356 = value_355 + 1.0
                local_t2p_l604_5c73495b6a_335 = value_356
            except _Continue:
                continue
            except _Break:
                break
        value_357 = local_t2p_l583_86a49d153c_113
        if value_357 is None:
            raise PortableFault(1, None)
        value_358 = value_357._value if not value_357._state else value_357.get()
        value_359 = 0.0
        if math.isnan(value_359):
            value_359 = 0
        elif math.isinf(value_359):
            value_359 = ((1 << 64) - 1) if value_359 > 0 else 0
        else:
            value_359 = int(value_359)
        value_360 = int(value_359) & ((1 << 64) - 1)
        value_361 = local_t2p_l583_86a49d153c_113
        if value_361 is None:
            raise PortableFault(1, None)
        value_362 = value_361._value if not value_361._state else value_361.get()
        value_363 = len(value_362.cells)
        value_364 = int(value_363) & ((1 << 64) - 1)
        value_365 = float(value_364)
        value_366 = value_365
        if math.isnan(value_366):
            value_366 = 0
        elif math.isinf(value_366):
            value_366 = ((1 << 64) - 1) if value_366 > 0 else 0
        else:
            value_366 = int(value_366)
        value_367 = int(value_366) & ((1 << 64) - 1)
        if value_360 < 0 or value_367 < value_360 or value_367 > len(value_358.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_368 = bytearray()
        for value_369 in range(value_360, value_367):
            value_370 = value_358.cells[value_369]
            value_370 = value_370._value if not value_370._state else value_370.get()
            if not (0 <= value_370 <= 65535) or int(value_370) != value_370:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_371 = int(value_370)
            value_368.append(value_371 & 255)
            value_368.append(value_371 >> 8)
        try:
            value_372 = value_368.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_373 = value_372
        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
        return value_374
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7 = False
def fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7(state, local_t2p_l646_9f9576e58c_0, local_t2p_l647_f7fab69391_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7"
    if not _by_value:
        local_t2p_l647_f7fab69391_1 = local_t2p_l647_f7fab69391_1._value if not local_t2p_l647_f7fab69391_1._state else local_t2p_l647_f7fab69391_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7, unit_5229676a188f, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpCall_66934____76edbed6d7 = True
    try:
        value_3 = local_t2p_l647_f7fab69391_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l647_f7fab69391_1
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
        local_t2p_l648_ad779565a6_15 = value_9
        value_17 = local_t2p_l648_ad779565a6_15
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_17, True)
        local_t2p_l649_05842a0753_18 = value_18
        value_20 = local_t2p_l649_05842a0753_18
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l647_f7fab69391_1
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_26 < 2.0
            value_28 = value_27
            if not value_27:
                value_29 = local_t2p_l647_f7fab69391_1
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = 1.0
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
                value_34 = value_33.tag
                value_35 = value_34 == 0
                value_28 = value_35
            value_21 = value_28
        if value_21:
            value_36 = local_t2p_l648_ad779565a6_15
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "constructor", True)
            value_38 = unit_5229676a188f.fn_t2p_rt_regexp_ts_jsRegExpGlobal_67642____90341e3bbe(state)
            value_39 = _storage._equal_e18b50ad06c684(value_37, value_38)
            if value_39:
                value_40 = local_t2p_l648_ad779565a6_15
                return value_40
            else:
                pass
        else:
            pass
        value_41 = local_t2p_l647_f7fab69391_1
        value_42 = local_t2p_l649_05842a0753_18
        value_43 = unit_efc399a19347.fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb(state, value_41, value_42, True)
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825 = False
def fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68301_done___in_09f66b5825 = True
    try:
        value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_68301____43f57e98f9(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00 = False
def fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69802_done___in_c5e9bc5b00 = True
    try:
        value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_69802____af5c92ac56(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
