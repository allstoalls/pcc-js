# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_term_7401____6a9664794e = False
def fn_t2p_rt_regexp_ts_term_7401____6a9664794e(state, local_t2p_l7324_7b59239125_0):
    "Generated function: fn_t2p_rt_regexp_ts_term_7401____6a9664794e"
    global _linked_fn_t2p_rt_regexp_ts_term_7401____6a9664794e, unit_4f482208d373, unit_5229676a188f, unit_851cbb19034b, unit_881de94e997a, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_term_7401____6a9664794e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_term_7401____6a9664794e = True
    with state._heap.frame(state, (local_t2p_l7324_7b59239125_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7324_7b59239125_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_3)
                local_t2p_l7325_b72902eae5_4 = value_4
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
                    value_8 = local_t2p_l7324_7b59239125_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l7324_7b59239125_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                value_14 = value_13 + 1.0
                if value_6 is not None:
                    raise value_6
                value_7._cell(11).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7325_b72902eae5_4
                value_16 = value_15 == 94.0
                if value_16:
                    try:
                        value_17 = None
                        try:
                            value_19 = local_t2p_l7324_7b59239125_0.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_18 = value_20
                        except PortableFault as value_21:
                            value_17 = value_21
                            value_18 = None
                        value_22 = local_t2p_l7324_7b59239125_0.get()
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
                                value_27 = local_t2p_l7324_7b59239125_0.get()
                                _stmt_stack[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                                if value_29:
                                    value_30 = 1.0
                                else:
                                    value_30 = 0.0
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _roots.keep(_Vector([value_26, value_31], 2))
                                local_t2p_l7326_193e2177ee_32 = _roots.bind(_Cell(value_32))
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
                            value_34 = _roots.keep(local_t2p_l7326_193e2177ee_32)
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
                value_36 = local_t2p_l7325_b72902eae5_4
                value_37 = value_36 == 36.0
                if value_37:
                    try:
                        value_38 = None
                        try:
                            value_40 = local_t2p_l7324_7b59239125_0.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_39 = value_41
                        except PortableFault as value_42:
                            value_38 = value_42
                            value_39 = None
                        value_43 = local_t2p_l7324_7b59239125_0.get()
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
                                value_48 = local_t2p_l7324_7b59239125_0.get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[5].get() if value_49._addressed & (1 << 5) else value_49._fields[5])
                                if value_50:
                                    value_51 = 1.0
                                else:
                                    value_51 = 0.0
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _roots.keep(_Vector([value_47, value_52], 2))
                                local_t2p_l7327_f32d59b4aa_53 = _roots.bind(_Cell(value_53))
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
                            value_55 = _roots.keep(local_t2p_l7327_f32d59b4aa_53)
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
                value_57 = local_t2p_l7325_b72902eae5_4
                value_58 = value_57 == 92.0
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l7324_7b59239125_0.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(1.0)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_61, value_62)
                    value_64 = value_63 == 98.0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l7324_7b59239125_0.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(1.0)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_67, value_68)
                        value_70 = value_69 == 66.0
                        value_65 = value_70
                    value_59 = value_65
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l7324_7b59239125_0.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(1.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_72, value_73)
                        value_75 = value_74 == 66.0
                        local_t2p_l7328_29e5eebdc1_75 = value_75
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
                            value_79 = local_t2p_l7324_7b59239125_0.get()
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            value_78 = value_80
                        except PortableFault as value_81:
                            value_77 = value_81
                            value_78 = None
                        value_82 = local_t2p_l7324_7b59239125_0.get()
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
                                value_87 = local_t2p_l7328_29e5eebdc1_75
                                if value_87:
                                    value_88 = 1.0
                                else:
                                    value_88 = 0.0
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = _roots.keep(_Vector([value_86, value_89], 2))
                                local_t2p_l7329_96ccbf86b0_90 = _roots.bind(_Cell(value_90))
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
                            value_92 = _roots.keep(local_t2p_l7329_96ccbf86b0_90)
                            value_93 = value_92
                        _roots.operands[0].append(value_93)
                        return value_93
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
                value_94 = local_t2p_l7325_b72902eae5_4
                value_95 = value_94 == 40.0
                value_96 = value_95
                if value_95:
                    value_97 = local_t2p_l7324_7b59239125_0.get()
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = _Cell(1.0)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_98, value_99)
                    value_101 = value_100 == 63.0
                    value_96 = value_101
                value_102 = value_96
                if value_96:
                    value_103 = local_t2p_l7324_7b59239125_0.get()
                    _stmt_stack[-1].append(value_103)
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = _Cell(2.0)
                    _stmt_stack[-1].append(value_105)
                    value_106 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_104, value_105)
                    value_107 = value_106 == 61.0
                    value_108 = value_107
                    if not value_107:
                        value_109 = local_t2p_l7324_7b59239125_0.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(2.0)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_110, value_111)
                        value_113 = value_112 == 33.0
                        value_108 = value_113
                    value_102 = value_108
                if value_102:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(2.0)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_115, value_116)
                            value_118 = value_117 == 33.0
                            local_t2p_l7330_906394dd72_118 = value_118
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
                            value_120 = None
                            try:
                                value_122 = local_t2p_l7324_7b59239125_0.get()
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122.get()
                                value_121 = value_123
                            except PortableFault as value_124:
                                value_120 = value_124
                                value_121 = None
                            value_125 = local_t2p_l7324_7b59239125_0.get()
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125.get()
                            value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
                            value_128 = value_127 + 3.0
                            if value_120 is not None:
                                raise value_120
                            value_121._cell(1).value = value_128
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_129 = local_t2p_l7324_7b59239125_0.get()
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            value_131 = (value_130._fields[6].get() if value_130._addressed & (1 << 6) else value_130._fields[6])
                            value_132 = value_131 + 1.0
                            local_t2p_l7331_ac96d48ce6_132 = value_132
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_134 = local_t2p_l7324_7b59239125_0.get()
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            value_136 = (value_135._fields[13].get() if value_135._addressed & (1 << 13) else value_135._fields[13])
                            local_t2p_l7332_4828d543f9_136 = value_136
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_138 = None
                            try:
                                value_140 = local_t2p_l7324_7b59239125_0.get()
                                if value_140 is None:
                                    raise PortableFault(1, None)
                                value_141 = value_140.get()
                                value_139 = value_141
                            except PortableFault as value_142:
                                value_138 = value_142
                                value_139 = None
                            if value_138 is not None:
                                raise value_138
                            value_139._cell(13).value = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f(state, value_144)
                            _stmt_stack[-1].append(value_145)
                            local_t2p_l7333_0db96fa6b5_145 = value_145
                            _roots.scopes[-1].append(local_t2p_l7333_0db96fa6b5_145)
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
                            value_147 = None
                            try:
                                value_149 = local_t2p_l7324_7b59239125_0.get()
                                if value_149 is None:
                                    raise PortableFault(1, None)
                                value_150 = value_149.get()
                                value_148 = value_150
                            except PortableFault as value_151:
                                value_147 = value_151
                                value_148 = None
                            value_152 = local_t2p_l7332_4828d543f9_136
                            if value_147 is not None:
                                raise value_147
                            value_148._cell(13).value = value_152
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_153 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(41.0)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_154, value_155)
                            value_157 = not (value_156)
                            if value_157:
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l7324_7b59239125_0.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell("Unterminated group")
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_159, value_160)
                                    _stmt_stack[-1].append(value_161)
                                    _roots.operands[0].append(value_161)
                                    return value_161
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
                                    value_162 = _Cell(11.0)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l7330_906394dd72_118
                                    if value_163:
                                        value_164 = 1.0
                                    else:
                                        value_164 = 0.0
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l7333_0db96fa6b5_145
                                    if value_166 is None:
                                        raise PortableFault(1, None)
                                    value_167 = value_166.get()
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = len(value_167.cells)
                                    value_169 = int(value_168) & ((1 << 64) - 1)
                                    value_170 = float(value_169)
                                    value_171 = value_170 + 1.0
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _roots.keep(_Vector([value_162, value_165, value_172], 3))
                                    local_t2p_l7334_4071214048_173 = _roots.bind(_Cell(value_173))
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
                                value_175 = _roots.keep(local_t2p_l7334_4071214048_173)
                                value_176 = value_175
                            local_t2p_l7335_a1a8c9b88a_176 = value_176
                            _roots.scopes[-1].append(local_t2p_l7335_a1a8c9b88a_176)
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
                            value_178 = local_t2p_l7335_a1a8c9b88a_176
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l7333_0db96fa6b5_145
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_179, value_181)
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
                            value_183 = local_t2p_l7335_a1a8c9b88a_176
                            if value_183 is None:
                                raise PortableFault(1, None)
                            value_184 = value_183.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = value_184.capacity
                            try:
                                value_184.cells.append(_Cell(0.0))
                                value_186 = len(value_184.cells)
                                value_184.capacity = value_185 if value_186 <= value_185 else max(value_186, max(1, value_185 * 2))
                                if value_184.capacity != value_185:
                                    value_184.owner = object()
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
                            value_187 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_187)
                            if value_187 is None:
                                raise PortableFault(1, None)
                            value_188 = value_187.get()
                            _stmt_stack[-1].append(value_188)
                            value_189 = (value_188._fields[2].get() if value_188._addressed & (1 << 2) else value_188._fields[2])
                            value_190 = not (value_189)
                            value_191 = value_190
                            if value_190:
                                value_192 = local_t2p_l7324_7b59239125_0.get()
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_193)
                                value_195 = value_194 == 42.0
                                value_196 = value_195
                                if not value_195:
                                    value_197 = local_t2p_l7324_7b59239125_0.get()
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_198)
                                    value_200 = value_199 == 43.0
                                    value_196 = value_200
                                value_201 = value_196
                                if not value_196:
                                    value_202 = local_t2p_l7324_7b59239125_0.get()
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_203)
                                    value_205 = value_204 == 63.0
                                    value_201 = value_205
                                value_206 = value_201
                                if not value_201:
                                    value_207 = local_t2p_l7324_7b59239125_0.get()
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_208)
                                    value_210 = value_209 == 123.0
                                    value_211 = value_210
                                    if value_210:
                                        value_212 = local_t2p_l7324_7b59239125_0.get()
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_quantifierAhead_6927____d6ff097759(state, value_213)
                                        value_211 = value_214
                                    value_206 = value_211
                                value_191 = value_206
                            if value_191:
                                _stmt_stack.append([])
                                try:
                                    value_215 = local_t2p_l7324_7b59239125_0.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = local_t2p_l7335_a1a8c9b88a_176
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = local_t2p_l7331_ac96d48ce6_132
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = unit_881de94e997a.fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0(state, value_216, value_218, value_220)
                                    _stmt_stack[-1].append(value_221)
                                    _roots.operands[0].append(value_221)
                                    return value_221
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
                            value_222 = local_t2p_l7335_a1a8c9b88a_176
                            _roots.operands[0].append(value_222)
                            return value_222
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
                value_223 = local_t2p_l7325_b72902eae5_4
                value_224 = value_223 == 40.0
                value_225 = value_224
                if value_224:
                    value_226 = local_t2p_l7324_7b59239125_0.get()
                    _stmt_stack[-1].append(value_226)
                    value_227 = _Cell(value_226)
                    _stmt_stack[-1].append(value_227)
                    value_228 = _Cell(1.0)
                    _stmt_stack[-1].append(value_228)
                    value_229 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_227, value_228)
                    value_230 = value_229 == 63.0
                    value_225 = value_230
                value_231 = value_225
                if value_225:
                    value_232 = local_t2p_l7324_7b59239125_0.get()
                    _stmt_stack[-1].append(value_232)
                    value_233 = _Cell(value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = _Cell(2.0)
                    _stmt_stack[-1].append(value_234)
                    value_235 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_233, value_234)
                    value_236 = value_235 == 60.0
                    value_231 = value_236
                value_237 = value_231
                if value_231:
                    value_238 = local_t2p_l7324_7b59239125_0.get()
                    _stmt_stack[-1].append(value_238)
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = _Cell(3.0)
                    _stmt_stack[-1].append(value_240)
                    value_241 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_239, value_240)
                    value_242 = value_241 == 61.0
                    value_243 = value_242
                    if not value_242:
                        value_244 = local_t2p_l7324_7b59239125_0.get()
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(3.0)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_245, value_246)
                        value_248 = value_247 == 33.0
                        value_243 = value_248
                    value_237 = value_243
                if value_237:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_249 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _Cell(3.0)
                            _stmt_stack[-1].append(value_251)
                            value_252 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_250, value_251)
                            value_253 = value_252 == 33.0
                            local_t2p_l7336_7d66dac51f_253 = value_253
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
                            value_255 = None
                            try:
                                value_257 = local_t2p_l7324_7b59239125_0.get()
                                if value_257 is None:
                                    raise PortableFault(1, None)
                                value_258 = value_257.get()
                                value_256 = value_258
                            except PortableFault as value_259:
                                value_255 = value_259
                                value_256 = None
                            value_260 = local_t2p_l7324_7b59239125_0.get()
                            if value_260 is None:
                                raise PortableFault(1, None)
                            value_261 = value_260.get()
                            value_262 = (value_261._fields[1].get() if value_261._addressed & (1 << 1) else value_261._fields[1])
                            value_263 = value_262 + 4.0
                            if value_255 is not None:
                                raise value_255
                            value_256._cell(1).value = value_263
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_264 = local_t2p_l7324_7b59239125_0.get()
                            if value_264 is None:
                                raise PortableFault(1, None)
                            value_265 = value_264.get()
                            value_266 = (value_265._fields[13].get() if value_265._addressed & (1 << 13) else value_265._fields[13])
                            local_t2p_l7337_6ba8584dee_266 = value_266
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_268 = None
                            try:
                                value_270 = local_t2p_l7324_7b59239125_0.get()
                                if value_270 is None:
                                    raise PortableFault(1, None)
                                value_271 = value_270.get()
                                value_269 = value_271
                            except PortableFault as value_272:
                                value_268 = value_272
                                value_269 = None
                            if value_268 is not None:
                                raise value_268
                            value_269._cell(13).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_273 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_273)
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_disjunction_6057____b4c4c4650f(state, value_274)
                            _stmt_stack[-1].append(value_275)
                            local_t2p_l7338_386ec58693_275 = value_275
                            _roots.scopes[-1].append(local_t2p_l7338_386ec58693_275)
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
                                value_279 = local_t2p_l7324_7b59239125_0.get()
                                if value_279 is None:
                                    raise PortableFault(1, None)
                                value_280 = value_279.get()
                                value_278 = value_280
                            except PortableFault as value_281:
                                value_277 = value_281
                                value_278 = None
                            value_282 = local_t2p_l7337_6ba8584dee_266
                            if value_277 is not None:
                                raise value_277
                            value_278._cell(13).value = value_282
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_283 = local_t2p_l7324_7b59239125_0.get()
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(41.0)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_284, value_285)
                            value_287 = not (value_286)
                            if value_287:
                                _stmt_stack.append([])
                                try:
                                    value_288 = local_t2p_l7324_7b59239125_0.get()
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell("Unterminated group")
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_289, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    _roots.operands[0].append(value_291)
                                    return value_291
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
                                    value_292 = _Cell(15.0)
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = local_t2p_l7336_7d66dac51f_253
                                    if value_293:
                                        value_294 = 1.0
                                    else:
                                        value_294 = 0.0
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l7338_386ec58693_275
                                    if value_296 is None:
                                        raise PortableFault(1, None)
                                    value_297 = value_296.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = len(value_297.cells)
                                    value_299 = int(value_298) & ((1 << 64) - 1)
                                    value_300 = float(value_299)
                                    value_301 = value_300 + 1.0
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _roots.keep(_Vector([value_292, value_295, value_302], 3))
                                    local_t2p_l7339_be8c5a9905_303 = _roots.bind(_Cell(value_303))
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
                                value_305 = _roots.keep(local_t2p_l7339_be8c5a9905_303)
                                value_306 = value_305
                            local_t2p_l7340_3bc6b82cb2_306 = value_306
                            _roots.scopes[-1].append(local_t2p_l7340_3bc6b82cb2_306)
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
                            value_308 = local_t2p_l7340_3bc6b82cb2_306
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = local_t2p_l7338_386ec58693_275
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_309, value_311)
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
                            value_313 = local_t2p_l7340_3bc6b82cb2_306
                            if value_313 is None:
                                raise PortableFault(1, None)
                            value_314 = value_313.get()
                            _stmt_stack[-1].append(value_314)
                            value_315 = value_314.capacity
                            try:
                                value_314.cells.append(_Cell(0.0))
                                value_316 = len(value_314.cells)
                                value_314.capacity = value_315 if value_316 <= value_315 else max(value_316, max(1, value_315 * 2))
                                if value_314.capacity != value_315:
                                    value_314.owner = object()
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
                            value_317 = local_t2p_l7340_3bc6b82cb2_306
                            _roots.operands[0].append(value_317)
                            return value_317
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
                value_318 = local_t2p_l7324_7b59239125_0.get()
                if value_318 is None:
                    raise PortableFault(1, None)
                value_319 = value_318.get()
                value_320 = (value_319._fields[6].get() if value_319._addressed & (1 << 6) else value_319._fields[6])
                value_321 = value_320 + 1.0
                local_t2p_l7341_c89516fb78_321 = value_321
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_323 = _Vector([], 0)
                        local_t2p_l7342_26c75cb0ec_323 = _roots.bind(_Cell(value_323))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_325 = _roots.keep(local_t2p_l7342_26c75cb0ec_323)
                    value_326 = value_325
                local_t2p_l7343_227009da12_326 = _roots.bind(_Cell(value_326))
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
                value_328 = local_t2p_l7325_b72902eae5_4
                value_329 = value_328 == 40.0
                if value_329:
                    _stmt_stack.append([])
                    try:
                        value_330 = local_t2p_l7324_7b59239125_0.get()
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_4f482208d373.fn_t2p_rt_regexp_ts_group_12565____159926d96d(state, value_331)
                        _stmt_stack[-1].append(value_332)
                        local_t2p_l7343_227009da12_326.value = value_332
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
                        value_333 = local_t2p_l7325_b72902eae5_4
                        value_334 = value_333 == 46.0
                        if value_334:
                            try:
                                value_335 = None
                                try:
                                    value_337 = local_t2p_l7324_7b59239125_0.get()
                                    if value_337 is None:
                                        raise PortableFault(1, None)
                                    value_338 = value_337.get()
                                    value_336 = value_338
                                except PortableFault as value_339:
                                    value_335 = value_339
                                    value_336 = None
                                value_340 = local_t2p_l7324_7b59239125_0.get()
                                if value_340 is None:
                                    raise PortableFault(1, None)
                                value_341 = value_340.get()
                                value_342 = (value_341._fields[1].get() if value_341._addressed & (1 << 1) else value_341._fields[1])
                                value_343 = value_342 + 1.0
                                if value_335 is not None:
                                    raise value_335
                                value_336._cell(1).value = value_343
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
                                        value_344 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = local_t2p_l7324_7b59239125_0.get()
                                        _stmt_stack[-1].append(value_345)
                                        if value_345 is None:
                                            raise PortableFault(1, None)
                                        value_346 = value_345.get()
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = (value_346._fields[4].get() if value_346._addressed & (1 << 4) else value_346._fields[4])
                                        if value_347:
                                            value_348 = 1.0
                                        else:
                                            value_348 = 0.0
                                        value_349 = _Cell(value_348)
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = _roots.keep(_Vector([value_344, value_349], 2))
                                        local_t2p_l7344_a53074faa6_350 = _roots.bind(_Cell(value_350))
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
                                    value_352 = _roots.keep(local_t2p_l7344_a53074faa6_350)
                                    value_353 = value_352
                                local_t2p_l7343_227009da12_326.value = value_353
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
                                value_354 = local_t2p_l7325_b72902eae5_4
                                value_355 = value_354 == 91.0
                                if value_355:
                                    _stmt_stack.append([])
                                    try:
                                        value_356 = local_t2p_l7324_7b59239125_0.get()
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_charClass_20408____c16531b343(state, value_357)
                                        _stmt_stack[-1].append(value_358)
                                        local_t2p_l7343_227009da12_326.value = value_358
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
                                        value_359 = local_t2p_l7325_b72902eae5_4
                                        value_360 = value_359 == 92.0
                                        if value_360:
                                            def value_361():
                                                nonlocal local_t2p_l7325_b72902eae5_4, local_t2p_l7341_c89516fb78_321
                                                _stmt_stack.append([])
                                                try:
                                                    value_362 = local_t2p_l7324_7b59239125_0.get()
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_atomEscape_18727____c9c3276663(state, value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    local_t2p_l7343_227009da12_326.value = value_364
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
                                            value_361()
                                        else:
                                            def value_365():
                                                nonlocal local_t2p_l7325_b72902eae5_4, local_t2p_l7341_c89516fb78_321
                                                with _roots.heap.statement_context:
                                                    value_366 = local_t2p_l7325_b72902eae5_4
                                                    value_367 = value_366 == 42.0
                                                    value_368 = value_367
                                                    if not value_367:
                                                        value_369 = local_t2p_l7325_b72902eae5_4
                                                        value_370 = value_369 == 43.0
                                                        value_368 = value_370
                                                    value_371 = value_368
                                                    if not value_368:
                                                        value_372 = local_t2p_l7325_b72902eae5_4
                                                        value_373 = value_372 == 63.0
                                                        value_371 = value_373
                                                    if value_371:
                                                        with _roots.heap.statement_context:
                                                            value_374 = local_t2p_l7324_7b59239125_0.get()
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = _Cell(value_374)
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = _Cell("Nothing to repeat")
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_375, value_376)
                                                            _stmt_stack[-1].append(value_377)
                                                            _roots.operands[0].append(value_377)
                                                            return (value_377,)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_378 = local_t2p_l7325_b72902eae5_4
                                                            value_379 = value_378 == 123.0
                                                            if value_379:
                                                                with _roots.heap.statement_context:
                                                                    value_380 = local_t2p_l7324_7b59239125_0.get()
                                                                    _stmt_stack[-1].append(value_380)
                                                                    if value_380 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_381 = value_380.get()
                                                                    _stmt_stack[-1].append(value_381)
                                                                    value_382 = (value_381._fields[2].get() if value_381._addressed & (1 << 2) else value_381._fields[2])
                                                                    value_383 = value_382
                                                                    if not value_382:
                                                                        value_384 = local_t2p_l7324_7b59239125_0.get()
                                                                        _stmt_stack[-1].append(value_384)
                                                                        value_385 = _Cell(value_384)
                                                                        _stmt_stack[-1].append(value_385)
                                                                        value_386 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_quantifierAhead_6927____d6ff097759(state, value_385)
                                                                        value_383 = value_386
                                                                    if value_383:
                                                                        with _roots.heap.statement_context:
                                                                            value_387 = local_t2p_l7324_7b59239125_0.get()
                                                                            _stmt_stack[-1].append(value_387)
                                                                            value_388 = _Cell(value_387)
                                                                            _stmt_stack[-1].append(value_388)
                                                                            value_389 = local_t2p_l7324_7b59239125_0.get()
                                                                            _stmt_stack[-1].append(value_389)
                                                                            if value_389 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_390 = value_389.get()
                                                                            _stmt_stack[-1].append(value_390)
                                                                            value_391 = (value_390._fields[2].get() if value_390._addressed & (1 << 2) else value_390._fields[2])
                                                                            if value_391:
                                                                                value_392 = "Lone quantifier brackets"
                                                                            else:
                                                                                value_392 = "Nothing to repeat"
                                                                            value_393 = _Cell(value_392)
                                                                            _stmt_stack[-1].append(value_393)
                                                                            value_394 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_388, value_393)
                                                                            _stmt_stack[-1].append(value_394)
                                                                            _roots.operands[0].append(value_394)
                                                                            return (value_394,)
                                                                    else:
                                                                        pass
                                                                try:
                                                                    value_395 = None
                                                                    try:
                                                                        value_397 = local_t2p_l7324_7b59239125_0.get()
                                                                        if value_397 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_398 = value_397.get()
                                                                        value_396 = value_398
                                                                    except PortableFault as value_399:
                                                                        value_395 = value_399
                                                                        value_396 = None
                                                                    value_400 = local_t2p_l7324_7b59239125_0.get()
                                                                    if value_400 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_401 = value_400.get()
                                                                    value_402 = (value_401._fields[1].get() if value_401._addressed & (1 << 1) else value_401._fields[1])
                                                                    value_403 = value_402 + 1.0
                                                                    if value_395 is not None:
                                                                        raise value_395
                                                                    value_396._cell(1).value = value_403
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_404 = local_t2p_l7324_7b59239125_0.get()
                                                                    _stmt_stack[-1].append(value_404)
                                                                    value_405 = _Cell(value_404)
                                                                    _stmt_stack[-1].append(value_405)
                                                                    value_406 = local_t2p_l7325_b72902eae5_4
                                                                    value_407 = _Cell(value_406)
                                                                    _stmt_stack[-1].append(value_407)
                                                                    value_408 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_literal_13406____a9a5f1c050(state, value_405, value_407)
                                                                    _stmt_stack[-1].append(value_408)
                                                                    local_t2p_l7343_227009da12_326.value = value_408
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_409 = local_t2p_l7325_b72902eae5_4
                                                                    value_410 = value_409 == 41.0
                                                                    if value_410:
                                                                        with _roots.heap.statement_context:
                                                                            value_411 = local_t2p_l7324_7b59239125_0.get()
                                                                            _stmt_stack[-1].append(value_411)
                                                                            value_412 = _Cell(value_411)
                                                                            _stmt_stack[-1].append(value_412)
                                                                            value_413 = _Cell("Unmatched ')'")
                                                                            _stmt_stack[-1].append(value_413)
                                                                            value_414 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_412, value_413)
                                                                            _stmt_stack[-1].append(value_414)
                                                                            _roots.operands[0].append(value_414)
                                                                            return (value_414,)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_415 = local_t2p_l7325_b72902eae5_4
                                                                            value_416 = value_415 == 93.0
                                                                            value_417 = value_416
                                                                            if not value_416:
                                                                                value_418 = local_t2p_l7325_b72902eae5_4
                                                                                value_419 = value_418 == 125.0
                                                                                value_417 = value_419
                                                                            value_420 = value_417
                                                                            if value_417:
                                                                                value_421 = local_t2p_l7324_7b59239125_0.get()
                                                                                _stmt_stack[-1].append(value_421)
                                                                                if value_421 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_422 = value_421.get()
                                                                                _stmt_stack[-1].append(value_422)
                                                                                value_423 = (value_422._fields[2].get() if value_422._addressed & (1 << 2) else value_422._fields[2])
                                                                                value_420 = value_423
                                                                            if value_420:
                                                                                with _roots.heap.statement_context:
                                                                                    value_424 = local_t2p_l7324_7b59239125_0.get()
                                                                                    _stmt_stack[-1].append(value_424)
                                                                                    value_425 = _Cell(value_424)
                                                                                    _stmt_stack[-1].append(value_425)
                                                                                    value_426 = _Cell("Lone quantifier brackets")
                                                                                    _stmt_stack[-1].append(value_426)
                                                                                    value_427 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_425, value_426)
                                                                                    _stmt_stack[-1].append(value_427)
                                                                                    _roots.operands[0].append(value_427)
                                                                                    return (value_427,)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_428 = local_t2p_l7324_7b59239125_0.get()
                                                                                    _stmt_stack[-1].append(value_428)
                                                                                    value_429 = _Cell(value_428)
                                                                                    _stmt_stack[-1].append(value_429)
                                                                                    value_430 = local_t2p_l7324_7b59239125_0.get()
                                                                                    _stmt_stack[-1].append(value_430)
                                                                                    value_431 = _Cell(value_430)
                                                                                    _stmt_stack[-1].append(value_431)
                                                                                    value_432 = unit_5229676a188f.fn_t2p_rt_regexp_ts_sourceCodePoint_10022___0bf8d91572(state, value_431)
                                                                                    value_433 = _Cell(value_432)
                                                                                    _stmt_stack[-1].append(value_433)
                                                                                    value_434 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_literal_13406____a9a5f1c050(state, value_429, value_433)
                                                                                    _stmt_stack[-1].append(value_434)
                                                                                    local_t2p_l7343_227009da12_326.value = value_434
                                            _forwarded = value_365()
                                            if _forwarded is not None:
                                                return _forwarded[0]
            _stmt_stack.append([])
            try:
                value_435 = local_t2p_l7324_7b59239125_0.get()
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell(value_435)
                _stmt_stack[-1].append(value_436)
                value_437 = local_t2p_l7343_227009da12_326.get()
                _stmt_stack[-1].append(value_437)
                value_438 = _Cell(value_437)
                _stmt_stack[-1].append(value_438)
                value_439 = local_t2p_l7341_c89516fb78_321
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = unit_881de94e997a.fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0(state, value_436, value_438, value_440)
                _stmt_stack[-1].append(value_441)
                _roots.operands[0].append(value_441)
                return value_441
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

