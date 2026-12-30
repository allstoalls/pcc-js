# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_term_8480____a464733cdf = False
def fn_t2p_rt_regexp_ts_term_8480____a464733cdf(state, local_t2p_l61_2f58a2b6a6_0):
    "Generated function: fn_t2p_rt_regexp_ts_term_8480____a464733cdf"
    global _linked_fn_t2p_rt_regexp_ts_term_8480____a464733cdf, unit_4f482208d373, unit_5229676a188f, unit_74a9ef478e7d, unit_851cbb19034b, unit_881de94e997a, unit_db2dacd70e19, unit_e9a86ac3d944, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_term_8480____a464733cdf:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_term_8480____a464733cdf = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l61_2f58a2b6a6_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_3)
                local_t2p_l62_b3013a9588_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l61_2f58a2b6a6_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l61_2f58a2b6a6_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[7].get() if value_12._addressed & (1 << 7) else value_12._fields[7])
                value_14 = value_13 + 1.0
                if value_6 is not None:
                    raise value_6
                value_7._cell(12).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l62_b3013a9588_4
                value_16 = value_15 == 94.0
                if value_16:
                    try:
                        value_17 = None
                        try:
                            value_19 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_18 = value_20
                        except PortableFault as value_21:
                            value_17 = value_21
                            value_18 = None
                        value_22 = local_t2p_l61_2f58a2b6a6_0.get()
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                        value_25 = value_24 + 1.0
                        if value_17 is not None:
                            raise value_17
                        value_18._cell(1).value = value_25
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = _Cell(7.0)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l61_2f58a2b6a6_0.get()
                                _stmt_stack[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[6].get() if value_28._addressed & (1 << 6) else value_28._fields[6])
                                if value_29:
                                    value_30 = 1.0
                                else:
                                    value_30 = 0.0
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _roots.keep(_Vector([value_26, value_31], 2))
                                local_t2p_l63_db453540ac_32 = _roots.bind(_Cell(value_32))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l63_db453540ac_32)
                            value_35 = value_34
                        _roots.operands[0].append(value_35)
                        return value_35
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l62_b3013a9588_4
                value_37 = value_36 == 36.0
                if value_37:
                    try:
                        value_38 = None
                        try:
                            value_40 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_39 = value_41
                        except PortableFault as value_42:
                            value_38 = value_42
                            value_39 = None
                        value_43 = local_t2p_l61_2f58a2b6a6_0.get()
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                        value_46 = value_45 + 1.0
                        if value_38 is not None:
                            raise value_38
                        value_39._cell(1).value = value_46
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = _Cell(8.0)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l61_2f58a2b6a6_0.get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                                if value_50:
                                    value_51 = 1.0
                                else:
                                    value_51 = 0.0
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _roots.keep(_Vector([value_47, value_52], 2))
                                local_t2p_l64_adcd6ff785_53 = _roots.bind(_Cell(value_53))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l64_adcd6ff785_53)
                            value_56 = value_55
                        _roots.operands[0].append(value_56)
                        return value_56
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l62_b3013a9588_4
                value_58 = value_57 == 92.0
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(1.0)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_61, value_62)
                    value_64 = value_63 == 98.0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l61_2f58a2b6a6_0.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(1.0)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_67, value_68)
                        value_70 = value_69 == 66.0
                        value_65 = value_70
                    value_59 = value_65
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l61_2f58a2b6a6_0.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(1.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_72, value_73)
                        value_75 = value_74 == 66.0
                        local_t2p_l65_f9c133897b_75 = value_75
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_77 = None
                        try:
                            value_79 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            value_78 = value_80
                        except PortableFault as value_81:
                            value_77 = value_81
                            value_78 = None
                        value_82 = local_t2p_l61_2f58a2b6a6_0.get()
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82.get()
                        value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                        value_85 = value_84 + 2.0
                        if value_77 is not None:
                            raise value_77
                        value_78._cell(1).value = value_85
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_86 = _Cell(9.0)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l65_f9c133897b_75
                                if value_87:
                                    value_88 = 1.0
                                else:
                                    value_88 = 0.0
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l61_2f58a2b6a6_0.get()
                                _stmt_stack[-1].append(value_90)
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = (value_91._fields[4].get() if value_91._addressed & (1 << 4) else value_91._fields[4])
                                value_93 = value_92
                                if value_92:
                                    value_94 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_94)
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                    value_93 = value_96
                                if value_93:
                                    value_97 = 1.0
                                else:
                                    value_97 = 0.0
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _roots.keep(_Vector([value_86, value_89, value_98], 3))
                                local_t2p_l66_5e235f308e_99 = _roots.bind(_Cell(value_99))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = _roots.keep(local_t2p_l66_5e235f308e_99)
                            value_102 = value_101
                        _roots.operands[0].append(value_102)
                        return value_102
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l62_b3013a9588_4
                value_104 = value_103 == 40.0
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = _Cell(1.0)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_107, value_108)
                    value_110 = value_109 == 63.0
                    value_105 = value_110
                value_111 = value_105
                if value_105:
                    value_112 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_112)
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = _Cell(2.0)
                    _stmt_stack[-1].append(value_114)
                    value_115 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_113, value_114)
                    value_116 = value_115 == 61.0
                    value_117 = value_116
                    if not value_116:
                        value_118 = local_t2p_l61_2f58a2b6a6_0.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(2.0)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_119, value_120)
                        value_122 = value_121 == 33.0
                        value_117 = value_122
                    value_111 = value_117
                if value_111:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_123 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(2.0)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_124, value_125)
                            value_127 = value_126 == 33.0
                            local_t2p_l67_c324e1f797_127 = value_127
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_129 = None
                            try:
                                value_131 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                value_130 = value_132
                            except PortableFault as value_133:
                                value_129 = value_133
                                value_130 = None
                            value_134 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            value_136 = (value_135._fields[1].get() if value_135._addressed & (1 << 1) else value_135._fields[1])
                            value_137 = value_136 + 3.0
                            if value_129 is not None:
                                raise value_129
                            value_130._cell(1).value = value_137
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_138 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            value_140 = (value_139._fields[7].get() if value_139._addressed & (1 << 7) else value_139._fields[7])
                            value_141 = value_140 + 1.0
                            local_t2p_l68_7c1e8a52bd_141 = value_141
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_143 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_144 = value_143.get()
                            value_145 = (value_144._fields[14].get() if value_144._addressed & (1 << 14) else value_144._fields[14])
                            local_t2p_l69_b7c6e616fa_145 = value_145
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_147 = None
                            try:
                                value_149 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_149 is None:
                                    raise PortableFault(1, None)
                                value_150 = value_149.get()
                                value_148 = value_150
                            except PortableFault as value_151:
                                value_147 = value_151
                                value_148 = None
                            if value_147 is not None:
                                raise value_147
                            value_148._cell(14).value = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_152 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, value_153)
                            _stmt_stack[-1].append(value_154)
                            local_t2p_l70_df915044d4_154 = value_154
                            _roots.scopes[-1].append(local_t2p_l70_df915044d4_154)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_156 = None
                            try:
                                value_158 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_158 is None:
                                    raise PortableFault(1, None)
                                value_159 = value_158.get()
                                value_157 = value_159
                            except PortableFault as value_160:
                                value_156 = value_160
                                value_157 = None
                            value_161 = local_t2p_l69_b7c6e616fa_145
                            if value_156 is not None:
                                raise value_156
                            value_157._cell(14).value = value_161
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_162 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(41.0)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_163, value_164)
                            value_166 = not (value_165)
                            if value_166:
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell("Unterminated group")
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_168, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    _roots.operands[0].append(value_170)
                                    return value_170
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_171 = _Cell(11.0)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l67_c324e1f797_127
                                    if value_172:
                                        value_173 = 1.0
                                    else:
                                        value_173 = 0.0
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = local_t2p_l70_df915044d4_154
                                    if value_175 is None:
                                        raise PortableFault(1, None)
                                    value_176 = value_175.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = len(value_176.cells)
                                    value_178 = int(value_177) & ((1 << 64) - 1)
                                    value_179 = float(value_178)
                                    value_180 = value_179 + 1.0
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _roots.keep(_Vector([value_171, value_174, value_181], 3))
                                    local_t2p_l71_410ee583b3_182 = _roots.bind(_Cell(value_182))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_184 = _roots.keep(local_t2p_l71_410ee583b3_182)
                                value_185 = value_184
                            local_t2p_l72_8a8b358134_185 = value_185
                            _roots.scopes[-1].append(local_t2p_l72_8a8b358134_185)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_187 = local_t2p_l72_8a8b358134_185
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = local_t2p_l70_df915044d4_154
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_188, value_190)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_192 = local_t2p_l72_8a8b358134_185
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            _stmt_stack[-1].append(value_193)
                            value_194 = value_193.capacity
                            try:
                                value_193.cells.append(_Cell(0.0))
                                value_195 = len(value_193.cells)
                                value_193.capacity = value_194 if value_195 <= value_194 else max(value_195, max(1, value_194 * 2))
                                if value_193.capacity != value_194:
                                    value_193.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_196 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_196)
                            if value_196 is None:
                                raise PortableFault(1, None)
                            value_197 = value_196.get()
                            _stmt_stack[-1].append(value_197)
                            value_198 = (value_197._fields[2].get() if value_197._addressed & (1 << 2) else value_197._fields[2])
                            value_199 = not (value_198)
                            value_200 = value_199
                            if value_199:
                                value_201 = local_t2p_l61_2f58a2b6a6_0.get()
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_202)
                                value_204 = value_203 == 42.0
                                value_205 = value_204
                                if not value_204:
                                    value_206 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_207)
                                    value_209 = value_208 == 43.0
                                    value_205 = value_209
                                value_210 = value_205
                                if not value_205:
                                    value_211 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_212)
                                    value_214 = value_213 == 63.0
                                    value_210 = value_214
                                value_215 = value_210
                                if not value_210:
                                    value_216 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_217)
                                    value_219 = value_218 == 123.0
                                    value_220 = value_219
                                    if value_219:
                                        value_221 = local_t2p_l61_2f58a2b6a6_0.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = unit_5229676a188f.fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0(state, value_222)
                                        value_220 = value_223
                                    value_215 = value_220
                                value_200 = value_215
                            if value_200:
                                _stmt_stack.append([])
                                try:
                                    value_224 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = local_t2p_l72_8a8b358134_185
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = local_t2p_l68_7c1e8a52bd_141
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2(state, value_225, value_227, value_229)
                                    _stmt_stack[-1].append(value_230)
                                    _roots.operands[0].append(value_230)
                                    return value_230
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_231 = local_t2p_l72_8a8b358134_185
                            _roots.operands[0].append(value_231)
                            return value_231
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_232 = local_t2p_l62_b3013a9588_4
                value_233 = value_232 == 40.0
                value_234 = value_233
                if value_233:
                    value_235 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_235)
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = _Cell(1.0)
                    _stmt_stack[-1].append(value_237)
                    value_238 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_236, value_237)
                    value_239 = value_238 == 63.0
                    value_234 = value_239
                value_240 = value_234
                if value_234:
                    value_241 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_241)
                    value_242 = _Cell(value_241)
                    _stmt_stack[-1].append(value_242)
                    value_243 = _Cell(2.0)
                    _stmt_stack[-1].append(value_243)
                    value_244 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_242, value_243)
                    value_245 = value_244 == 60.0
                    value_240 = value_245
                value_246 = value_240
                if value_240:
                    value_247 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_247)
                    value_248 = _Cell(value_247)
                    _stmt_stack[-1].append(value_248)
                    value_249 = _Cell(3.0)
                    _stmt_stack[-1].append(value_249)
                    value_250 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_248, value_249)
                    value_251 = value_250 == 61.0
                    value_252 = value_251
                    if not value_251:
                        value_253 = local_t2p_l61_2f58a2b6a6_0.get()
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(3.0)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_254, value_255)
                        value_257 = value_256 == 33.0
                        value_252 = value_257
                    value_246 = value_252
                if value_246:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_258 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = _Cell(3.0)
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_259, value_260)
                            value_262 = value_261 == 33.0
                            local_t2p_l73_0c46b7f83c_262 = value_262
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_264 = None
                            try:
                                value_266 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_266 is None:
                                    raise PortableFault(1, None)
                                value_267 = value_266.get()
                                value_265 = value_267
                            except PortableFault as value_268:
                                value_264 = value_268
                                value_265 = None
                            value_269 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_269 is None:
                                raise PortableFault(1, None)
                            value_270 = value_269.get()
                            value_271 = (value_270._fields[1].get() if value_270._addressed & (1 << 1) else value_270._fields[1])
                            value_272 = value_271 + 4.0
                            if value_264 is not None:
                                raise value_264
                            value_265._cell(1).value = value_272
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_273 = local_t2p_l61_2f58a2b6a6_0.get()
                            if value_273 is None:
                                raise PortableFault(1, None)
                            value_274 = value_273.get()
                            value_275 = (value_274._fields[14].get() if value_274._addressed & (1 << 14) else value_274._fields[14])
                            local_t2p_l74_dfd2936577_275 = value_275
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_277 = None
                            try:
                                value_279 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_279 is None:
                                    raise PortableFault(1, None)
                                value_280 = value_279.get()
                                value_278 = value_280
                            except PortableFault as value_281:
                                value_277 = value_281
                                value_278 = None
                            if value_277 is not None:
                                raise value_277
                            value_278._cell(14).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_282 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, value_283)
                            _stmt_stack[-1].append(value_284)
                            local_t2p_l75_8904cfc5f1_284 = value_284
                            _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_284)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_286 = None
                            try:
                                value_288 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_288 is None:
                                    raise PortableFault(1, None)
                                value_289 = value_288.get()
                                value_287 = value_289
                            except PortableFault as value_290:
                                value_286 = value_290
                                value_287 = None
                            value_291 = local_t2p_l74_dfd2936577_275
                            if value_286 is not None:
                                raise value_286
                            value_287._cell(14).value = value_291
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_292 = local_t2p_l61_2f58a2b6a6_0.get()
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(41.0)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_293, value_294)
                            value_296 = not (value_295)
                            if value_296:
                                _stmt_stack.append([])
                                try:
                                    value_297 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell("Unterminated group")
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_298, value_299)
                                    _stmt_stack[-1].append(value_300)
                                    _roots.operands[0].append(value_300)
                                    return value_300
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_301 = _Cell(15.0)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = local_t2p_l73_0c46b7f83c_262
                                    if value_302:
                                        value_303 = 1.0
                                    else:
                                        value_303 = 0.0
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = local_t2p_l75_8904cfc5f1_284
                                    if value_305 is None:
                                        raise PortableFault(1, None)
                                    value_306 = value_305.get()
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = len(value_306.cells)
                                    value_308 = int(value_307) & ((1 << 64) - 1)
                                    value_309 = float(value_308)
                                    value_310 = value_309 + 1.0
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _roots.keep(_Vector([value_301, value_304, value_311], 3))
                                    local_t2p_l76_7abea40ec6_312 = _roots.bind(_Cell(value_312))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_314 = _roots.keep(local_t2p_l76_7abea40ec6_312)
                                value_315 = value_314
                            local_t2p_l77_93acd82ba8_315 = value_315
                            _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_315)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_317 = local_t2p_l77_93acd82ba8_315
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = local_t2p_l75_8904cfc5f1_284
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_318, value_320)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_322 = local_t2p_l77_93acd82ba8_315
                            if value_322 is None:
                                raise PortableFault(1, None)
                            value_323 = value_322.get()
                            _stmt_stack[-1].append(value_323)
                            value_324 = value_323.capacity
                            try:
                                value_323.cells.append(_Cell(0.0))
                                value_325 = len(value_323.cells)
                                value_323.capacity = value_324 if value_325 <= value_324 else max(value_325, max(1, value_324 * 2))
                                if value_323.capacity != value_324:
                                    value_323.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_326 = local_t2p_l77_93acd82ba8_315
                            _roots.operands[0].append(value_326)
                            return value_326
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_327 = local_t2p_l61_2f58a2b6a6_0.get()
                if value_327 is None:
                    raise PortableFault(1, None)
                value_328 = value_327.get()
                value_329 = (value_328._fields[7].get() if value_328._addressed & (1 << 7) else value_328._fields[7])
                value_330 = value_329 + 1.0
                local_t2p_l78_74f2c69a00_330 = value_330
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_332 = _Vector([], 0)
                        local_t2p_l79_e582939d8a_332 = _roots.bind(_Cell(value_332))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_334 = _roots.keep(local_t2p_l79_e582939d8a_332)
                    value_335 = value_334
                local_t2p_l80_57d75c6e32_335 = _roots.bind(_Cell(value_335))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_337 = local_t2p_l62_b3013a9588_4
                value_338 = value_337 == 40.0
                if value_338:
                    _stmt_stack.append([])
                    try:
                        value_339 = local_t2p_l61_2f58a2b6a6_0.get()
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_group_15540____47839d3ca2(state, value_340)
                        _stmt_stack[-1].append(value_341)
                        local_t2p_l80_57d75c6e32_335.value = value_341
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_342 = local_t2p_l62_b3013a9588_4
                        value_343 = value_342 == 46.0
                        if value_343:
                            try:
                                value_344 = None
                                try:
                                    value_346 = local_t2p_l61_2f58a2b6a6_0.get()
                                    if value_346 is None:
                                        raise PortableFault(1, None)
                                    value_347 = value_346.get()
                                    value_345 = value_347
                                except PortableFault as value_348:
                                    value_344 = value_348
                                    value_345 = None
                                value_349 = local_t2p_l61_2f58a2b6a6_0.get()
                                if value_349 is None:
                                    raise PortableFault(1, None)
                                value_350 = value_349.get()
                                value_351 = (value_350._fields[1].get() if value_350._addressed & (1 << 1) else value_350._fields[1])
                                value_352 = value_351 + 1.0
                                if value_344 is not None:
                                    raise value_344
                                value_345._cell(1).value = value_352
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_353 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = local_t2p_l61_2f58a2b6a6_0.get()
                                        _stmt_stack[-1].append(value_354)
                                        if value_354 is None:
                                            raise PortableFault(1, None)
                                        value_355 = value_354.get()
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = (value_355._fields[5].get() if value_355._addressed & (1 << 5) else value_355._fields[5])
                                        if value_356:
                                            value_357 = 1.0
                                        else:
                                            value_357 = 0.0
                                        value_358 = _Cell(value_357)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = _roots.keep(_Vector([value_353, value_358], 2))
                                        local_t2p_l81_ac80d6242e_359 = _roots.bind(_Cell(value_359))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_361 = _roots.keep(local_t2p_l81_ac80d6242e_359)
                                    value_362 = value_361
                                local_t2p_l80_57d75c6e32_335.value = value_362
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_363 = local_t2p_l62_b3013a9588_4
                                value_364 = value_363 == 91.0
                                if value_364:
                                    _stmt_stack.append([])
                                    try:
                                        value_365 = local_t2p_l61_2f58a2b6a6_0.get()
                                        _stmt_stack[-1].append(value_365)
                                        if value_365 is None:
                                            raise PortableFault(1, None)
                                        value_366 = value_365.get()
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = (value_366._fields[3].get() if value_366._addressed & (1 << 3) else value_366._fields[3])
                                        if value_367:
                                            value_369 = local_t2p_l61_2f58a2b6a6_0.get()
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = unit_881de94e997a.fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491(state, value_370)
                                            _stmt_stack[-1].append(value_371)
                                            value_368 = value_371
                                        else:
                                            value_372 = local_t2p_l61_2f58a2b6a6_0.get()
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_charClass_29519____ecc331d3d1(state, value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_368 = value_374
                                        local_t2p_l80_57d75c6e32_335.value = value_368
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_375 = local_t2p_l62_b3013a9588_4
                                        value_376 = value_375 == 92.0
                                        if value_376:
                                            def value_377():
                                                nonlocal local_t2p_l62_b3013a9588_4, local_t2p_l78_74f2c69a00_330
                                                _stmt_stack.append([])
                                                try:
                                                    value_378 = local_t2p_l61_2f58a2b6a6_0.get()
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(value_378)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = unit_5229676a188f.fn_t2p_rt_regexp_ts_atomEscape_24172____359a24f142(state, value_379)
                                                    _stmt_stack[-1].append(value_380)
                                                    local_t2p_l80_57d75c6e32_335.value = value_380
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_377()
                                        else:
                                            def value_381():
                                                nonlocal local_t2p_l62_b3013a9588_4, local_t2p_l78_74f2c69a00_330
                                                with _roots.heap.statement_context:
                                                    value_382 = local_t2p_l62_b3013a9588_4
                                                    value_383 = value_382 == 42.0
                                                    value_384 = value_383
                                                    if not value_383:
                                                        value_385 = local_t2p_l62_b3013a9588_4
                                                        value_386 = value_385 == 43.0
                                                        value_384 = value_386
                                                    value_387 = value_384
                                                    if not value_384:
                                                        value_388 = local_t2p_l62_b3013a9588_4
                                                        value_389 = value_388 == 63.0
                                                        value_387 = value_389
                                                    if value_387:
                                                        with _roots.heap.statement_context:
                                                            value_390 = local_t2p_l61_2f58a2b6a6_0.get()
                                                            _stmt_stack[-1].append(value_390)
                                                            value_391 = _Cell(value_390)
                                                            _stmt_stack[-1].append(value_391)
                                                            value_392 = _Cell("Nothing to repeat")
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_391, value_392)
                                                            _stmt_stack[-1].append(value_393)
                                                            _roots.operands[0].append(value_393)
                                                            return (value_393,)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_394 = local_t2p_l62_b3013a9588_4
                                                            value_395 = value_394 == 123.0
                                                            if value_395:
                                                                with _roots.heap.statement_context:
                                                                    value_396 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                    _stmt_stack[-1].append(value_396)
                                                                    if value_396 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_397 = value_396.get()
                                                                    _stmt_stack[-1].append(value_397)
                                                                    value_398 = (value_397._fields[2].get() if value_397._addressed & (1 << 2) else value_397._fields[2])
                                                                    value_399 = value_398
                                                                    if not value_398:
                                                                        value_400 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                        _stmt_stack[-1].append(value_400)
                                                                        value_401 = _Cell(value_400)
                                                                        _stmt_stack[-1].append(value_401)
                                                                        value_402 = unit_5229676a188f.fn_t2p_rt_regexp_ts_quantifierAhead_8006____672beac5e0(state, value_401)
                                                                        value_399 = value_402
                                                                    if value_399:
                                                                        with _roots.heap.statement_context:
                                                                            value_403 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                            _stmt_stack[-1].append(value_403)
                                                                            value_404 = _Cell(value_403)
                                                                            _stmt_stack[-1].append(value_404)
                                                                            value_405 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                            _stmt_stack[-1].append(value_405)
                                                                            if value_405 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_406 = value_405.get()
                                                                            _stmt_stack[-1].append(value_406)
                                                                            value_407 = (value_406._fields[2].get() if value_406._addressed & (1 << 2) else value_406._fields[2])
                                                                            if value_407:
                                                                                value_408 = "Lone quantifier brackets"
                                                                            else:
                                                                                value_408 = "Nothing to repeat"
                                                                            value_409 = _Cell(value_408)
                                                                            _stmt_stack[-1].append(value_409)
                                                                            value_410 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_404, value_409)
                                                                            _stmt_stack[-1].append(value_410)
                                                                            _roots.operands[0].append(value_410)
                                                                            return (value_410,)
                                                                    else:
                                                                        pass
                                                                try:
                                                                    value_411 = None
                                                                    try:
                                                                        value_413 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                        if value_413 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_414 = value_413.get()
                                                                        value_412 = value_414
                                                                    except PortableFault as value_415:
                                                                        value_411 = value_415
                                                                        value_412 = None
                                                                    value_416 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                    if value_416 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_417 = value_416.get()
                                                                    value_418 = (value_417._fields[1].get() if value_417._addressed & (1 << 1) else value_417._fields[1])
                                                                    value_419 = value_418 + 1.0
                                                                    if value_411 is not None:
                                                                        raise value_411
                                                                    value_412._cell(1).value = value_419
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_420 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = local_t2p_l62_b3013a9588_4
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_literal_16506____45a8afff05(state, value_421, value_423)
                                                                    _stmt_stack[-1].append(value_424)
                                                                    local_t2p_l80_57d75c6e32_335.value = value_424
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_425 = local_t2p_l62_b3013a9588_4
                                                                    value_426 = value_425 == 41.0
                                                                    if value_426:
                                                                        with _roots.heap.statement_context:
                                                                            value_427 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                            _stmt_stack[-1].append(value_427)
                                                                            value_428 = _Cell(value_427)
                                                                            _stmt_stack[-1].append(value_428)
                                                                            value_429 = _Cell("Unmatched ')'")
                                                                            _stmt_stack[-1].append(value_429)
                                                                            value_430 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_428, value_429)
                                                                            _stmt_stack[-1].append(value_430)
                                                                            _roots.operands[0].append(value_430)
                                                                            return (value_430,)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_431 = local_t2p_l62_b3013a9588_4
                                                                            value_432 = value_431 == 93.0
                                                                            value_433 = value_432
                                                                            if not value_432:
                                                                                value_434 = local_t2p_l62_b3013a9588_4
                                                                                value_435 = value_434 == 125.0
                                                                                value_433 = value_435
                                                                            value_436 = value_433
                                                                            if value_433:
                                                                                value_437 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                                _stmt_stack[-1].append(value_437)
                                                                                if value_437 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_438 = value_437.get()
                                                                                _stmt_stack[-1].append(value_438)
                                                                                value_439 = (value_438._fields[2].get() if value_438._addressed & (1 << 2) else value_438._fields[2])
                                                                                value_436 = value_439
                                                                            if value_436:
                                                                                with _roots.heap.statement_context:
                                                                                    value_440 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                                    _stmt_stack[-1].append(value_440)
                                                                                    value_441 = _Cell(value_440)
                                                                                    _stmt_stack[-1].append(value_441)
                                                                                    value_442 = _Cell("Lone quantifier brackets")
                                                                                    _stmt_stack[-1].append(value_442)
                                                                                    value_443 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_441, value_442)
                                                                                    _stmt_stack[-1].append(value_443)
                                                                                    _roots.operands[0].append(value_443)
                                                                                    return (value_443,)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_444 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                                    _stmt_stack[-1].append(value_444)
                                                                                    value_445 = _Cell(value_444)
                                                                                    _stmt_stack[-1].append(value_445)
                                                                                    value_446 = local_t2p_l61_2f58a2b6a6_0.get()
                                                                                    _stmt_stack[-1].append(value_446)
                                                                                    value_447 = _Cell(value_446)
                                                                                    _stmt_stack[-1].append(value_447)
                                                                                    value_448 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11170___7d8bdf267e(state, value_447)
                                                                                    value_449 = _Cell(value_448)
                                                                                    _stmt_stack[-1].append(value_449)
                                                                                    value_450 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_literal_16506____45a8afff05(state, value_445, value_449)
                                                                                    _stmt_stack[-1].append(value_450)
                                                                                    local_t2p_l80_57d75c6e32_335.value = value_450
                                            _forwarded = value_381()
                                            if _forwarded is not None:
                                                return _forwarded[0]
            _stmt_stack.append([])
            try:
                value_451 = local_t2p_l61_2f58a2b6a6_0.get()
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell(value_451)
                _stmt_stack[-1].append(value_452)
                value_453 = local_t2p_l80_57d75c6e32_335.get()
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell(value_453)
                _stmt_stack[-1].append(value_454)
                value_455 = local_t2p_l78_74f2c69a00_330
                value_456 = _Cell(value_455)
                _stmt_stack[-1].append(value_456)
                value_457 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantified_11487____8f055d13e2(state, value_452, value_454, value_456)
                _stmt_stack[-1].append(value_457)
                _roots.operands[0].append(value_457)
                return value_457
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930 = False
def fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930"
    global _linked_fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930, unit_74a9ef478e7d, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930 = True
    with state._heap.frame(state, (local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l151_9fc4f6207a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_4)
                local_t2p_l153_32630c5be0_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l153_32630c5be0_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("\\ at end of pattern")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l153_32630c5be0_5
                value_14 = value_13 == 116.0
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        value_20 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                        value_23 = value_22 + 1.0
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(1).value = value_23
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 9.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l153_32630c5be0_5
                value_25 = value_24 == 110.0
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_27 = value_29
                        except PortableFault as value_30:
                            value_26 = value_30
                            value_27 = None
                        value_31 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                        value_34 = value_33 + 1.0
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(1).value = value_34
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 10.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l153_32630c5be0_5
                value_36 = value_35 == 118.0
                if value_36:
                    try:
                        value_37 = None
                        try:
                            value_39 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_38 = value_40
                        except PortableFault as value_41:
                            value_37 = value_41
                            value_38 = None
                        value_42 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                        value_45 = value_44 + 1.0
                        if value_37 is not None:
                            raise value_37
                        value_38._cell(1).value = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 11.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l153_32630c5be0_5
                value_47 = value_46 == 102.0
                if value_47:
                    try:
                        value_48 = None
                        try:
                            value_50 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_49 = value_51
                        except PortableFault as value_52:
                            value_48 = value_52
                            value_49 = None
                        value_53 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                        value_56 = value_55 + 1.0
                        if value_48 is not None:
                            raise value_48
                        value_49._cell(1).value = value_56
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 12.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l153_32630c5be0_5
                value_58 = value_57 == 114.0
                if value_58:
                    try:
                        value_59 = None
                        try:
                            value_61 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_60 = value_62
                        except PortableFault as value_63:
                            value_59 = value_63
                            value_60 = None
                        value_64 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                        value_67 = value_66 + 1.0
                        if value_59 is not None:
                            raise value_59
                        value_60._cell(1).value = value_67
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 13.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l153_32630c5be0_5
                value_69 = value_68 == 98.0
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l152_3241db987f_1.get()
                    value_70 = value_71
                if value_70:
                    try:
                        value_72 = None
                        try:
                            value_74 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_73 = value_75
                        except PortableFault as value_76:
                            value_72 = value_76
                            value_73 = None
                        value_77 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                        value_80 = value_79 + 1.0
                        if value_72 is not None:
                            raise value_72
                        value_73._cell(1).value = value_80
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 8.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l153_32630c5be0_5
                value_82 = value_81 == 48.0
                value_83 = value_82
                if value_82:
                    value_84 = local_t2p_l151_9fc4f6207a_0.get()
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(1.0)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_85, value_86)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_88)
                    value_90 = not (value_89)
                    value_83 = value_90
                if value_83:
                    try:
                        value_91 = None
                        try:
                            value_93 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            value_92 = value_94
                        except PortableFault as value_95:
                            value_91 = value_95
                            value_92 = None
                        value_96 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                        value_99 = value_98 + 1.0
                        if value_91 is not None:
                            raise value_91
                        value_92._cell(1).value = value_99
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = local_t2p_l153_32630c5be0_5
                value_101 = value_100 == 99.0
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(1.0)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_103, value_104)
                        local_t2p_l154_d6377fcd0c_105 = value_105
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l154_d6377fcd0c_105
                        value_108 = value_107 >= 65.0
                        value_109 = value_108
                        if value_108:
                            value_110 = local_t2p_l154_d6377fcd0c_105
                            value_111 = value_110 <= 90.0
                            value_109 = value_111
                        value_112 = value_109
                        if not value_109:
                            value_113 = local_t2p_l154_d6377fcd0c_105
                            value_114 = value_113 >= 97.0
                            value_115 = value_114
                            if value_114:
                                value_116 = local_t2p_l154_d6377fcd0c_105
                                value_117 = value_116 <= 122.0
                                value_115 = value_117
                            value_112 = value_115
                        value_118 = value_112
                        if not value_112:
                            value_119 = local_t2p_l151_9fc4f6207a_0.get()
                            _stmt_stack[-1].append(value_119)
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = (value_120._fields[2].get() if value_120._addressed & (1 << 2) else value_120._fields[2])
                            value_122 = not (value_121)
                            value_123 = value_122
                            if value_122:
                                value_124 = local_t2p_l152_3241db987f_1.get()
                                value_123 = value_124
                            value_125 = value_123
                            if value_123:
                                value_126 = local_t2p_l154_d6377fcd0c_105
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_127)
                                value_129 = value_128
                                if not value_128:
                                    value_130 = local_t2p_l154_d6377fcd0c_105
                                    value_131 = value_130 == 95.0
                                    value_129 = value_131
                                value_125 = value_129
                            value_118 = value_125
                        if value_118:
                            try:
                                value_132 = None
                                try:
                                    value_134 = local_t2p_l151_9fc4f6207a_0.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_133 = value_135
                                except PortableFault as value_136:
                                    value_132 = value_136
                                    value_133 = None
                                value_137 = local_t2p_l151_9fc4f6207a_0.get()
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                value_139 = (value_138._fields[1].get() if value_138._addressed & (1 << 1) else value_138._fields[1])
                                value_140 = value_139 + 2.0
                                if value_132 is not None:
                                    raise value_132
                                value_133._cell(1).value = value_140
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_141 = local_t2p_l154_d6377fcd0c_105
                                if 32.0 == 0.0:
                                    value_142 = float('nan')
                                else:
                                    try:
                                        value_142 = math.fmod(value_141, 32.0)
                                    except ValueError:
                                        value_142 = float('nan')
                                return value_142
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_143)
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = (value_144._fields[2].get() if value_144._addressed & (1 << 2) else value_144._fields[2])
                        if value_145:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l151_9fc4f6207a_0.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("Invalid unicode escape")
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_147, value_148)
                                _stmt_stack[-1].append(value_149)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                return 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 92.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = local_t2p_l153_32630c5be0_5
                value_151 = value_150 == 120.0
                if value_151:
                    try:
                        value_152 = None
                        try:
                            value_154 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_154 is None:
                                raise PortableFault(1, None)
                            value_155 = value_154.get()
                            value_153 = value_155
                        except PortableFault as value_156:
                            value_152 = value_156
                            value_153 = None
                        value_157 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
                        value_160 = value_159 + 1.0
                        if value_152 is not None:
                            raise value_152
                        value_153._cell(1).value = value_160
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_162)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_164)
                        value_166 = value_165
                        if value_165:
                            value_167 = local_t2p_l151_9fc4f6207a_0.get()
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(1.0)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_168, value_169)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_171)
                            value_166 = value_172
                        if value_166:
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l151_9fc4f6207a_0.get()
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_174)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_176)
                                value_178 = value_177 * 16.0
                                value_179 = local_t2p_l151_9fc4f6207a_0.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(1.0)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_180, value_181)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_183)
                                value_185 = value_178 + value_184
                                local_t2p_l155_a896252f35_185 = value_185
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_187 = None
                                try:
                                    value_189 = local_t2p_l151_9fc4f6207a_0.get()
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    value_188 = value_190
                                except PortableFault as value_191:
                                    value_187 = value_191
                                    value_188 = None
                                value_192 = local_t2p_l151_9fc4f6207a_0.get()
                                if value_192 is None:
                                    raise PortableFault(1, None)
                                value_193 = value_192.get()
                                value_194 = (value_193._fields[1].get() if value_193._addressed & (1 << 1) else value_193._fields[1])
                                value_195 = value_194 + 2.0
                                if value_187 is not None:
                                    raise value_187
                                value_188._cell(1).value = value_195
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_196 = local_t2p_l155_a896252f35_185
                                return value_196
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_197)
                        if value_197 is None:
                            raise PortableFault(1, None)
                        value_198 = value_197.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                        if value_199:
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l151_9fc4f6207a_0.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                return 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 120.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_204 = local_t2p_l153_32630c5be0_5
                value_205 = value_204 == 117.0
                if value_205:
                    try:
                        value_206 = None
                        try:
                            value_208 = local_t2p_l151_9fc4f6207a_0.get()
                            if value_208 is None:
                                raise PortableFault(1, None)
                            value_209 = value_208.get()
                            value_207 = value_209
                        except PortableFault as value_210:
                            value_206 = value_210
                            value_207 = None
                        value_211 = local_t2p_l151_9fc4f6207a_0.get()
                        if value_211 is None:
                            raise PortableFault(1, None)
                        value_212 = value_211.get()
                        value_213 = (value_212._fields[1].get() if value_212._addressed & (1 << 1) else value_212._fields[1])
                        value_214 = value_213 + 1.0
                        if value_206 is not None:
                            raise value_206
                        value_207._cell(1).value = value_214
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182(state, value_216)
                        return value_217
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_218 = local_t2p_l153_32630c5be0_5
                value_219 = value_218 == 100.0
                value_220 = value_219
                if not value_219:
                    value_221 = local_t2p_l153_32630c5be0_5
                    value_222 = value_221 == 68.0
                    value_220 = value_222
                value_223 = value_220
                if not value_220:
                    value_224 = local_t2p_l153_32630c5be0_5
                    value_225 = value_224 == 119.0
                    value_223 = value_225
                value_226 = value_223
                if not value_223:
                    value_227 = local_t2p_l153_32630c5be0_5
                    value_228 = value_227 == 87.0
                    value_226 = value_228
                value_229 = value_226
                if not value_226:
                    value_230 = local_t2p_l153_32630c5be0_5
                    value_231 = value_230 == 115.0
                    value_229 = value_231
                value_232 = value_229
                if not value_229:
                    value_233 = local_t2p_l153_32630c5be0_5
                    value_234 = value_233 == 83.0
                    value_232 = value_234
                if value_232:
                    try:
                        value_235 = -(1.0)
                        return value_235
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_236 = local_t2p_l153_32630c5be0_5
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_237)
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_239)
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239.get()
                        _stmt_stack[-1].append(value_240)
                        value_241 = (value_240._fields[2].get() if value_240._addressed & (1 << 2) else value_240._fields[2])
                        if value_241:
                            _stmt_stack.append([])
                            try:
                                value_242 = local_t2p_l151_9fc4f6207a_0.get()
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_243, value_244)
                                _stmt_stack[-1].append(value_245)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                return 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l156_cfe87aebb9_245 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l157_50fb04dc1b_246 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_248 = local_t2p_l157_50fb04dc1b_246
                                value_249 = value_248 < 3.0
                                value_250 = value_249
                                if value_249:
                                    value_251 = local_t2p_l151_9fc4f6207a_0.get()
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_252)
                                    value_254 = value_253 >= 48.0
                                    value_250 = value_254
                                value_255 = value_250
                                if value_250:
                                    value_256 = local_t2p_l151_9fc4f6207a_0.get()
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_257)
                                    value_259 = value_258 <= 55.0
                                    value_255 = value_259
                                value_260 = value_255
                                if value_255:
                                    value_261 = local_t2p_l156_cfe87aebb9_245
                                    value_262 = value_261 * 8.0
                                    value_263 = local_t2p_l151_9fc4f6207a_0.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_264)
                                    value_266 = value_265 - 48.0
                                    value_267 = value_262 + value_266
                                    value_268 = value_267 <= 255.0
                                    value_260 = value_268
                                value_269 = value_260
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_269:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_270 = local_t2p_l156_cfe87aebb9_245
                                    value_271 = value_270 * 8.0
                                    value_272 = local_t2p_l151_9fc4f6207a_0.get()
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell(value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_273)
                                    value_275 = value_274 - 48.0
                                    value_276 = value_271 + value_275
                                    local_t2p_l156_cfe87aebb9_245 = value_276
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_277 = None
                                    try:
                                        value_279 = local_t2p_l151_9fc4f6207a_0.get()
                                        if value_279 is None:
                                            raise PortableFault(1, None)
                                        value_280 = value_279.get()
                                        value_278 = value_280
                                    except PortableFault as value_281:
                                        value_277 = value_281
                                        value_278 = None
                                    value_282 = local_t2p_l151_9fc4f6207a_0.get()
                                    if value_282 is None:
                                        raise PortableFault(1, None)
                                    value_283 = value_282.get()
                                    value_284 = (value_283._fields[1].get() if value_283._addressed & (1 << 1) else value_283._fields[1])
                                    value_285 = value_284 + 1.0
                                    if value_277 is not None:
                                        raise value_277
                                    value_278._cell(1).value = value_285
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_286 = local_t2p_l157_50fb04dc1b_246
                                    value_287 = value_286 + 1.0
                                    local_t2p_l157_50fb04dc1b_246 = value_287
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l157_50fb04dc1b_246
                        value_289 = value_288 == 0.0
                        if value_289:
                            try:
                                value_290 = None
                                try:
                                    value_292 = local_t2p_l151_9fc4f6207a_0.get()
                                    if value_292 is None:
                                        raise PortableFault(1, None)
                                    value_293 = value_292.get()
                                    value_291 = value_293
                                except PortableFault as value_294:
                                    value_290 = value_294
                                    value_291 = None
                                value_295 = local_t2p_l151_9fc4f6207a_0.get()
                                if value_295 is None:
                                    raise PortableFault(1, None)
                                value_296 = value_295.get()
                                value_297 = (value_296._fields[1].get() if value_296._addressed & (1 << 1) else value_296._fields[1])
                                value_298 = value_297 + 1.0
                                if value_290 is not None:
                                    raise value_290
                                value_291._cell(1).value = value_298
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_299 = local_t2p_l153_32630c5be0_5
                                return value_299
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_300 = local_t2p_l156_cfe87aebb9_245
                        return value_300
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_301 = local_t2p_l151_9fc4f6207a_0.get()
                _stmt_stack[-1].append(value_301)
                if value_301 is None:
                    raise PortableFault(1, None)
                value_302 = value_301.get()
                _stmt_stack[-1].append(value_302)
                value_303 = (value_302._fields[3].get() if value_302._addressed & (1 << 3) else value_302._fields[3])
                value_304 = value_303
                if value_303:
                    value_305 = local_t2p_l152_3241db987f_1.get()
                    value_304 = value_305
                value_306 = value_304
                if value_304:
                    value_307 = local_t2p_l153_32630c5be0_5
                    value_308 = _Cell(value_307)
                    _stmt_stack[-1].append(value_308)
                    value_309 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_setPunctuator_26025____48a6ccb8b7(state, value_308)
                    value_306 = value_309
                if value_306:
                    _stmt_stack.append([])
                    try:
                        value_310 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11170___7d8bdf267e(state, value_311)
                        return value_312
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_313 = local_t2p_l151_9fc4f6207a_0.get()
                _stmt_stack[-1].append(value_313)
                if value_313 is None:
                    raise PortableFault(1, None)
                value_314 = value_313.get()
                _stmt_stack[-1].append(value_314)
                value_315 = (value_314._fields[2].get() if value_314._addressed & (1 << 2) else value_314._fields[2])
                value_316 = value_315
                if value_315:
                    value_317 = local_t2p_l153_32630c5be0_5
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isSyntaxChar_4327____7a01753c54(state, value_318)
                    value_320 = not (value_319)
                    value_316 = value_320
                value_321 = value_316
                if value_316:
                    value_322 = local_t2p_l152_3241db987f_1.get()
                    value_323 = value_322
                    if value_322:
                        value_324 = local_t2p_l153_32630c5be0_5
                        value_325 = value_324 == 45.0
                        value_323 = value_325
                    value_326 = not (value_323)
                    value_321 = value_326
                if value_321:
                    _stmt_stack.append([])
                    try:
                        value_327 = local_t2p_l151_9fc4f6207a_0.get()
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell("Invalid escape")
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_328, value_329)
                        _stmt_stack[-1].append(value_330)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_331 = local_t2p_l151_9fc4f6207a_0.get()
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11170___7d8bdf267e(state, value_332)
                return value_333
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660 = False
def fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660(state, local_t2p_l388_6f31287587_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660"
    global _linked_fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660 = True
    with state._heap.frame(state, (local_t2p_l388_6f31287587_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l388_6f31287587_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l388_6f31287587_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_6)
                        return value_7
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l388_6f31287587_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                value_13 = value_12 == 3
                if value_13:
                    try:
                        return "[object Array]"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l388_6f31287587_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = value_14._read(0)
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                value_19 = value_18 == 0
                if value_19:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l389_3da7494dc8_19 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_21 = local_t2p_l389_3da7494dc8_19
                                        value_22 = local_t2p_l388_6f31287587_0.get()
                                        if value_22.tag != 7:
                                            raise PortableFault(1, None)
                                        value_23 = value_22._read(0)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = len(value_26.cells)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        value_29 = float(value_28)
                                        value_30 = value_21 < value_29
                                        value_31 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_31:
                                        break
                                    try:
                                        def value_32():
                                            nonlocal local_t2p_l389_3da7494dc8_19
                                            with _roots.heap.statement_context:
                                                value_33 = local_t2p_l388_6f31287587_0.get()
                                                _stmt_stack[-1].append(value_33)
                                                if value_33.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_34 = value_33._read(0)
                                                _stmt_stack[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = local_t2p_l389_3da7494dc8_19
                                                value_39 = value_38
                                                if math.isnan(value_39):
                                                    value_39 = 0
                                                elif math.isinf(value_39):
                                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                                else:
                                                    value_39 = int(value_39)
                                                value_40 = int(value_39) & ((1 << 64) - 1)
                                                if value_40 < 0 or value_40 >= len(value_37.cells):
                                                    raise PortableFault(1, None)
                                                value_41 = value_37.cells[value_40].get()
                                                _stmt_stack[-1].append(value_41)
                                                if value_41 is None:
                                                    raise PortableFault(1, None)
                                                value_42 = value_41.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell(value_43)
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell("toString")
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_44, value_45)
                                                if value_46:
                                                    with _roots.heap.statement_context:
                                                        return ("[object Object]",)
                                                else:
                                                    pass
                                        _forwarded = value_32()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_47():
                                            nonlocal local_t2p_l389_3da7494dc8_19
                                            try:
                                                value_48 = local_t2p_l389_3da7494dc8_19
                                                value_49 = value_48 + 1.0
                                                local_t2p_l389_3da7494dc8_19 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l388_6f31287587_0.get()
                            _stmt_stack[-1].append(value_50)
                            if value_50.tag != 7:
                                raise PortableFault(1, None)
                            value_51 = value_50._read(0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l390_a7b6cdc305_53 = value_53
                            _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l390_a7b6cdc305_53
                            value_56 = value_55.tag
                            value_57 = value_56 == 1
                            if value_57:
                                try:
                                    return "[object Object]"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l390_a7b6cdc305_53
                            value_59 = value_58.tag
                            value_60 = value_59 == 7
                            value_61 = value_60
                            if value_60:
                                value_62 = local_t2p_l390_a7b6cdc305_53
                                if value_62.tag != 7:
                                    raise PortableFault(1, None)
                                value_63 = value_62._read(0)
                                _stmt_stack[-1].append(value_63)
                                value_64 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _reference_identity(value_63) == _reference_identity(value_64)
                                value_61 = value_65
                            if value_61:
                                try:
                                    return "#<Object>"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_66 = _Cell("t2p: regular expression receiver inspection for this object kind is not translated yet")
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_66)
                _stmt_stack[-1].append(value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273 = False
def fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, local_t2p_l433_9754cc4ce1_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273"
    global _linked_fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273 = True
    with state._heap.frame(state, (local_t2p_l433_9754cc4ce1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l433_9754cc4ce1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_3)
                local_t2p_l434_82ee72bd7a_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l434_82ee72bd7a_4
                value_7 = value_6 <= 0.0
                if value_7:
                    try:
                        return 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l434_82ee72bd7a_4
                value_9 = value_8 > 9007199254740991.0
                if value_9:
                    value_10 = 9007199254740991.0
                else:
                    value_11 = local_t2p_l434_82ee72bd7a_4
                    value_10 = value_11
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90 = False
def fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1):
    "Generated function: fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90"
    global _linked_fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90, unit_4d89f1d7a209, unit_4f482208d373, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_builtinMatch_47570____815e36eb90 = True
    with state._heap.frame(state, (local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l435_db9aa165d2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("exec")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4f482208d373.fn_t2p_rt_regexp_ts_programOf_44255____61de9bb3cc(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l437_889804e607_6 = value_6
                _roots.scopes[-1].append(local_t2p_l437_889804e607_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l435_db9aa165d2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("g")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4f482208d373.fn_t2p_rt_regexp_ts_hasFlag_45799____b1d1edc924(state, value_9, value_10)
                local_t2p_l438_aa2616c465_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l435_db9aa165d2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("y")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4f482208d373.fn_t2p_rt_regexp_ts_hasFlag_45799____b1d1edc924(state, value_14, value_15)
                local_t2p_l439_3c123da189_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l435_db9aa165d2_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_22)
                local_t2p_l440_8d797c0d3a_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l438_aa2616c465_11
                value_26 = not (value_25)
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l439_3c123da189_16
                    value_29 = not (value_28)
                    value_27 = value_29
                if value_27:
                    try:
                        local_t2p_l440_8d797c0d3a_23 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l437_889804e607_6
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l440_8d797c0d3a_23
                    value_35 = value_34 > 0.0
                    value_33 = value_35
                value_36 = value_33
                if value_33:
                    value_37 = local_t2p_l440_8d797c0d3a_23
                    value_38 = local_t2p_l436_f9299e6a57_1.get()
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = len(value_39.cells)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    value_42 = float(value_41)
                    value_43 = value_37 < value_42
                    value_36 = value_43
                value_44 = value_36
                if value_36:
                    value_45 = local_t2p_l436_f9299e6a57_1.get()
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l440_8d797c0d3a_23
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_50 = value_46.cells[value_49].get()
                    value_51 = value_50 >= 56320.0
                    value_44 = value_51
                value_52 = value_44
                if value_44:
                    value_53 = local_t2p_l436_f9299e6a57_1.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l440_8d797c0d3a_23
                    value_56 = value_55
                    if math.isnan(value_56):
                        value_56 = 0
                    elif math.isinf(value_56):
                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                    else:
                        value_56 = int(value_56)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    if value_57 < 0 or value_57 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_58 = value_54.cells[value_57].get()
                    value_59 = value_58 <= 57343.0
                    value_52 = value_59
                value_60 = value_52
                if value_52:
                    value_61 = local_t2p_l436_f9299e6a57_1.get()
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l440_8d797c0d3a_23
                    value_64 = value_63 - 1.0
                    value_65 = value_64
                    if math.isnan(value_65):
                        value_65 = 0
                    elif math.isinf(value_65):
                        value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                    else:
                        value_65 = int(value_65)
                    value_66 = int(value_65) & ((1 << 64) - 1)
                    if value_66 < 0 or value_66 >= len(value_62.cells):
                        raise PortableFault(1, None)
                    value_67 = value_62.cells[value_66].get()
                    value_68 = value_67 >= 55296.0
                    value_60 = value_68
                value_69 = value_60
                if value_60:
                    value_70 = local_t2p_l436_f9299e6a57_1.get()
                    _stmt_stack[-1].append(value_70)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l440_8d797c0d3a_23
                    value_73 = value_72 - 1.0
                    value_74 = value_73
                    if math.isnan(value_74):
                        value_74 = 0
                    elif math.isinf(value_74):
                        value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                    else:
                        value_74 = int(value_74)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    if value_75 < 0 or value_75 >= len(value_71.cells):
                        raise PortableFault(1, None)
                    value_76 = value_71.cells[value_75].get()
                    value_77 = value_76 <= 56319.0
                    value_69 = value_77
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l439_3c123da189_16
                        value_79 = not (value_78)
                        if value_79:
                            _stmt_stack.append([])
                            try:
                                value_80 = _Cell("t2p: Unicode global lastIndex inside a surrogate pair needs the native search-start profile")
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_80)
                                _stmt_stack[-1].append(value_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_82 = _Vector([], 0)
                                        local_t2p_l441_8510a59661_82 = _roots.bind(_Cell(value_82))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_84 = _roots.keep(local_t2p_l441_8510a59661_82)
                                    value_85 = value_84
                                _roots.operands[0].append(value_85)
                                return value_85
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_86 = local_t2p_l440_8d797c0d3a_23
                        value_87 = value_86 - 1.0
                        local_t2p_l440_8d797c0d3a_23 = value_87
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_88 = _Vector([], 0)
                        local_t2p_l442_981916214f_88 = _roots.bind(_Cell(value_88))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = _roots.keep(local_t2p_l442_981916214f_88)
                    value_91 = value_90
                local_t2p_l443_7cdff1acde_91 = _roots.bind(_Cell(value_91))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_93 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_93:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l440_8d797c0d3a_23
                                value_95 = local_t2p_l436_f9299e6a57_1.get()
                                _stmt_stack[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = len(value_96.cells)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                value_99 = float(value_98)
                                value_100 = value_94 > value_99
                                if value_100:
                                    with _roots.heap.statement_context:
                                        value_101 = local_t2p_l438_aa2616c465_11
                                        value_102 = value_101
                                        if not value_101:
                                            value_103 = local_t2p_l439_3c123da189_16
                                            value_102 = value_103
                                        if value_102:
                                            def value_104():
                                                nonlocal local_t2p_l438_aa2616c465_11, local_t2p_l439_3c123da189_16, local_t2p_l440_8d797c0d3a_23
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l435_db9aa165d2_0.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _Cell(value_105)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell("lastIndex")
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = 0.0
                                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_108,))
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_106, value_107, value_110)
                                            value_104()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_112():
                                            nonlocal local_t2p_l438_aa2616c465_11, local_t2p_l439_3c123da189_16, local_t2p_l440_8d797c0d3a_23
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_113 = _Vector([], 0)
                                                    local_t2p_l444_0c7325cf67_113 = _roots.bind(_Cell(value_113))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_115 = _roots.keep(local_t2p_l444_0c7325cf67_113)
                                                value_116 = value_115
                                            return value_116
                                        value_117 = _roots.keep(value_112())
                                        _roots.operands[0].append(value_117)
                                        return value_117
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l437_889804e607_6
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = local_t2p_l436_f9299e6a57_1.get()
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l440_8d797c0d3a_23
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpMatchAt_43217____4683f670dd(state, value_119, value_121, value_123)
                                _stmt_stack[-1].append(value_124)
                                local_t2p_l443_7cdff1acde_91.value = value_124
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_125 = local_t2p_l443_7cdff1acde_91.get()
                                _stmt_stack[-1].append(value_125)
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_125.get()
                                _stmt_stack[-1].append(value_126)
                                value_127 = len(value_126.cells)
                                value_128 = int(value_127) & ((1 << 64) - 1)
                                value_129 = float(value_128)
                                value_130 = value_129 > 0.0
                                if value_130:
                                    with _roots.heap.statement_context:
                                        raise _Break()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l439_3c123da189_16
                                if value_131:
                                    with _roots.heap.statement_context:
                                        value_132 = local_t2p_l435_db9aa165d2_0.get()
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _Cell(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell("lastIndex")
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = 0.0
                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_133, value_134, value_137)
                                    with _roots.heap.statement_context:
                                        def value_139():
                                            nonlocal local_t2p_l438_aa2616c465_11, local_t2p_l439_3c123da189_16, local_t2p_l440_8d797c0d3a_23
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_140 = _Vector([], 0)
                                                    local_t2p_l445_8af2c7bced_140 = _roots.bind(_Cell(value_140))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_142 = _roots.keep(local_t2p_l445_8af2c7bced_140)
                                                value_143 = value_142
                                            return value_143
                                        value_144 = _roots.keep(value_139())
                                        _roots.operands[0].append(value_144)
                                        return value_144
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_145 = local_t2p_l440_8d797c0d3a_23
                                value_146 = local_t2p_l440_8d797c0d3a_23
                                value_147 = local_t2p_l436_f9299e6a57_1.get()
                                _stmt_stack[-1].append(value_147)
                                if value_147 is None:
                                    raise PortableFault(1, None)
                                value_148 = value_147.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = len(value_148.cells)
                                value_150 = int(value_149) & ((1 << 64) - 1)
                                value_151 = float(value_150)
                                value_152 = value_146 < value_151
                                value_153 = value_152
                                if value_152:
                                    value_154 = local_t2p_l437_889804e607_6
                                    if value_154 is None:
                                        raise PortableFault(1, None)
                                    value_155 = value_154.get()
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = (value_155._fields[3].get() if value_155._addressed & (1 << 3) else value_155._fields[3])
                                    value_153 = value_156
                                if value_153:
                                    value_158 = local_t2p_l436_f9299e6a57_1.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l440_8d797c0d3a_23
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(True)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, value_159, value_161, value_162)
                                    value_157 = value_163
                                else:
                                    value_157 = 1.0
                                value_164 = value_145 + value_157
                                local_t2p_l440_8d797c0d3a_23 = value_164
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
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
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = local_t2p_l438_aa2616c465_11
                value_166 = value_165
                if not value_165:
                    value_167 = local_t2p_l439_3c123da189_16
                    value_166 = value_167
                if value_166:
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l435_db9aa165d2_0.get()
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_170)
                        value_171 = local_t2p_l443_7cdff1acde_91.get()
                        _stmt_stack[-1].append(value_171)
                        if value_171 is None:
                            raise PortableFault(1, None)
                        value_172 = value_171.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = 1.0
                        if math.isnan(value_173):
                            value_173 = 0
                        elif math.isinf(value_173):
                            value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                        else:
                            value_173 = int(value_173)
                        value_174 = int(value_173) & ((1 << 64) - 1)
                        if value_174 < 0 or value_174 >= len(value_172.cells):
                            raise PortableFault(1, None)
                        value_175 = value_172.cells[value_174].get()
                        value_176 = value_175
                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_176,))
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_169, value_170, value_178)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_180 = local_t2p_l443_7cdff1acde_91.get()
                _roots.operands[0].append(value_180)
                return value_180
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9(state, local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_flagTextHas_53021____64319a95b9"
    with state._heap.frame(state, (local_t2p_l496_5b2a6fdfe1_0, local_t2p_l497_ae6655a79d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l496_5b2a6fdfe1_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l498_469f77a78e_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l498_469f77a78e_6)
                    value_9 = value_8
                local_t2p_l499_e1383f4d52_9 = value_9
                _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l500_93817ce5d7_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l500_93817ce5d7_10
                            value_13 = local_t2p_l499_e1383f4d52_9
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l499_e1383f4d52_9
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l500_93817ce5d7_10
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
                                value_25 = value_21.cells[value_24].get()
                                value_26 = local_t2p_l497_ae6655a79d_1.get()
                                value_27 = value_25 == value_26
                                if value_27:
                                    try:
                                        return True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l500_93817ce5d7_10
                                value_29 = value_28 + 1.0
                                local_t2p_l500_93817ce5d7_10 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee = False
def fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee(state):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee, unit_232313f05355, unit_5229676a188f, unit_5a6dc32cde16, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_jsRegExpGlobal_65765____38ac85fcee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpGlobalCache_1712__3f2c4db982.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("RegExp")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(2.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_65057____44d8aa3b7d), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d, invoke, clone, state._function_code(unit_5229676a188f.fn_t2p_rt_regexp_ts_regExpConstruct_65428___0c7b27011d), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l631_a651988f89_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l631_a651988f89_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l631_a651988f89_12
                            value_15 = value_14.tag
                            value_16 = value_15 == 7
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l631_a651988f89_12
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = value_21
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_22,))
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_19, value_20, value_24, value_25, value_26, value_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l631_a651988f89_12
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(True)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_30, value_31, value_33, value_34, value_35, value_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l631_a651988f89_12
                            value_39 = value_38.tag
                            value_40 = value_39 == 7
                            if value_40:
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l631_a651988f89_12
                                    if value_41.tag != 7:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("RegExp")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_43, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_46 = local_t2p_l631_a651988f89_12
                            state.global_t2p_rt_regexp_ts_regExpGlobalCache_1712__3f2c4db982.value = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l631_a651988f89_12
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f(state, value_48)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_50 = state.global_t2p_rt_regexp_ts_regExpGlobalCache_1712__3f2c4db982.get()
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07 = False
def fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67787____0181610b07 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("unicodeSets")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get unicodeSets")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("v")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8464c6923070.fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_2, value_3, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
