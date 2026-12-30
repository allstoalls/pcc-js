# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758 = False
def fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758"
    global _linked_fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758, unit_ac73ed8aef22, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l26_3953cfda15_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l26_3953cfda15_4)
                    value_7 = value_6
                local_t2p_l27_bbe1d21ecf_7 = value_7
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_7)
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
                value_9 = local_t2p_l24_80c640f929_1.get()
                local_t2p_l28_fa5f01525c_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_11 = local_t2p_l28_fa5f01525c_9
                        value_12 = local_t2p_l25_e68f9c066f_2.get()
                        value_13 = value_11 < value_12
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        try:
                            value_15 = local_t2p_l23_70c7383ef8_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = local_t2p_l28_fa5f01525c_9
                            value_20 = value_19
                            if math.isnan(value_20):
                                value_20 = 0
                            elif math.isinf(value_20):
                                value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                            else:
                                value_20 = int(value_20)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            if value_21 < 0 or value_21 >= len(value_18.cells):
                                raise PortableFault(1, None)
                            value_22 = value_18.cells[value_21].get()
                            local_t2p_l29_4c5d1997b2_22 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_24 = local_t2p_l28_fa5f01525c_9
                            value_25 = value_24 + 1.0
                            local_t2p_l28_fa5f01525c_9 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_26 = local_t2p_l29_4c5d1997b2_22
                            value_27 = value_26 == 92.0
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l28_fa5f01525c_9
                                    value_29 = local_t2p_l25_e68f9c066f_2.get()
                                    value_30 = value_28 >= value_29
                                    value_31 = value_30
                                    if not value_30:
                                        value_32 = local_t2p_l23_70c7383ef8_0.get()
                                        _stmt_stack[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                        _stmt_stack[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l28_fa5f01525c_9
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
                                        value_39 = value_35.cells[value_38].get()
                                        value_40 = value_39 != 117.0
                                        value_31 = value_40
                                    if value_31:
                                        def value_41():
                                            nonlocal local_t2p_l28_fa5f01525c_9, local_t2p_l29_4c5d1997b2_22
                                            _stmt_stack.append([])
                                            try:
                                                value_42 = local_t2p_l23_70c7383ef8_0.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell("Invalid capture group name")
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_43, value_44)
                                                _stmt_stack[-1].append(value_45)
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
                                                return ("",)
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
                                        _forwarded = value_41()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_46 = local_t2p_l28_fa5f01525c_9
                                    value_47 = value_46 + 1.0
                                    local_t2p_l28_fa5f01525c_9 = value_47
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l29_4c5d1997b2_22 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_48 = local_t2p_l28_fa5f01525c_9
                                    value_49 = local_t2p_l25_e68f9c066f_2.get()
                                    value_50 = value_48 < value_49
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l23_70c7383ef8_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                                        _stmt_stack[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l28_fa5f01525c_9
                                        value_57 = value_56
                                        if math.isnan(value_57):
                                            value_57 = 0
                                        elif math.isinf(value_57):
                                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                        else:
                                            value_57 = int(value_57)
                                        value_58 = int(value_57) & ((1 << 64) - 1)
                                        if value_58 < 0 or value_58 >= len(value_55.cells):
                                            raise PortableFault(1, None)
                                        value_59 = value_55.cells[value_58].get()
                                        value_60 = value_59 == 123.0
                                        value_51 = value_60
                                    if value_51:
                                        def value_61():
                                            nonlocal local_t2p_l28_fa5f01525c_9, local_t2p_l29_4c5d1997b2_22
                                            try:
                                                value_62 = local_t2p_l28_fa5f01525c_9
                                                value_63 = value_62 + 1.0
                                                local_t2p_l28_fa5f01525c_9 = value_63
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_64 = local_t2p_l28_fa5f01525c_9
                                                local_t2p_l30_f4b3324412_64 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l28_fa5f01525c_9
                                                        value_67 = local_t2p_l25_e68f9c066f_2.get()
                                                        value_68 = value_66 < value_67
                                                        value_69 = value_68
                                                        if value_68:
                                                            value_70 = local_t2p_l23_70c7383ef8_0.get()
                                                            _stmt_stack[-1].append(value_70)
                                                            if value_70 is None:
                                                                raise PortableFault(1, None)
                                                            value_71 = value_70.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                                            _stmt_stack[-1].append(value_72)
                                                            if value_72 is None:
                                                                raise PortableFault(1, None)
                                                            value_73 = value_72.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = local_t2p_l28_fa5f01525c_9
                                                            value_75 = value_74
                                                            if math.isnan(value_75):
                                                                value_75 = 0
                                                            elif math.isinf(value_75):
                                                                value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                                            else:
                                                                value_75 = int(value_75)
                                                            value_76 = int(value_75) & ((1 << 64) - 1)
                                                            if value_76 < 0 or value_76 >= len(value_73.cells):
                                                                raise PortableFault(1, None)
                                                            value_77 = value_73.cells[value_76].get()
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_78)
                                                            value_69 = value_79
                                                        value_80 = value_69
                                                    if not value_80:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_81 = local_t2p_l29_4c5d1997b2_22
                                                            value_82 = value_81 * 16.0
                                                            value_83 = local_t2p_l23_70c7383ef8_0.get()
                                                            _stmt_stack[-1].append(value_83)
                                                            if value_83 is None:
                                                                raise PortableFault(1, None)
                                                            value_84 = value_83.get()
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                                            _stmt_stack[-1].append(value_85)
                                                            if value_85 is None:
                                                                raise PortableFault(1, None)
                                                            value_86 = value_85.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = local_t2p_l28_fa5f01525c_9
                                                            value_88 = value_87
                                                            if math.isnan(value_88):
                                                                value_88 = 0
                                                            elif math.isinf(value_88):
                                                                value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                                            else:
                                                                value_88 = int(value_88)
                                                            value_89 = int(value_88) & ((1 << 64) - 1)
                                                            if value_89 < 0 or value_89 >= len(value_86.cells):
                                                                raise PortableFault(1, None)
                                                            value_90 = value_86.cells[value_89].get()
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_91)
                                                            value_93 = value_82 + value_92
                                                            local_t2p_l29_4c5d1997b2_22 = value_93
                                                        try:
                                                            value_94 = local_t2p_l28_fa5f01525c_9
                                                            value_95 = value_94 + 1.0
                                                            local_t2p_l28_fa5f01525c_9 = value_95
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
                                            with _roots.heap.statement_context:
                                                value_96 = local_t2p_l28_fa5f01525c_9
                                                value_97 = local_t2p_l30_f4b3324412_64
                                                value_98 = value_96 == value_97
                                                value_99 = value_98
                                                if not value_98:
                                                    value_100 = local_t2p_l28_fa5f01525c_9
                                                    value_101 = local_t2p_l25_e68f9c066f_2.get()
                                                    value_102 = value_100 >= value_101
                                                    value_99 = value_102
                                                value_103 = value_99
                                                if not value_99:
                                                    value_104 = local_t2p_l23_70c7383ef8_0.get()
                                                    _stmt_stack[-1].append(value_104)
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                                                    _stmt_stack[-1].append(value_106)
                                                    if value_106 is None:
                                                        raise PortableFault(1, None)
                                                    value_107 = value_106.get()
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l28_fa5f01525c_9
                                                    value_109 = value_108
                                                    if math.isnan(value_109):
                                                        value_109 = 0
                                                    elif math.isinf(value_109):
                                                        value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                    else:
                                                        value_109 = int(value_109)
                                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                                    if value_110 < 0 or value_110 >= len(value_107.cells):
                                                        raise PortableFault(1, None)
                                                    value_111 = value_107.cells[value_110].get()
                                                    value_112 = value_111 != 125.0
                                                    value_103 = value_112
                                                value_113 = value_103
                                                if not value_103:
                                                    value_114 = local_t2p_l29_4c5d1997b2_22
                                                    value_115 = value_114 > 1114111.0
                                                    value_113 = value_115
                                                if value_113:
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l23_70c7383ef8_0.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell("Invalid capture group name")
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_117, value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.statement_context:
                                                        return ("",)
                                                else:
                                                    pass
                                            try:
                                                value_120 = local_t2p_l28_fa5f01525c_9
                                                value_121 = value_120 + 1.0
                                                local_t2p_l28_fa5f01525c_9 = value_121
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_61()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_122():
                                            nonlocal local_t2p_l28_fa5f01525c_9, local_t2p_l29_4c5d1997b2_22
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l31_c45a39a612_122 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_124 = local_t2p_l31_c45a39a612_122
                                                            value_125 = value_124 < 4.0
                                                            value_126 = value_125
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_126:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_127 = local_t2p_l28_fa5f01525c_9
                                                                value_128 = local_t2p_l25_e68f9c066f_2.get()
                                                                value_129 = value_127 >= value_128
                                                                value_130 = value_129
                                                                if not value_129:
                                                                    value_131 = local_t2p_l23_70c7383ef8_0.get()
                                                                    _stmt_stack[-1].append(value_131)
                                                                    if value_131 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_132 = value_131.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                                                                    _stmt_stack[-1].append(value_133)
                                                                    if value_133 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_134 = value_133.get()
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = local_t2p_l28_fa5f01525c_9
                                                                    value_136 = value_135
                                                                    if math.isnan(value_136):
                                                                        value_136 = 0
                                                                    elif math.isinf(value_136):
                                                                        value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                                                                    else:
                                                                        value_136 = int(value_136)
                                                                    value_137 = int(value_136) & ((1 << 64) - 1)
                                                                    if value_137 < 0 or value_137 >= len(value_134.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_138 = value_134.cells[value_137].get()
                                                                    value_139 = _Cell(value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_139)
                                                                    value_141 = not (value_140)
                                                                    value_130 = value_141
                                                                if value_130:
                                                                    with _roots.heap.statement_context:
                                                                        value_142 = local_t2p_l23_70c7383ef8_0.get()
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = _Cell("Invalid capture group name")
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_143, value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                    with _roots.heap.statement_context:
                                                                        return ("",)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_146 = local_t2p_l29_4c5d1997b2_22
                                                                value_147 = value_146 * 16.0
                                                                value_148 = local_t2p_l23_70c7383ef8_0.get()
                                                                _stmt_stack[-1].append(value_148)
                                                                if value_148 is None:
                                                                    raise PortableFault(1, None)
                                                                value_149 = value_148.get()
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
                                                                _stmt_stack[-1].append(value_150)
                                                                if value_150 is None:
                                                                    raise PortableFault(1, None)
                                                                value_151 = value_150.get()
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = local_t2p_l28_fa5f01525c_9
                                                                value_153 = value_152
                                                                if math.isnan(value_153):
                                                                    value_153 = 0
                                                                elif math.isinf(value_153):
                                                                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                                                else:
                                                                    value_153 = int(value_153)
                                                                value_154 = int(value_153) & ((1 << 64) - 1)
                                                                if value_154 < 0 or value_154 >= len(value_151.cells):
                                                                    raise PortableFault(1, None)
                                                                value_155 = value_151.cells[value_154].get()
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_156)
                                                                value_158 = value_147 + value_157
                                                                local_t2p_l29_4c5d1997b2_22 = value_158
                                                            try:
                                                                value_159 = local_t2p_l28_fa5f01525c_9
                                                                value_160 = value_159 + 1.0
                                                                local_t2p_l28_fa5f01525c_9 = value_160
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
                                                            try:
                                                                value_161 = local_t2p_l31_c45a39a612_122
                                                                value_162 = value_161 + 1.0
                                                                local_t2p_l31_c45a39a612_122 = value_162
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        _forwarded = value_122()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_163 = local_t2p_l29_4c5d1997b2_22
                            value_164 = value_163 > 127.0
                            if value_164:
                                _stmt_stack.append([])
                                try:
                                    value_165 = _Cell("t2p: non-ASCII regular expression group identifiers are not translated yet")
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_165)
                                    _stmt_stack[-1].append(value_166)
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
                            value_167 = local_t2p_l29_4c5d1997b2_22
                            value_168 = value_167 >= 65.0
                            value_169 = value_168
                            if value_168:
                                value_170 = local_t2p_l29_4c5d1997b2_22
                                value_171 = value_170 <= 90.0
                                value_169 = value_171
                            value_172 = value_169
                            if not value_169:
                                value_173 = local_t2p_l29_4c5d1997b2_22
                                value_174 = value_173 >= 97.0
                                value_175 = value_174
                                if value_174:
                                    value_176 = local_t2p_l29_4c5d1997b2_22
                                    value_177 = value_176 <= 122.0
                                    value_175 = value_177
                                value_172 = value_175
                            value_178 = value_172
                            if not value_172:
                                value_179 = local_t2p_l29_4c5d1997b2_22
                                value_180 = value_179 == 36.0
                                value_178 = value_180
                            value_181 = value_178
                            if not value_178:
                                value_182 = local_t2p_l29_4c5d1997b2_22
                                value_183 = value_182 == 95.0
                                value_181 = value_183
                            local_t2p_l32_adacdc6612_183 = value_181
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_185 = local_t2p_l32_adacdc6612_183
                            value_186 = not (value_185)
                            value_187 = value_186
                            if value_186:
                                value_188 = local_t2p_l27_bbe1d21ecf_7
                                if value_188 is None:
                                    raise PortableFault(1, None)
                                value_189 = value_188.get()
                                _stmt_stack[-1].append(value_189)
                                value_190 = len(value_189.cells)
                                value_191 = int(value_190) & ((1 << 64) - 1)
                                value_192 = float(value_191)
                                value_193 = value_192 > 0.0
                                value_194 = value_193
                                if value_193:
                                    value_195 = local_t2p_l29_4c5d1997b2_22
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isDigit_3990____a093261246(state, value_196)
                                    value_194 = value_197
                                value_198 = not (value_194)
                                value_187 = value_198
                            if value_187:
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l23_70c7383ef8_0.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell("Invalid capture group name")
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_200, value_201)
                                    _stmt_stack[-1].append(value_202)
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
                            value_203 = local_t2p_l27_bbe1d21ecf_7
                            if value_203 is None:
                                raise PortableFault(1, None)
                            value_204 = value_203.get()
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l29_4c5d1997b2_22
                            value_206 = value_204.capacity
                            try:
                                value_204.cells.append(_Cell(value_205))
                                value_207 = len(value_204.cells)
                                value_204.capacity = value_206 if value_207 <= value_206 else max(value_207, max(1, value_206 * 2))
                                if value_204.capacity != value_206:
                                    value_204.owner = object()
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
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l27_bbe1d21ecf_7
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208.get()
                _stmt_stack[-1].append(value_209)
                value_210 = len(value_209.cells)
                value_211 = int(value_210) & ((1 << 64) - 1)
                value_212 = float(value_211)
                value_213 = value_212 == 0.0
                if value_213:
                    _stmt_stack.append([])
                    try:
                        value_214 = local_t2p_l23_70c7383ef8_0.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("Invalid capture group name")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_215, value_216)
                        _stmt_stack[-1].append(value_217)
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
                value_218 = local_t2p_l27_bbe1d21ecf_7
                if value_218 is None:
                    raise PortableFault(1, None)
                value_219 = value_218.get()
                _stmt_stack[-1].append(value_219)
                value_220 = 0.0
                if math.isnan(value_220):
                    value_220 = 0
                elif math.isinf(value_220):
                    value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                else:
                    value_220 = int(value_220)
                value_221 = int(value_220) & ((1 << 64) - 1)
                value_222 = local_t2p_l27_bbe1d21ecf_7
                if value_222 is None:
                    raise PortableFault(1, None)
                value_223 = value_222.get()
                _stmt_stack[-1].append(value_223)
                value_224 = len(value_223.cells)
                value_225 = int(value_224) & ((1 << 64) - 1)
                value_226 = float(value_225)
                value_227 = value_226
                if math.isnan(value_227):
                    value_227 = 0
                elif math.isinf(value_227):
                    value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                else:
                    value_227 = int(value_227)
                value_228 = int(value_227) & ((1 << 64) - 1)
                if value_221 < 0 or value_228 < value_221 or value_228 > len(value_219.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_229 = _roots.keep(bytearray())
                for value_230 in range(value_221, value_228):
                    value_231 = _roots.keep(value_219.cells[value_230].get())
                    if not (0 <= value_231 <= 65535) or int(value_231) != value_231:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_232 = int(value_231)
                    value_229.append(value_232 & 255)
                    value_229.append(value_232 >> 8)
                try:
                    value_233 = value_229.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_233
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

def fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60(state, local_t2p_l258_e93f55970c_0):
    "Generated function: fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60"
    with state._heap.frame(state, (local_t2p_l258_e93f55970c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l259_a965fa378c_1 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l260_14554628c3_2 = 2.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l260_14554628c3_2
                            value_5 = local_t2p_l258_e93f55970c_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                            if value_10:
                                value_12 = local_t2p_l259_a965fa378c_1
                                value_11 = value_12
                            value_13 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            try:
                                value_14 = local_t2p_l258_e93f55970c_0.get()
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                value_16 = local_t2p_l260_14554628c3_2
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                value_20 = local_t2p_l258_e93f55970c_0.get()
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                value_22 = local_t2p_l260_14554628c3_2
                                value_23 = value_22 - 1.0
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_21.cells[value_25].get()
                                value_27 = value_26 + 1.0
                                value_28 = value_19 > value_27
                                local_t2p_l259_a965fa378c_1 = value_28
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
                            try:
                                value_29 = local_t2p_l260_14554628c3_2
                                value_30 = value_29 + 2.0
                                local_t2p_l260_14554628c3_2 = value_30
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
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l259_a965fa378c_1
                if value_31:
                    try:
                        value_32 = local_t2p_l258_e93f55970c_0.get()
                        _roots.operands[0].append(value_32)
                        return value_32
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
                        value_33 = _Vector([], 0)
                        local_t2p_l261_2cf8e99793_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l261_2cf8e99793_33)
                    value_36 = value_35
                local_t2p_l262_1a84a42345_36 = _roots.bind(_Cell(value_36))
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
                        value_38 = _Vector([], 0)
                        local_t2p_l263_8a9df07565_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l263_8a9df07565_38)
                    value_41 = value_40
                local_t2p_l264_f5e4a8caf5_41 = _roots.bind(_Cell(value_41))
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
                try:
                    local_t2p_l265_b22032509d_42 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_44 = local_t2p_l265_b22032509d_42
                            value_45 = local_t2p_l258_e93f55970c_0.get()
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            value_47 = len(value_46.cells)
                            value_48 = int(value_47) & ((1 << 64) - 1)
                            value_49 = float(value_48)
                            value_50 = value_44 < value_49
                            value_51 = value_50
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_51:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l262_1a84a42345_36.get()
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                value_54 = len(value_53.cells)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                value_56 = float(value_55)
                                local_t2p_l266_fee92970db_56 = value_56
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_58 = local_t2p_l266_fee92970db_56
                                        value_59 = value_58 > 0.0
                                        value_60 = value_59
                                        if value_59:
                                            value_61 = local_t2p_l262_1a84a42345_36.get()
                                            if value_61 is None:
                                                raise PortableFault(1, None)
                                            value_62 = value_61.get()
                                            value_63 = local_t2p_l266_fee92970db_56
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
                                            value_68 = local_t2p_l258_e93f55970c_0.get()
                                            if value_68 is None:
                                                raise PortableFault(1, None)
                                            value_69 = value_68.get()
                                            value_70 = local_t2p_l265_b22032509d_42
                                            value_71 = value_70
                                            if math.isnan(value_71):
                                                value_71 = 0
                                            elif math.isinf(value_71):
                                                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                            else:
                                                value_71 = int(value_71)
                                            value_72 = int(value_71) & ((1 << 64) - 1)
                                            if value_72 < 0 or value_72 >= len(value_69.cells):
                                                raise PortableFault(1, None)
                                            value_73 = value_69.cells[value_72].get()
                                            value_74 = value_67 > value_73
                                            value_60 = value_74
                                        value_75 = value_60
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_75:
                                        break
                                    try:
                                        def value_76():
                                            nonlocal local_t2p_l259_a965fa378c_1, local_t2p_l265_b22032509d_42, local_t2p_l266_fee92970db_56
                                            try:
                                                value_77 = local_t2p_l266_fee92970db_56
                                                value_78 = value_77 - 1.0
                                                local_t2p_l266_fee92970db_56 = value_78
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_76()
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
                                value_79 = local_t2p_l262_1a84a42345_36.get()
                                _stmt_stack[-1].append(value_79)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = value_80.capacity
                                try:
                                    value_80.cells.append(_Cell(0.0))
                                    value_82 = len(value_80.cells)
                                    value_80.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                    if value_80.capacity != value_81:
                                        value_80.owner = object()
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
                                value_83 = local_t2p_l264_f5e4a8caf5_41.get()
                                _stmt_stack[-1].append(value_83)
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_84.capacity
                                try:
                                    value_84.cells.append(_Cell(0.0))
                                    value_86 = len(value_84.cells)
                                    value_84.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                                    if value_84.capacity != value_85:
                                        value_84.owner = object()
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
                            with _roots.heap.statement_context:
                                try:
                                    value_87 = local_t2p_l262_1a84a42345_36.get()
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87.get()
                                    value_89 = len(value_88.cells)
                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                    value_91 = float(value_90)
                                    value_92 = value_91 - 1.0
                                    local_t2p_l267_652bd99482_92 = value_92
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_94 = local_t2p_l267_652bd99482_92
                                            value_95 = local_t2p_l266_fee92970db_56
                                            value_96 = value_94 > value_95
                                            value_97 = value_96
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_97:
                                            break
                                        try:
                                            def value_98():
                                                nonlocal local_t2p_l259_a965fa378c_1, local_t2p_l265_b22032509d_42, local_t2p_l266_fee92970db_56, local_t2p_l267_652bd99482_92
                                                try:
                                                    value_99 = None
                                                    try:
                                                        value_101 = local_t2p_l262_1a84a42345_36.get()
                                                        if value_101 is None:
                                                            raise PortableFault(1, None)
                                                        value_102 = value_101.get()
                                                        value_100 = value_102
                                                    except PortableFault as value_103:
                                                        value_99 = value_103
                                                        value_100 = None
                                                    value_104 = local_t2p_l267_652bd99482_92
                                                    value_105 = value_104
                                                    if math.isnan(value_105):
                                                        value_105 = 0
                                                    elif math.isinf(value_105):
                                                        value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                    else:
                                                        value_105 = int(value_105)
                                                    value_106 = int(value_105) & ((1 << 64) - 1)
                                                    value_107 = local_t2p_l262_1a84a42345_36.get()
                                                    if value_107 is None:
                                                        raise PortableFault(1, None)
                                                    value_108 = value_107.get()
                                                    value_109 = local_t2p_l267_652bd99482_92
                                                    value_110 = value_109 - 1.0
                                                    value_111 = value_110
                                                    if math.isnan(value_111):
                                                        value_111 = 0
                                                    elif math.isinf(value_111):
                                                        value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                                    else:
                                                        value_111 = int(value_111)
                                                    value_112 = int(value_111) & ((1 << 64) - 1)
                                                    if value_112 < 0 or value_112 >= len(value_108.cells):
                                                        raise PortableFault(1, None)
                                                    value_113 = value_108.cells[value_112].get()
                                                    if value_99 is not None:
                                                        raise value_99
                                                    if value_106 < 0 or value_106 >= len(value_100.cells):
                                                        raise PortableFault(1, None)
                                                    value_100.cells[value_106].value = value_113
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_114 = None
                                                    try:
                                                        value_116 = local_t2p_l264_f5e4a8caf5_41.get()
                                                        if value_116 is None:
                                                            raise PortableFault(1, None)
                                                        value_117 = value_116.get()
                                                        value_115 = value_117
                                                    except PortableFault as value_118:
                                                        value_114 = value_118
                                                        value_115 = None
                                                    value_119 = local_t2p_l267_652bd99482_92
                                                    value_120 = value_119
                                                    if math.isnan(value_120):
                                                        value_120 = 0
                                                    elif math.isinf(value_120):
                                                        value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                                                    else:
                                                        value_120 = int(value_120)
                                                    value_121 = int(value_120) & ((1 << 64) - 1)
                                                    value_122 = local_t2p_l264_f5e4a8caf5_41.get()
                                                    if value_122 is None:
                                                        raise PortableFault(1, None)
                                                    value_123 = value_122.get()
                                                    value_124 = local_t2p_l267_652bd99482_92
                                                    value_125 = value_124 - 1.0
                                                    value_126 = value_125
                                                    if math.isnan(value_126):
                                                        value_126 = 0
                                                    elif math.isinf(value_126):
                                                        value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                    else:
                                                        value_126 = int(value_126)
                                                    value_127 = int(value_126) & ((1 << 64) - 1)
                                                    if value_127 < 0 or value_127 >= len(value_123.cells):
                                                        raise PortableFault(1, None)
                                                    value_128 = value_123.cells[value_127].get()
                                                    if value_114 is not None:
                                                        raise value_114
                                                    if value_121 < 0 or value_121 >= len(value_115.cells):
                                                        raise PortableFault(1, None)
                                                    value_115.cells[value_121].value = value_128
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_98()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_129():
                                                nonlocal local_t2p_l259_a965fa378c_1, local_t2p_l265_b22032509d_42, local_t2p_l266_fee92970db_56, local_t2p_l267_652bd99482_92
                                                try:
                                                    value_130 = local_t2p_l267_652bd99482_92
                                                    value_131 = value_130 - 1.0
                                                    local_t2p_l267_652bd99482_92 = value_131
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_129()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_132 = None
                                try:
                                    value_134 = local_t2p_l262_1a84a42345_36.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_133 = value_135
                                except PortableFault as value_136:
                                    value_132 = value_136
                                    value_133 = None
                                value_137 = local_t2p_l266_fee92970db_56
                                value_138 = value_137
                                if math.isnan(value_138):
                                    value_138 = 0
                                elif math.isinf(value_138):
                                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                else:
                                    value_138 = int(value_138)
                                value_139 = int(value_138) & ((1 << 64) - 1)
                                value_140 = local_t2p_l258_e93f55970c_0.get()
                                if value_140 is None:
                                    raise PortableFault(1, None)
                                value_141 = value_140.get()
                                value_142 = local_t2p_l265_b22032509d_42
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
                                value_145 = value_141.cells[value_144].get()
                                if value_132 is not None:
                                    raise value_132
                                if value_139 < 0 or value_139 >= len(value_133.cells):
                                    raise PortableFault(1, None)
                                value_133.cells[value_139].value = value_145
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_146 = None
                                try:
                                    value_148 = local_t2p_l264_f5e4a8caf5_41.get()
                                    if value_148 is None:
                                        raise PortableFault(1, None)
                                    value_149 = value_148.get()
                                    value_147 = value_149
                                except PortableFault as value_150:
                                    value_146 = value_150
                                    value_147 = None
                                value_151 = local_t2p_l266_fee92970db_56
                                value_152 = value_151
                                if math.isnan(value_152):
                                    value_152 = 0
                                elif math.isinf(value_152):
                                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                                else:
                                    value_152 = int(value_152)
                                value_153 = int(value_152) & ((1 << 64) - 1)
                                value_154 = local_t2p_l258_e93f55970c_0.get()
                                if value_154 is None:
                                    raise PortableFault(1, None)
                                value_155 = value_154.get()
                                value_156 = local_t2p_l265_b22032509d_42
                                value_157 = value_156 + 1.0
                                value_158 = value_157
                                if math.isnan(value_158):
                                    value_158 = 0
                                elif math.isinf(value_158):
                                    value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                                else:
                                    value_158 = int(value_158)
                                value_159 = int(value_158) & ((1 << 64) - 1)
                                if value_159 < 0 or value_159 >= len(value_155.cells):
                                    raise PortableFault(1, None)
                                value_160 = value_155.cells[value_159].get()
                                if value_146 is not None:
                                    raise value_146
                                if value_153 < 0 or value_153 >= len(value_147.cells):
                                    raise PortableFault(1, None)
                                value_147.cells[value_153].value = value_160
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
                            try:
                                value_161 = local_t2p_l265_b22032509d_42
                                value_162 = value_161 + 2.0
                                local_t2p_l265_b22032509d_42 = value_162
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_163 = _Vector([], 0)
                        local_t2p_l268_7121389634_163 = _roots.bind(_Cell(value_163))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = _roots.keep(local_t2p_l268_7121389634_163)
                    value_166 = value_165
                local_t2p_l269_2fffba3d24_166 = _roots.bind(_Cell(value_166))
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
                try:
                    local_t2p_l270_e75ef8568a_167 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_169 = local_t2p_l270_e75ef8568a_167
                            value_170 = local_t2p_l262_1a84a42345_36.get()
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            value_172 = len(value_171.cells)
                            value_173 = int(value_172) & ((1 << 64) - 1)
                            value_174 = float(value_173)
                            value_175 = value_169 < value_174
                            value_176 = value_175
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_176:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_177 = local_t2p_l269_2fffba3d24_166.get()
                                _stmt_stack[-1].append(value_177)
                                if value_177 is None:
                                    raise PortableFault(1, None)
                                value_178 = value_177.get()
                                _stmt_stack[-1].append(value_178)
                                value_179 = len(value_178.cells)
                                value_180 = int(value_179) & ((1 << 64) - 1)
                                value_181 = float(value_180)
                                value_182 = value_181 > 0.0
                                value_183 = value_182
                                if value_182:
                                    value_184 = local_t2p_l262_1a84a42345_36.get()
                                    _stmt_stack[-1].append(value_184)
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l270_e75ef8568a_167
                                    value_187 = value_186
                                    if math.isnan(value_187):
                                        value_187 = 0
                                    elif math.isinf(value_187):
                                        value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                    else:
                                        value_187 = int(value_187)
                                    value_188 = int(value_187) & ((1 << 64) - 1)
                                    if value_188 < 0 or value_188 >= len(value_185.cells):
                                        raise PortableFault(1, None)
                                    value_189 = value_185.cells[value_188].get()
                                    value_190 = local_t2p_l269_2fffba3d24_166.get()
                                    _stmt_stack[-1].append(value_190)
                                    if value_190 is None:
                                        raise PortableFault(1, None)
                                    value_191 = value_190.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = local_t2p_l269_2fffba3d24_166.get()
                                    _stmt_stack[-1].append(value_192)
                                    if value_192 is None:
                                        raise PortableFault(1, None)
                                    value_193 = value_192.get()
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = len(value_193.cells)
                                    value_195 = int(value_194) & ((1 << 64) - 1)
                                    value_196 = float(value_195)
                                    value_197 = value_196 - 1.0
                                    value_198 = value_197
                                    if math.isnan(value_198):
                                        value_198 = 0
                                    elif math.isinf(value_198):
                                        value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                    else:
                                        value_198 = int(value_198)
                                    value_199 = int(value_198) & ((1 << 64) - 1)
                                    if value_199 < 0 or value_199 >= len(value_191.cells):
                                        raise PortableFault(1, None)
                                    value_200 = value_191.cells[value_199].get()
                                    value_201 = value_200 + 1.0
                                    value_202 = value_189 <= value_201
                                    value_183 = value_202
                                if value_183:
                                    with _roots.heap.statement_context:
                                        value_203 = local_t2p_l264_f5e4a8caf5_41.get()
                                        _stmt_stack[-1].append(value_203)
                                        if value_203 is None:
                                            raise PortableFault(1, None)
                                        value_204 = value_203.get()
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = local_t2p_l270_e75ef8568a_167
                                        value_206 = value_205
                                        if math.isnan(value_206):
                                            value_206 = 0
                                        elif math.isinf(value_206):
                                            value_206 = ((1 << 64) - 1) if value_206 > 0 else 0
                                        else:
                                            value_206 = int(value_206)
                                        value_207 = int(value_206) & ((1 << 64) - 1)
                                        if value_207 < 0 or value_207 >= len(value_204.cells):
                                            raise PortableFault(1, None)
                                        value_208 = value_204.cells[value_207].get()
                                        value_209 = local_t2p_l269_2fffba3d24_166.get()
                                        _stmt_stack[-1].append(value_209)
                                        if value_209 is None:
                                            raise PortableFault(1, None)
                                        value_210 = value_209.get()
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = local_t2p_l269_2fffba3d24_166.get()
                                        _stmt_stack[-1].append(value_211)
                                        if value_211 is None:
                                            raise PortableFault(1, None)
                                        value_212 = value_211.get()
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = len(value_212.cells)
                                        value_214 = int(value_213) & ((1 << 64) - 1)
                                        value_215 = float(value_214)
                                        value_216 = value_215 - 1.0
                                        value_217 = value_216
                                        if math.isnan(value_217):
                                            value_217 = 0
                                        elif math.isinf(value_217):
                                            value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                                        else:
                                            value_217 = int(value_217)
                                        value_218 = int(value_217) & ((1 << 64) - 1)
                                        if value_218 < 0 or value_218 >= len(value_210.cells):
                                            raise PortableFault(1, None)
                                        value_219 = value_210.cells[value_218].get()
                                        value_220 = value_208 > value_219
                                        if value_220:
                                            def value_221():
                                                nonlocal local_t2p_l259_a965fa378c_1, local_t2p_l270_e75ef8568a_167
                                                try:
                                                    value_222 = None
                                                    try:
                                                        value_224 = local_t2p_l269_2fffba3d24_166.get()
                                                        if value_224 is None:
                                                            raise PortableFault(1, None)
                                                        value_225 = value_224.get()
                                                        value_223 = value_225
                                                    except PortableFault as value_226:
                                                        value_222 = value_226
                                                        value_223 = None
                                                    value_227 = local_t2p_l269_2fffba3d24_166.get()
                                                    if value_227 is None:
                                                        raise PortableFault(1, None)
                                                    value_228 = value_227.get()
                                                    value_229 = len(value_228.cells)
                                                    value_230 = int(value_229) & ((1 << 64) - 1)
                                                    value_231 = float(value_230)
                                                    value_232 = value_231 - 1.0
                                                    value_233 = value_232
                                                    if math.isnan(value_233):
                                                        value_233 = 0
                                                    elif math.isinf(value_233):
                                                        value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                                                    else:
                                                        value_233 = int(value_233)
                                                    value_234 = int(value_233) & ((1 << 64) - 1)
                                                    value_235 = local_t2p_l264_f5e4a8caf5_41.get()
                                                    if value_235 is None:
                                                        raise PortableFault(1, None)
                                                    value_236 = value_235.get()
                                                    value_237 = local_t2p_l270_e75ef8568a_167
                                                    value_238 = value_237
                                                    if math.isnan(value_238):
                                                        value_238 = 0
                                                    elif math.isinf(value_238):
                                                        value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                                                    else:
                                                        value_238 = int(value_238)
                                                    value_239 = int(value_238) & ((1 << 64) - 1)
                                                    if value_239 < 0 or value_239 >= len(value_236.cells):
                                                        raise PortableFault(1, None)
                                                    value_240 = value_236.cells[value_239].get()
                                                    if value_222 is not None:
                                                        raise value_222
                                                    if value_234 < 0 or value_234 >= len(value_223.cells):
                                                        raise PortableFault(1, None)
                                                    value_223.cells[value_234].value = value_240
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_221()
                                        else:
                                            pass
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_241 = local_t2p_l269_2fffba3d24_166.get()
                                        _stmt_stack[-1].append(value_241)
                                        if value_241 is None:
                                            raise PortableFault(1, None)
                                        value_242 = value_241.get()
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = local_t2p_l262_1a84a42345_36.get()
                                        _stmt_stack[-1].append(value_243)
                                        if value_243 is None:
                                            raise PortableFault(1, None)
                                        value_244 = value_243.get()
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = local_t2p_l270_e75ef8568a_167
                                        value_246 = value_245
                                        if math.isnan(value_246):
                                            value_246 = 0
                                        elif math.isinf(value_246):
                                            value_246 = ((1 << 64) - 1) if value_246 > 0 else 0
                                        else:
                                            value_246 = int(value_246)
                                        value_247 = int(value_246) & ((1 << 64) - 1)
                                        if value_247 < 0 or value_247 >= len(value_244.cells):
                                            raise PortableFault(1, None)
                                        value_248 = value_244.cells[value_247].get()
                                        value_249 = value_242.capacity
                                        try:
                                            value_242.cells.append(_Cell(value_248))
                                            value_250 = len(value_242.cells)
                                            value_242.capacity = value_249 if value_250 <= value_249 else max(value_250, max(1, value_249 * 2))
                                            if value_242.capacity != value_249:
                                                value_242.owner = object()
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
                                        value_251 = local_t2p_l269_2fffba3d24_166.get()
                                        _stmt_stack[-1].append(value_251)
                                        if value_251 is None:
                                            raise PortableFault(1, None)
                                        value_252 = value_251.get()
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = local_t2p_l264_f5e4a8caf5_41.get()
                                        _stmt_stack[-1].append(value_253)
                                        if value_253 is None:
                                            raise PortableFault(1, None)
                                        value_254 = value_253.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = local_t2p_l270_e75ef8568a_167
                                        value_256 = value_255
                                        if math.isnan(value_256):
                                            value_256 = 0
                                        elif math.isinf(value_256):
                                            value_256 = ((1 << 64) - 1) if value_256 > 0 else 0
                                        else:
                                            value_256 = int(value_256)
                                        value_257 = int(value_256) & ((1 << 64) - 1)
                                        if value_257 < 0 or value_257 >= len(value_254.cells):
                                            raise PortableFault(1, None)
                                        value_258 = value_254.cells[value_257].get()
                                        value_259 = value_252.capacity
                                        try:
                                            value_252.cells.append(_Cell(value_258))
                                            value_260 = len(value_252.cells)
                                            value_252.capacity = value_259 if value_260 <= value_259 else max(value_260, max(1, value_259 * 2))
                                            if value_252.capacity != value_259:
                                                value_252.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_261 = local_t2p_l270_e75ef8568a_167
                                value_262 = value_261 + 1.0
                                local_t2p_l270_e75ef8568a_167 = value_262
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_263 = local_t2p_l269_2fffba3d24_166.get()
                _roots.operands[0].append(value_263)
                return value_263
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

_linked_fn_t2p_rt_regexp_ts_getSource_62473____2e0c4908df = False
def fn_t2p_rt_regexp_ts_getSource_62473____2e0c4908df(state, local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1):
    "Generated function: fn_t2p_rt_regexp_ts_getSource_62473____2e0c4908df"
    global _linked_fn_t2p_rt_regexp_ts_getSource_62473____2e0c4908df, unit_5a6dc32cde16, unit_8464c6923070, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_getSource_62473____2e0c4908df:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_getSource_62473____2e0c4908df = True
    with state._heap.frame(state, (local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l604_5c73495b6a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l604_5c73495b6a_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    value_9 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _reference_identity(value_8) == _reference_identity(value_9)
                    value_6 = value_10
                if value_6:
                    try:
                        value_11 = "(?:)"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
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
                value_13 = local_t2p_l604_5c73495b6a_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8464c6923070.fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3(state, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf = False
def fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf, unit_4fb770ef35bb, unit_51fda80c043a, unit_5a6dc32cde16, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68462____828803deaf = True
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
                value_3 = _Cell("replace")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("[Symbol.replace]")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_2, value_5, value_12, value_13, value_14, value_15)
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

def fn_t2p_rt_regexp_ts_compiledPrograms_2099___6cc8f78fec(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledPrograms_2099___6cc8f78fec"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l1_135d58562b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l1_135d58562b_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b = False
def fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67268_done___in_a0441a6f5b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_67268____7a82cf6cc0(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1 = False
def fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68749_done___in_682d7af0d1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_68749____9c5ec37ce4(state)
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