_linked_fn_t2p_rt_regexp_ts_simpleUpper_25102____2dc1195f09 = False
def fn_t2p_rt_regexp_ts_simpleUpper_25102____2dc1195f09(state, local_t2p_l7488_e9b42ede44_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_simpleUpper_25102____2dc1195f09"
    global _linked_fn_t2p_rt_regexp_ts_simpleUpper_25102____2dc1195f09, unit_de618a50001c
    if not _linked_fn_t2p_rt_regexp_ts_simpleUpper_25102____2dc1195f09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_regexp_ts_simpleUpper_25102____2dc1195f09 = True
    with state._heap.frame(state, (local_t2p_l7488_e9b42ede44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7488_e9b42ede44_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f(state, value_3, value_4)
                return value_5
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

_linked_fn_t2p_rt_regexp_ts_exec_39337____242a6161bb = False
def fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, local_t2p_l7643_64d97006eb_0, local_t2p_l7644_38db42d70d_1):
    "Generated function: fn_t2p_rt_regexp_ts_exec_39337____242a6161bb"
    global _linked_fn_t2p_rt_regexp_ts_exec_39337____242a6161bb, unit_4fb770ef35bb, unit_5229676a188f, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_regexp_ts_exec_39337____242a6161bb:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_regexp_ts_exec_39337____242a6161bb = True
    with state._heap.frame(state, (local_t2p_l7643_64d97006eb_0, local_t2p_l7644_38db42d70d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7643_64d97006eb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("exec")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7645_2a440978a9_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7645_2a440978a9_7)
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
                value_9 = local_t2p_l7645_2a440978a9_7
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_11)
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l7645_2a440978a9_7
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_5229676a188f.fn_t2p_rt_regexp_ts_isBuiltinExec_39779____d50add7f9b(state, value_16)
                    value_18 = not (value_17)
                    value_13 = value_18
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l7645_2a440978a9_7
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l7643_64d97006eb_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l7644_38db42d70d_1.get()
                                    value_26 = value_25
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_26,))
                                    value_28 = _Cell(value_27)
                                    value_29 = _Vector([value_28], 1)
                                    local_t2p_l7646_56ef597d7d_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l7646_56ef597d7d_29)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_21, value_24, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l7647_0fa9b49518_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l7647_0fa9b49518_34)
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
                            value_36 = local_t2p_l7647_0fa9b49518_34
                            value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                            value_38 = value_37 != 6
                            value_39 = value_38
                            if value_38:
                                value_40 = local_t2p_l7647_0fa9b49518_34
                                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                                value_42 = value_41 != 1
                                value_39 = value_42
                            if value_39:
                                _stmt_stack.append([])
                                try:
                                    value_43 = _Cell("RegExp exec method returned something other than an Object or null")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    _roots.operands[0].append(value_44)
                                    return value_44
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
                            value_45 = local_t2p_l7647_0fa9b49518_34
                            value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                            _roots.operands[0].append(value_46)
                            return value_46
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
                value_47 = local_t2p_l7643_64d97006eb_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7644_38db42d70d_1.get()
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469(state, value_49, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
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

def fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f(state, local_t2p_l7674_e914fd89d8_0, local_t2p_l7675_c69d61845e_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_flagTextHas_42287____890d496a8f"
    with state._heap.frame(state, (local_t2p_l7674_e914fd89d8_0, local_t2p_l7675_c69d61845e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l7674_e914fd89d8_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l7676_17fd8a7898_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l7676_17fd8a7898_6)
                    value_9 = value_8
                local_t2p_l7677_a1745ae14f_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7677_a1745ae14f_9)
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
                    local_t2p_l7678_c427a6daae_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l7678_c427a6daae_10
                            value_13 = local_t2p_l7677_a1745ae14f_9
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
                                value_20 = local_t2p_l7677_a1745ae14f_9
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l7678_c427a6daae_10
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
                                value_26 = local_t2p_l7675_c69d61845e_1.get()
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
                                value_28 = local_t2p_l7678_c427a6daae_10
                                value_29 = value_28 + 1.0
                                local_t2p_l7678_c427a6daae_10 = value_29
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

def fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6(state, local_t2p_l7795_a84dc68680_0):
    "Generated function: fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6"
    with state._heap.frame(state, (local_t2p_l7795_a84dc68680_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7795_a84dc68680_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_5 = capture0.get()
                        value_6 = _Cell(value_5)
                        return value_4(value_6)
                    return _Function(fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b), (state, capture0,))
                value_7 = _roots.keep(value_4(value_3))
                _roots.operands[0].append(value_7)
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

_linked_fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528 = False
def fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528(state, local_t2p_l7796_b851fa0fea_0, local_t2p_l7797_1e5e955939_1):
    "Generated function: fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528"
    global _linked_fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528, unit_881de94e997a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_fromArguments_53471____fbfdd8a528 = True
    with state._heap.frame(state, (local_t2p_l7796_b851fa0fea_0, local_t2p_l7797_1e5e955939_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7796_b851fa0fea_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l7796_b851fa0fea_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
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
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                local_t2p_l7798_09e3dd2783_16 = value_9
                _roots.scopes[-1].append(local_t2p_l7798_09e3dd2783_16)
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
                value_18 = local_t2p_l7796_b851fa0fea_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 > 1.0
                if value_23:
                    value_25 = local_t2p_l7796_b851fa0fea_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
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
                    value_29 = value_26.cells[value_28].get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_24 = value_30
                else:
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_31)
                    value_24 = value_31
                local_t2p_l7799_b3e0f2dfc6_31 = value_24
                _roots.scopes[-1].append(local_t2p_l7799_b3e0f2dfc6_31)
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
                value_33 = local_t2p_l7798_09e3dd2783_16
                value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                value_35 = value_34 == 6
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l7798_09e3dd2783_16
                    if value_37.tag != 6:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(0)
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                    _stmt_stack[-1].append(value_40)
                    value_42 = _storage._read_tag_798546d244897c(value_40, _stmt_stack[-1])
                    value_43 = value_42 == 22
                    value_36 = value_43
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l7798_09e3dd2783_16
                        value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_originalSource_33928____b40d5c8bf7(state, value_46)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l7799_b3e0f2dfc6_31
                        value_50 = _storage._read_tag_37f69ecb266d05(value_49, _roots.operands[-1])
                        value_51 = value_50 == 0
                        if value_51:
                            value_53 = local_t2p_l7798_09e3dd2783_16
                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_flagsOf_34991____8bf1482002(state, value_55)
                            value_52 = value_56
                        else:
                            value_57 = local_t2p_l7799_b3e0f2dfc6_31
                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_59)
                            value_52 = value_60
                        value_61 = _Cell(value_52)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_881de94e997a.fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, value_48, value_61)
                        _stmt_stack[-1].append(value_62)
                        _roots.operands[0].append(value_62)
                        return value_62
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
                value_63 = local_t2p_l7797_1e5e955939_1.get()
                if value_63:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l7798_09e3dd2783_16
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell("source")
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                            _stmt_stack[-1].append(value_68)
                            local_t2p_l7800_e2b5f36bfb_68 = value_68
                            _roots.scopes[-1].append(local_t2p_l7800_e2b5f36bfb_68)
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
                            value_70 = local_t2p_l7799_b3e0f2dfc6_31
                            value_71 = _storage._read_tag_37f69ecb266d05(value_70, _roots.operands[-1])
                            value_72 = value_71 == 0
                            if value_72:
                                value_74 = local_t2p_l7798_09e3dd2783_16
                                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell("flags")
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_76, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_73 = value_78
                            else:
                                value_79 = local_t2p_l7799_b3e0f2dfc6_31
                                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                _stmt_stack[-1].append(value_80)
                                value_73 = value_80
                            local_t2p_l7801_993a2b18a1_80 = value_73
                            _roots.scopes[-1].append(local_t2p_l7801_993a2b18a1_80)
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
                            value_82 = local_t2p_l7800_e2b5f36bfb_68
                            value_83 = _storage._read_tag_37f69ecb266d05(value_82, _roots.operands[-1])
                            value_84 = value_83 == 0
                            if value_84:
                                value_85 = ""
                            else:
                                value_86 = local_t2p_l7800_e2b5f36bfb_68
                                value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_88)
                                value_85 = value_89
                            value_90 = _Cell(value_85)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l7801_993a2b18a1_80
                            value_92 = _storage._read_tag_37f69ecb266d05(value_91, _roots.operands[-1])
                            value_93 = value_92 == 0
                            if value_93:
                                value_94 = ""
                            else:
                                value_95 = local_t2p_l7801_993a2b18a1_80
                                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_97)
                                value_94 = value_98
                            value_99 = _Cell(value_94)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_881de94e997a.fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, value_90, value_99)
                            _stmt_stack[-1].append(value_100)
                            _roots.operands[0].append(value_100)
                            return value_100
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
                value_101 = local_t2p_l7798_09e3dd2783_16
                value_102 = _storage._read_tag_37f69ecb266d05(value_101, _roots.operands[-1])
                value_103 = value_102 == 0
                if value_103:
                    value_104 = ""
                else:
                    value_105 = local_t2p_l7798_09e3dd2783_16
                    value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                    _stmt_stack[-1].append(value_106)
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_107)
                    value_104 = value_108
                value_109 = _Cell(value_104)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l7799_b3e0f2dfc6_31
                value_111 = _storage._read_tag_37f69ecb266d05(value_110, _roots.operands[-1])
                value_112 = value_111 == 0
                if value_112:
                    value_113 = ""
                else:
                    value_114 = local_t2p_l7799_b3e0f2dfc6_31
                    value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                    _stmt_stack[-1].append(value_115)
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_116)
                    value_113 = value_117
                value_118 = _Cell(value_113)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_881de94e997a.fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, value_109, value_118)
                _stmt_stack[-1].append(value_119)
                _roots.operands[0].append(value_119)
                return value_119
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132 = False
def fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132, unit_4f482208d373, unit_5a6dc32cde16, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_regexp_ts_t2p_top_58017____2480f35132 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("split")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.split]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2, invoke, clone, state._function_code(unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_2, value_5, value_12, value_13, value_14, value_15)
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

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b(state, local_t2p_l7816_9ff81381ff_0, local_t2p_l7817_841fe28608_1, local_t2p_l7818_121f081b6e_2):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b, unit_5a6dc32cde16, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_52810____fe311dd83b = True
    with state._heap.frame(state, (local_t2p_l7816_9ff81381ff_0, local_t2p_l7817_841fe28608_1, local_t2p_l7818_121f081b6e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7817_841fe28608_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 6
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l7817_841fe28608_1.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 6:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    value_10 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _reference_identity(value_9) == _reference_identity(value_10)
                    value_7 = value_11
                if value_7:
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l7817_841fe28608_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 != 6
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l7817_841fe28608_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17.tag != 6:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                    _stmt_stack[-1].append(value_20)
                    value_22 = _storage._read_tag_798546d244897c(value_20, _stmt_stack[-1])
                    value_23 = value_22 != 22
                    value_16 = value_23
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l7816_9ff81381ff_0.get()
                        value_25 = value_24 == "g"
                        if value_25:
                            value_26 = "global"
                        else:
                            value_27 = local_t2p_l7816_9ff81381ff_0.get()
                            value_28 = value_27 == "i"
                            if value_28:
                                value_29 = "ignoreCase"
                            else:
                                value_30 = local_t2p_l7816_9ff81381ff_0.get()
                                value_31 = value_30 == "m"
                                if value_31:
                                    value_32 = "multiline"
                                else:
                                    value_33 = local_t2p_l7816_9ff81381ff_0.get()
                                    value_34 = value_33 == "s"
                                    if value_34:
                                        value_35 = "dotAll"
                                    else:
                                        value_36 = local_t2p_l7816_9ff81381ff_0.get()
                                        value_37 = value_36 == "u"
                                        if value_37:
                                            value_38 = "unicode"
                                        else:
                                            value_39 = local_t2p_l7816_9ff81381ff_0.get()
                                            value_40 = value_39 == "y"
                                            if value_40:
                                                value_41 = "sticky"
                                            else:
                                                value_42 = local_t2p_l7816_9ff81381ff_0.get()
                                                value_43 = value_42 == "d"
                                                if value_43:
                                                    value_44 = "hasIndices"
                                                else:
                                                    value_44 = "unicodeSets"
                                                value_41 = value_44
                                            value_38 = value_41
                                        value_35 = value_38
                                    value_32 = value_35
                                value_29 = value_32
                            value_26 = value_29
                        local_t2p_l7819_1be0237220_44 = value_26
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
                        value_46 = local_t2p_l7819_1be0237220_44
                        value_47 = "RegExp.prototype." + value_46
                        value_48 = value_47 + " getter called on non-RegExp object"
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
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
                value_51 = local_t2p_l7817_841fe28608_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7816_9ff81381ff_0.get()
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_hasFlag_35174____3197afb69e(state, value_53, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                _roots.operands[0].append(value_58)
                return value_58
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_55902_done___in_37d2d8392f = False
def fn_t2p_rt_regexp_ts_t2p_top_55902_done___in_37d2d8392f(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_55902_done___in_37d2d8392f"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_55902_done___in_37d2d8392f, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_55902_done___in_37d2d8392f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_top_55902_done___in_37d2d8392f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_55902____0b226dddcd(state)
                return value_1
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_5c2caef450 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_builtinExec_39724___ini_9c7af5ef5a(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_6ffce2b5f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca(state)
                return value_1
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_1443d8775a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_57443_done___in_1f60604068(state)
                return value_1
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
