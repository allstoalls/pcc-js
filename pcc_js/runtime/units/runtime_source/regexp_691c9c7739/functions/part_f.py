# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78 = False
def fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78(state, local_t2p_l7286_dc2e2e7bf1_0, local_t2p_l7287_bba289ad9e_1, local_t2p_l7288_0455cc20a2_2) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78"
    global _linked_fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78, unit_73e301235121, unit_8464c6923070, unit_e6652cdee45c, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78 = True
    with state._heap.frame(state, (local_t2p_l7286_dc2e2e7bf1_0, local_t2p_l7287_bba289ad9e_1, local_t2p_l7288_0455cc20a2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l7289_51163837d7_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l7289_51163837d7_4)
                    value_7 = value_6
                local_t2p_l7290_b962b48705_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7290_b962b48705_7)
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
                value_9 = local_t2p_l7287_bba289ad9e_1.get()
                local_t2p_l7291_e1b458a77f_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_11 = local_t2p_l7291_e1b458a77f_9
                        value_12 = local_t2p_l7288_0455cc20a2_2.get()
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
                            value_15 = local_t2p_l7286_dc2e2e7bf1_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = local_t2p_l7291_e1b458a77f_9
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
                            local_t2p_l7292_43bbb305ee_22 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_24 = local_t2p_l7291_e1b458a77f_9
                            value_25 = value_24 + 1.0
                            local_t2p_l7291_e1b458a77f_9 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_26 = local_t2p_l7292_43bbb305ee_22
                            value_27 = value_26 == 92.0
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l7291_e1b458a77f_9
                                    value_29 = local_t2p_l7288_0455cc20a2_2.get()
                                    value_30 = value_28 >= value_29
                                    value_31 = value_30
                                    if not value_30:
                                        value_32 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                        value_36 = local_t2p_l7291_e1b458a77f_9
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
                                            nonlocal local_t2p_l7291_e1b458a77f_9, local_t2p_l7292_43bbb305ee_22
                                            _stmt_stack.append([])
                                            try:
                                                value_42 = local_t2p_l7286_dc2e2e7bf1_0.get()
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell("Invalid capture group name")
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_43, value_44)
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
                                    value_46 = local_t2p_l7291_e1b458a77f_9
                                    value_47 = value_46 + 1.0
                                    local_t2p_l7291_e1b458a77f_9 = value_47
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l7292_43bbb305ee_22 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_48 = local_t2p_l7291_e1b458a77f_9
                                    value_49 = local_t2p_l7288_0455cc20a2_2.get()
                                    value_50 = value_48 < value_49
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                        value_56 = local_t2p_l7291_e1b458a77f_9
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
                                            nonlocal local_t2p_l7291_e1b458a77f_9, local_t2p_l7292_43bbb305ee_22
                                            try:
                                                value_62 = local_t2p_l7291_e1b458a77f_9
                                                value_63 = value_62 + 1.0
                                                local_t2p_l7291_e1b458a77f_9 = value_63
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_64 = local_t2p_l7291_e1b458a77f_9
                                                local_t2p_l7293_f44740e96b_64 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l7291_e1b458a77f_9
                                                        value_67 = local_t2p_l7288_0455cc20a2_2.get()
                                                        value_68 = value_66 < value_67
                                                        value_69 = value_68
                                                        if value_68:
                                                            value_70 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                                            value_74 = local_t2p_l7291_e1b458a77f_9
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
                                                            value_79 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_78)
                                                            value_69 = value_79
                                                        value_80 = value_69
                                                    if not value_80:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_81 = local_t2p_l7292_43bbb305ee_22
                                                            value_82 = value_81 * 16.0
                                                            value_83 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                                            value_87 = local_t2p_l7291_e1b458a77f_9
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
                                                            value_92 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_91)
                                                            value_93 = value_82 + value_92
                                                            local_t2p_l7292_43bbb305ee_22 = value_93
                                                        try:
                                                            value_94 = local_t2p_l7291_e1b458a77f_9
                                                            value_95 = value_94 + 1.0
                                                            local_t2p_l7291_e1b458a77f_9 = value_95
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
                                                value_96 = local_t2p_l7291_e1b458a77f_9
                                                value_97 = local_t2p_l7293_f44740e96b_64
                                                value_98 = value_96 == value_97
                                                value_99 = value_98
                                                if not value_98:
                                                    value_100 = local_t2p_l7291_e1b458a77f_9
                                                    value_101 = local_t2p_l7288_0455cc20a2_2.get()
                                                    value_102 = value_100 >= value_101
                                                    value_99 = value_102
                                                value_103 = value_99
                                                if not value_99:
                                                    value_104 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                                    value_108 = local_t2p_l7291_e1b458a77f_9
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
                                                    value_114 = local_t2p_l7292_43bbb305ee_22
                                                    value_115 = value_114 > 1114111.0
                                                    value_113 = value_115
                                                if value_113:
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l7286_dc2e2e7bf1_0.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell("Invalid capture group name")
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_117, value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                    with _roots.heap.statement_context:
                                                        return ("",)
                                                else:
                                                    pass
                                            try:
                                                value_120 = local_t2p_l7291_e1b458a77f_9
                                                value_121 = value_120 + 1.0
                                                local_t2p_l7291_e1b458a77f_9 = value_121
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
                                            nonlocal local_t2p_l7291_e1b458a77f_9, local_t2p_l7292_43bbb305ee_22
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l7294_83f6000f64_122 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_124 = local_t2p_l7294_83f6000f64_122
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
                                                                value_127 = local_t2p_l7291_e1b458a77f_9
                                                                value_128 = local_t2p_l7288_0455cc20a2_2.get()
                                                                value_129 = value_127 >= value_128
                                                                value_130 = value_129
                                                                if not value_129:
                                                                    value_131 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                                                    value_135 = local_t2p_l7291_e1b458a77f_9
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
                                                                    value_140 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_139)
                                                                    value_141 = not (value_140)
                                                                    value_130 = value_141
                                                                if value_130:
                                                                    with _roots.heap.statement_context:
                                                                        value_142 = local_t2p_l7286_dc2e2e7bf1_0.get()
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = _Cell("Invalid capture group name")
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_143, value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                    with _roots.heap.statement_context:
                                                                        return ("",)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_146 = local_t2p_l7292_43bbb305ee_22
                                                                value_147 = value_146 * 16.0
                                                                value_148 = local_t2p_l7286_dc2e2e7bf1_0.get()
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
                                                                value_152 = local_t2p_l7291_e1b458a77f_9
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
                                                                value_157 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_156)
                                                                value_158 = value_147 + value_157
                                                                local_t2p_l7292_43bbb305ee_22 = value_158
                                                            try:
                                                                value_159 = local_t2p_l7291_e1b458a77f_9
                                                                value_160 = value_159 + 1.0
                                                                local_t2p_l7291_e1b458a77f_9 = value_160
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
                                                                value_161 = local_t2p_l7294_83f6000f64_122
                                                                value_162 = value_161 + 1.0
                                                                local_t2p_l7294_83f6000f64_122 = value_162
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
                            value_163 = local_t2p_l7292_43bbb305ee_22
                            value_164 = value_163 > 127.0
                            if value_164:
                                _stmt_stack.append([])
                                try:
                                    value_165 = _Cell("t2p: non-ASCII regular expression group identifiers are not translated yet")
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_165)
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
                            value_167 = local_t2p_l7292_43bbb305ee_22
                            value_168 = value_167 >= 65.0
                            value_169 = value_168
                            if value_168:
                                value_170 = local_t2p_l7292_43bbb305ee_22
                                value_171 = value_170 <= 90.0
                                value_169 = value_171
                            value_172 = value_169
                            if not value_169:
                                value_173 = local_t2p_l7292_43bbb305ee_22
                                value_174 = value_173 >= 97.0
                                value_175 = value_174
                                if value_174:
                                    value_176 = local_t2p_l7292_43bbb305ee_22
                                    value_177 = value_176 <= 122.0
                                    value_175 = value_177
                                value_172 = value_175
                            value_178 = value_172
                            if not value_172:
                                value_179 = local_t2p_l7292_43bbb305ee_22
                                value_180 = value_179 == 36.0
                                value_178 = value_180
                            value_181 = value_178
                            if not value_178:
                                value_182 = local_t2p_l7292_43bbb305ee_22
                                value_183 = value_182 == 95.0
                                value_181 = value_183
                            local_t2p_l7295_6a2dd1a181_183 = value_181
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_185 = local_t2p_l7295_6a2dd1a181_183
                            value_186 = not (value_185)
                            value_187 = value_186
                            if value_186:
                                value_188 = local_t2p_l7290_b962b48705_7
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
                                    value_195 = local_t2p_l7292_43bbb305ee_22
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_196)
                                    value_194 = value_197
                                value_198 = not (value_194)
                                value_187 = value_198
                            if value_187:
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l7286_dc2e2e7bf1_0.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell("Invalid capture group name")
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_200, value_201)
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
                            value_203 = local_t2p_l7290_b962b48705_7
                            if value_203 is None:
                                raise PortableFault(1, None)
                            value_204 = value_203.get()
                            _stmt_stack[-1].append(value_204)
                            value_205 = local_t2p_l7292_43bbb305ee_22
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
                value_208 = local_t2p_l7290_b962b48705_7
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
                        value_214 = local_t2p_l7286_dc2e2e7bf1_0.get()
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("Invalid capture group name")
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_215, value_216)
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
                value_218 = local_t2p_l7290_b962b48705_7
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
                value_222 = local_t2p_l7290_b962b48705_7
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

_linked_fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469 = False
def fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469(state, local_t2p_l7627_01f967a6b5_0, local_t2p_l7628_1c9d53eba8_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469"
    global _linked_fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469, unit_881de94e997a, unit_d79bc5f7d0bd, unit_e9a86ac3d944, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpExec_38044____5c6674b469 = True
    with state._heap.frame(state, (local_t2p_l7627_01f967a6b5_0, local_t2p_l7628_1c9d53eba8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7627_01f967a6b5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7628_1c9d53eba8_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_builtinMatch_36833____32dff9cfda(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7629_92b21bee1b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7629_92b21bee1b_8)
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
                value_10 = local_t2p_l7629_92b21bee1b_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                if value_15:
                    try:
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[0].append(value_16)
                        return value_16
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
                value_17 = local_t2p_l7627_01f967a6b5_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("exec")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_881de94e997a.fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l7628_1c9d53eba8_1.get()
                        value_24 = value_23.encode('utf-16-le')
                        def value_25(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_26 = value_25(value_24)
                        local_t2p_l7630_83c2f5d35a_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l7630_83c2f5d35a_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7628_1c9d53eba8_1.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7629_92b21bee1b_8
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_matchArray_38259____b3733aa28d(state, value_22, value_30, value_32, value_34)
                _stmt_stack[-1].append(value_35)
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4 = False
def fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4(state, local_t2p_l7723_633e80ddc7_0, local_t2p_l7724_857f34d5d9_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4, unit_51fda80c043a, unit_5229676a188f, unit_8bbb157562b1, unit_9770eb13ba5c, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_e6652cdee45c, unit_efc399a19347, unit_f3e69b8f1871, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4 = True
    with state._heap.frame(state, (local_t2p_l7723_633e80ddc7_0, local_t2p_l7724_857f34d5d9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7724_857f34d5d9_1.get()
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
                    value_10 = local_t2p_l7724_857f34d5d9_1.get()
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
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                local_t2p_l7725_a1f09b7142_18 = value_18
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
                value_20 = local_t2p_l7724_857f34d5d9_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 > 1.0
                if value_25:
                    value_27 = local_t2p_l7724_857f34d5d9_1.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = 1.0
                    if math.isnan(value_29):
                        value_29 = 0
                    elif math.isinf(value_29):
                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                    else:
                        value_29 = int(value_29)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    if value_30 < 0 or value_30 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_31 = value_28.cells[value_30].get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_26 = value_32
                else:
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                    _stmt_stack[-1].append(value_33)
                    value_26 = value_33
                local_t2p_l7726_0ca7d3bdff_33 = _roots.bind(_Cell(value_26))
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
                value_35 = local_t2p_l7726_0ca7d3bdff_33.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_37)
                local_t2p_l7727_6de2ffa9dc_38 = value_38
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
                        value_40 = _Vector([], 0)
                        local_t2p_l7728_b2a456ae1a_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l7728_b2a456ae1a_40)
                    value_43 = value_42
                local_t2p_l7729_43b2a47983_43 = _roots.bind(_Cell(value_43))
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
                value_45 = local_t2p_l7727_6de2ffa9dc_38
                value_46 = not (value_45)
                if value_46:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l7726_0ca7d3bdff_33.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_49)
                                value_51 = value_50.encode('utf-16-le')
                                def value_52(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_53 = _roots.keep(value_52(value_51))
                                local_t2p_l7730_7b17b98268_53 = _roots.bind(_Cell(value_53))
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
                            value_55 = _roots.keep(local_t2p_l7730_7b17b98268_53)
                            value_56 = value_55
                        local_t2p_l7729_43b2a47983_43.value = value_56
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
                value_57 = local_t2p_l7723_633e80ddc7_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("global")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_62)
                local_t2p_l7731_9b95b83e3c_63 = value_63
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
                value_65 = local_t2p_l7731_9b95b83e3c_63
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l7723_633e80ddc7_0.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell("unicode")
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_69, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_72)
                    value_74 = value_73
                    if not value_73:
                        value_75 = local_t2p_l7723_633e80ddc7_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("unicodeSets")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_80)
                        value_74 = value_81
                    value_66 = value_74
                local_t2p_l7732_186dda14ec_81 = value_66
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
                        value_83 = local_t2p_l7725_a1f09b7142_18
                        value_84 = value_83.encode('utf-16-le')
                        def value_85(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_86 = value_85(value_84)
                        local_t2p_l7733_ea7942a133_86 = _roots.bind(_Cell(value_86))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = _roots.keep(local_t2p_l7733_ea7942a133_86)
                    value_89 = value_88
                local_t2p_l7734_5feff3cfc7_89 = _roots.bind(_Cell(value_89))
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
                value_91 = local_t2p_l7731_9b95b83e3c_63
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l7723_633e80ddc7_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_95)
                        value_96 = 0.0
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_94, value_95, value_98)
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
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l7735_805441fb0f_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l7735_805441fb0f_100)
                    value_103 = value_102
                local_t2p_l7736_f8543ccd3b_103 = value_103
                _roots.scopes[-1].append(local_t2p_l7736_f8543ccd3b_103)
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
                            value_105 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_105:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l7723_633e80ddc7_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l7725_a1f09b7142_18
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_efc399a19347.fn_t2p_rt_regexp_ts_exec_39337____242a6161bb(state, value_108, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l7737_a6d180136e_111 = value_111
                                    _roots.scopes[-1].append(local_t2p_l7737_a6d180136e_111)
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
                                    value_113 = local_t2p_l7737_a6d180136e_111
                                    value_114 = _storage._read_tag_37f69ecb266d05(value_113, _roots.operands[-1])
                                    value_115 = value_114 == 1
                                    if value_115:
                                        def value_116():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_116()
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
                                    value_117 = local_t2p_l7736_f8543ccd3b_103
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l7737_a6d180136e_111
                                    value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = value_118.capacity
                                    try:
                                        value_118.cells.append(_Cell(value_120))
                                        value_122 = len(value_118.cells)
                                        value_118.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                        if value_118.capacity != value_121:
                                            value_118.owner = object()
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
                                    value_123 = local_t2p_l7731_9b95b83e3c_63
                                    value_124 = not (value_123)
                                    if value_124:
                                        def value_125():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_125()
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
                                    value_126 = local_t2p_l7737_a6d180136e_111
                                    value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375(state, value_128)
                                    value_130 = value_129 == ""
                                    if value_130:
                                        def value_131():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81
                                            with _roots.heap.statement_context:
                                                value_132 = local_t2p_l7723_633e80ddc7_0.get()
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = _Cell(value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = local_t2p_l7734_5feff3cfc7_89.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = _Cell(value_136)
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = local_t2p_l7723_633e80ddc7_0.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = _Cell(value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_140, value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = _Cell(value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_143)
                                                value_145 = _Cell(value_144)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = local_t2p_l7732_186dda14ec_81
                                                value_147 = _Cell(value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = unit_5229676a188f.fn_t2p_rt_regexp_ts_advance_40919____fdad6bc0e0(state, value_137, value_145, value_147)
                                                value_149 = value_148
                                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_149,))
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_134, value_135, value_151)
                                        value_131()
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
                with _roots.heap.scope_context:
                    try:
                        value_153 = _Vector([], 0)
                        local_t2p_l7738_0d8bed4ccd_153 = _roots.bind(_Cell(value_153))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_155 = _roots.keep(local_t2p_l7738_0d8bed4ccd_153)
                    value_156 = value_155
                local_t2p_l7739_cdf8c1b8bf_156 = _roots.bind(_Cell(value_156))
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
                local_t2p_l7740_55d08ec6a1_157 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7741_a932d2d956_158 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_160 = local_t2p_l7741_a932d2d956_158
                            value_161 = local_t2p_l7736_f8543ccd3b_103
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            value_163 = len(value_162.cells)
                            value_164 = int(value_163) & ((1 << 64) - 1)
                            value_165 = float(value_164)
                            value_166 = value_160 < value_165
                            value_167 = value_166
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_167:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_168 = local_t2p_l7736_f8543ccd3b_103
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    value_170 = local_t2p_l7741_a932d2d956_158
                                    value_171 = value_170
                                    if math.isnan(value_171):
                                        value_171 = 0
                                    elif math.isinf(value_171):
                                        value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                    else:
                                        value_171 = int(value_171)
                                    value_172 = int(value_171) & ((1 << 64) - 1)
                                    if value_172 < 0 or value_172 >= len(value_169.cells):
                                        raise PortableFault(1, None)
                                    value_173 = value_169.cells[value_172].get()
                                    value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                                    local_t2p_l7742_d2b30c471c_174 = _roots.bind(_Cell(value_174))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_176 = local_t2p_l7742_d2b30c471c_174.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell("length")
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_178, value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_toLength_36625____3c2baf5bb5(state, value_181)
                                    local_t2p_l7743_013cab30e2_182 = value_182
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
                                            value_184 = local_t2p_l7742_d2b30c471c_174.get()
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = _storage._copy_37f69ecb266d05(value_184, False)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = _Cell(value_185)
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375(state, value_186)
                                            value_188 = value_187.encode('utf-16-le')
                                            def value_189(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_190 = _roots.keep(value_189(value_188))
                                            local_t2p_l7744_3f58768e93_190 = _roots.bind(_Cell(value_190))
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
                                        value_192 = _roots.keep(local_t2p_l7744_3f58768e93_190)
                                        value_193 = value_192
                                    local_t2p_l7745_84b3eaea98_193 = _roots.bind(_Cell(value_193))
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
                                    value_195 = local_t2p_l7742_d2b30c471c_174.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell("index")
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_197, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_200)
                                    local_t2p_l7746_f547b8bc4a_201 = value_201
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
                                    value_203 = local_t2p_l7746_f547b8bc4a_201
                                    value_204 = value_203 < 0.0
                                    if value_204:
                                        def value_205():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201
                                            try:
                                                local_t2p_l7746_f547b8bc4a_201 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_205()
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
                                    value_206 = local_t2p_l7746_f547b8bc4a_201
                                    value_207 = local_t2p_l7734_5feff3cfc7_89.get()
                                    _stmt_stack[-1].append(value_207)
                                    if value_207 is None:
                                        raise PortableFault(1, None)
                                    value_208 = value_207.get()
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = len(value_208.cells)
                                    value_210 = int(value_209) & ((1 << 64) - 1)
                                    value_211 = float(value_210)
                                    value_212 = value_206 > value_211
                                    if value_212:
                                        def value_213():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201
                                            try:
                                                value_214 = local_t2p_l7734_5feff3cfc7_89.get()
                                                if value_214 is None:
                                                    raise PortableFault(1, None)
                                                value_215 = value_214.get()
                                                value_216 = len(value_215.cells)
                                                value_217 = int(value_216) & ((1 << 64) - 1)
                                                value_218 = float(value_217)
                                                local_t2p_l7746_f547b8bc4a_201 = value_218
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_213()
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
                                            value_219 = _Vector([], 0)
                                            local_t2p_l7747_7f45993f3c_219 = _roots.bind(_Cell(value_219))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_221 = _roots.keep(local_t2p_l7747_7f45993f3c_219)
                                        value_222 = value_221
                                    local_t2p_l7748_2843912035_222 = _roots.bind(_Cell(value_222))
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
                                        local_t2p_l7749_b92c754a73_223 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_225 = local_t2p_l7749_b92c754a73_223
                                                value_226 = local_t2p_l7743_013cab30e2_182
                                                value_227 = value_225 < value_226
                                                value_228 = value_227
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_228:
                                                break
                                            try:
                                                def value_229():
                                                    nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201, local_t2p_l7749_b92c754a73_223
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_230 = local_t2p_l7742_d2b30c471c_174.get()
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = _storage._copy_37f69ecb266d05(value_230, False)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_233 = local_t2p_l7749_b92c754a73_223
                                                                    local_t2p_l7750_515f583112_233 = value_233
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_235 = local_t2p_l7750_515f583112_233
                                                                value_236 = value_235 == 0.0
                                                                if value_236:
                                                                    value_237 = "0"
                                                                else:
                                                                    value_238 = local_t2p_l7750_515f583112_233
                                                                    value_239 = _roots.keep(_t2p_float_text(value_238, 64, "Decimal"))
                                                                    value_237 = value_239
                                                                value_240 = _roots.keep(value_237)
                                                            value_241 = "" + value_240
                                                            value_242 = value_241 + ""
                                                            value_243 = _Cell(value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_232, value_243)
                                                            _stmt_stack[-1].append(value_244)
                                                            local_t2p_l7751_e6b5b06c58_244 = value_244
                                                            _roots.scopes[-1].append(local_t2p_l7751_e6b5b06c58_244)
                                                        with _roots.heap.statement_context:
                                                            value_246 = local_t2p_l7748_2843912035_222.get()
                                                            _stmt_stack[-1].append(value_246)
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            _stmt_stack[-1].append(value_247)
                                                            value_248 = local_t2p_l7751_e6b5b06c58_244
                                                            value_249 = _storage._read_tag_37f69ecb266d05(value_248, _roots.operands[-1])
                                                            value_250 = value_249 == 0
                                                            if value_250:
                                                                value_252 = local_t2p_l7751_e6b5b06c58_244
                                                                value_253 = _storage._copy_37f69ecb266d05(value_252, False)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_251 = value_253
                                                            else:
                                                                value_254 = local_t2p_l7751_e6b5b06c58_244
                                                                value_255 = _storage._copy_37f69ecb266d05(value_254, False)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell(value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_256)
                                                                value_258 = value_257
                                                                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_258,))
                                                                _stmt_stack[-1].append(value_259)
                                                                value_251 = value_259
                                                            value_260 = value_247.capacity
                                                            try:
                                                                value_247.cells.append(_Cell(value_251))
                                                                value_261 = len(value_247.cells)
                                                                value_247.capacity = value_260 if value_261 <= value_260 else max(value_261, max(1, value_260 * 2))
                                                                if value_247.capacity != value_260:
                                                                    value_247.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_229()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_262():
                                                    nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201, local_t2p_l7749_b92c754a73_223
                                                    try:
                                                        value_263 = local_t2p_l7749_b92c754a73_223
                                                        value_264 = value_263 + 1.0
                                                        local_t2p_l7749_b92c754a73_223 = value_264
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_262()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_265 = local_t2p_l7742_d2b30c471c_174.get()
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _storage._copy_37f69ecb266d05(value_265, False)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell("groups")
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_267, value_268)
                                    _stmt_stack[-1].append(value_269)
                                    local_t2p_l7752_c062c664ab_269 = _roots.bind(_Cell(value_269))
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
                                            value_271 = _Vector([], 0)
                                            local_t2p_l7753_22956f7e86_271 = _roots.bind(_Cell(value_271))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_273 = _roots.keep(local_t2p_l7753_22956f7e86_271)
                                        value_274 = value_273
                                    local_t2p_l7754_f5ad90f00e_274 = _roots.bind(_Cell(value_274))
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
                                    value_276 = local_t2p_l7727_6de2ffa9dc_38
                                    if value_276:
                                        def value_277():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_278 = local_t2p_l7745_84b3eaea98_193.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            if value_278 is None:
                                                                raise PortableFault(1, None)
                                                            value_279 = value_278.get()
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = 0.0
                                                            if math.isnan(value_280):
                                                                value_280 = 0
                                                            elif math.isinf(value_280):
                                                                value_280 = ((1 << 64) - 1) if value_280 > 0 else 0
                                                            else:
                                                                value_280 = int(value_280)
                                                            value_281 = int(value_280) & ((1 << 64) - 1)
                                                            value_282 = local_t2p_l7745_84b3eaea98_193.get()
                                                            _stmt_stack[-1].append(value_282)
                                                            if value_282 is None:
                                                                raise PortableFault(1, None)
                                                            value_283 = value_282.get()
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = len(value_283.cells)
                                                            value_285 = int(value_284) & ((1 << 64) - 1)
                                                            value_286 = float(value_285)
                                                            value_287 = value_286
                                                            if math.isnan(value_287):
                                                                value_287 = 0
                                                            elif math.isinf(value_287):
                                                                value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
                                                            else:
                                                                value_287 = int(value_287)
                                                            value_288 = int(value_287) & ((1 << 64) - 1)
                                                            if value_281 < 0 or value_288 < value_281 or value_288 > len(value_279.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_289 = _roots.keep(bytearray())
                                                            for value_290 in range(value_281, value_288):
                                                                value_291 = _roots.keep(value_279.cells[value_290].get())
                                                                if not (0 <= value_291 <= 65535) or int(value_291) != value_291:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_292 = int(value_291)
                                                                value_289.append(value_292 & 255)
                                                                value_289.append(value_292 >> 8)
                                                            try:
                                                                value_293 = value_289.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_294 = value_293
                                                            value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_294,))
                                                            _stmt_stack[-1].append(value_295)
                                                            value_296 = _Cell(value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = _roots.keep(_Vector([value_296], 1))
                                                            local_t2p_l7755_fa31fb8e16_297 = _roots.bind(_Cell(value_297))
                                                        value_299 = _roots.keep(local_t2p_l7755_fa31fb8e16_297)
                                                        value_300 = value_299
                                                    local_t2p_l7756_1cf8bab536_300 = value_300
                                                    _roots.scopes[-1].append(local_t2p_l7756_1cf8bab536_300)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l7757_0ef5cb8253_301 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_303 = local_t2p_l7757_0ef5cb8253_301
                                                                value_304 = local_t2p_l7748_2843912035_222.get()
                                                                if value_304 is None:
                                                                    raise PortableFault(1, None)
                                                                value_305 = value_304.get()
                                                                value_306 = len(value_305.cells)
                                                                value_307 = int(value_306) & ((1 << 64) - 1)
                                                                value_308 = float(value_307)
                                                                value_309 = value_303 < value_308
                                                                value_310 = value_309
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_310:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_311 = local_t2p_l7756_1cf8bab536_300
                                                                    if value_311 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_312 = value_311.get()
                                                                    _stmt_stack[-1].append(value_312)
                                                                    value_313 = local_t2p_l7748_2843912035_222.get()
                                                                    _stmt_stack[-1].append(value_313)
                                                                    if value_313 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_314 = value_313.get()
                                                                    _stmt_stack[-1].append(value_314)
                                                                    value_315 = local_t2p_l7757_0ef5cb8253_301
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
                                                                    value_318 = value_314.cells[value_317].get()
                                                                    _stmt_stack[-1].append(value_318)
                                                                    value_319 = _storage._copy_37f69ecb266d05(value_318, False)
                                                                    _stmt_stack[-1].append(value_319)
                                                                    value_320 = value_312.capacity
                                                                    try:
                                                                        value_312.cells.append(_Cell(value_319))
                                                                        value_321 = len(value_312.cells)
                                                                        value_312.capacity = value_320 if value_321 <= value_320 else max(value_321, max(1, value_320 * 2))
                                                                        if value_312.capacity != value_320:
                                                                            value_312.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_322 = local_t2p_l7757_0ef5cb8253_301
                                                                    value_323 = value_322 + 1.0
                                                                    local_t2p_l7757_0ef5cb8253_301 = value_323
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                with _roots.heap.statement_context:
                                                    value_324 = local_t2p_l7756_1cf8bab536_300
                                                    if value_324 is None:
                                                        raise PortableFault(1, None)
                                                    value_325 = value_324.get()
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = local_t2p_l7746_f547b8bc4a_201
                                                    value_327 = value_326
                                                    value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_327,))
                                                    _stmt_stack[-1].append(value_328)
                                                    value_329 = value_325.capacity
                                                    try:
                                                        value_325.cells.append(_Cell(value_328))
                                                        value_330 = len(value_325.cells)
                                                        value_325.capacity = value_329 if value_330 <= value_329 else max(value_330, max(1, value_329 * 2))
                                                        if value_325.capacity != value_329:
                                                            value_325.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_331 = local_t2p_l7756_1cf8bab536_300
                                                    if value_331 is None:
                                                        raise PortableFault(1, None)
                                                    value_332 = value_331.get()
                                                    _stmt_stack[-1].append(value_332)
                                                    value_333 = local_t2p_l7725_a1f09b7142_18
                                                    value_334 = value_333
                                                    value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_334,))
                                                    _stmt_stack[-1].append(value_335)
                                                    value_336 = value_332.capacity
                                                    try:
                                                        value_332.cells.append(_Cell(value_335))
                                                        value_337 = len(value_332.cells)
                                                        value_332.capacity = value_336 if value_337 <= value_336 else max(value_337, max(1, value_336 * 2))
                                                        if value_332.capacity != value_336:
                                                            value_332.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_338 = local_t2p_l7752_c062c664ab_269.get()
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = _storage._read_tag_37f69ecb266d05(value_338, _roots.operands[-1])
                                                    value_340 = value_339 != 0
                                                    if value_340:
                                                        with _roots.heap.statement_context:
                                                            value_341 = local_t2p_l7756_1cf8bab536_300
                                                            if value_341 is None:
                                                                raise PortableFault(1, None)
                                                            value_342 = value_341.get()
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l7752_c062c664ab_269.get()
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = _storage._copy_37f69ecb266d05(value_343, False)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = value_342.capacity
                                                            try:
                                                                value_342.cells.append(_Cell(value_344))
                                                                value_346 = len(value_342.cells)
                                                                value_342.capacity = value_345 if value_346 <= value_345 else max(value_346, max(1, value_345 * 2))
                                                                if value_342.capacity != value_345:
                                                                    value_342.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_347 = local_t2p_l7754_f5ad90f00e_274.get()
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = _Cell(value_347)
                                                    _stmt_stack[-1].append(value_348)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_349 = local_t2p_l7726_0ca7d3bdff_33.get()
                                                            _stmt_stack[-1].append(value_349)
                                                            value_350 = _storage._copy_37f69ecb266d05(value_349, False)
                                                            _stmt_stack[-1].append(value_350)
                                                            value_351 = _Cell(value_350)
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = _Cell(value_352)
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = local_t2p_l7756_1cf8bab536_300
                                                            value_355 = _Cell(value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_351, value_353, value_355)
                                                            _stmt_stack[-1].append(value_356)
                                                            value_357 = _Cell(value_356)
                                                            _stmt_stack[-1].append(value_357)
                                                            value_358 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_357)
                                                            value_359 = value_358.encode('utf-16-le')
                                                            def value_360(raw):
                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                            value_361 = _roots.keep(value_360(value_359))
                                                            local_t2p_l7758_35c5731eb9_361 = _roots.bind(_Cell(value_361))
                                                        value_363 = _roots.keep(local_t2p_l7758_35c5731eb9_361)
                                                        value_364 = value_363
                                                    value_365 = _Cell(value_364)
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_348, value_365)
                                        value_277()
                                    else:
                                        def value_367():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201
                                            with _roots.heap.statement_context:
                                                value_368 = local_t2p_l7752_c062c664ab_269.get()
                                                _stmt_stack[-1].append(value_368)
                                                value_369 = _storage._read_tag_37f69ecb266d05(value_368, _roots.operands[-1])
                                                value_370 = value_369 == 1
                                                if value_370:
                                                    with _roots.heap.statement_context:
                                                        value_371 = _Cell("Cannot convert undefined or null to object")
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_373 = local_t2p_l7745_84b3eaea98_193.get()
                                                _stmt_stack[-1].append(value_373)
                                                value_374 = _Cell(value_373)
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = local_t2p_l7734_5feff3cfc7_89.get()
                                                _stmt_stack[-1].append(value_375)
                                                value_376 = _Cell(value_375)
                                                _stmt_stack[-1].append(value_376)
                                                value_377 = local_t2p_l7746_f547b8bc4a_201
                                                value_378 = _Cell(value_377)
                                                _stmt_stack[-1].append(value_378)
                                                value_379 = local_t2p_l7748_2843912035_222.get()
                                                _stmt_stack[-1].append(value_379)
                                                value_380 = _Cell(value_379)
                                                _stmt_stack[-1].append(value_380)
                                                value_381 = local_t2p_l7752_c062c664ab_269.get()
                                                _stmt_stack[-1].append(value_381)
                                                value_382 = _storage._copy_37f69ecb266d05(value_381, False)
                                                _stmt_stack[-1].append(value_382)
                                                value_383 = _Cell(value_382)
                                                _stmt_stack[-1].append(value_383)
                                                value_384 = local_t2p_l7729_43b2a47983_43.get()
                                                _stmt_stack[-1].append(value_384)
                                                value_385 = _Cell(value_384)
                                                _stmt_stack[-1].append(value_385)
                                                value_386 = local_t2p_l7754_f5ad90f00e_274.get()
                                                _stmt_stack[-1].append(value_386)
                                                value_387 = _Cell(value_386)
                                                _stmt_stack[-1].append(value_387)
                                                value_388 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_substitute_45544____154f5295a0(state, value_374, value_376, value_378, value_380, value_383, value_385, value_387)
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
                                        value_367()
                                with _roots.heap.statement_context:
                                    value_389 = local_t2p_l7746_f547b8bc4a_201
                                    value_390 = local_t2p_l7740_55d08ec6a1_157
                                    value_391 = value_389 >= value_390
                                    if value_391:
                                        def value_392():
                                            nonlocal local_t2p_l7725_a1f09b7142_18, local_t2p_l7727_6de2ffa9dc_38, local_t2p_l7731_9b95b83e3c_63, local_t2p_l7732_186dda14ec_81, local_t2p_l7740_55d08ec6a1_157, local_t2p_l7741_a932d2d956_158, local_t2p_l7743_013cab30e2_182, local_t2p_l7746_f547b8bc4a_201
                                            with _roots.heap.statement_context:
                                                try:
                                                    value_393 = local_t2p_l7740_55d08ec6a1_157
                                                    local_t2p_l7759_f0820f0edb_393 = value_393
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_395 = local_t2p_l7759_f0820f0edb_393
                                                            value_396 = local_t2p_l7746_f547b8bc4a_201
                                                            value_397 = value_395 < value_396
                                                            value_398 = value_397
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_398:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_399 = local_t2p_l7739_cdf8c1b8bf_156.get()
                                                                _stmt_stack[-1].append(value_399)
                                                                if value_399 is None:
                                                                    raise PortableFault(1, None)
                                                                value_400 = value_399.get()
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = local_t2p_l7734_5feff3cfc7_89.get()
                                                                _stmt_stack[-1].append(value_401)
                                                                if value_401 is None:
                                                                    raise PortableFault(1, None)
                                                                value_402 = value_401.get()
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = local_t2p_l7759_f0820f0edb_393
                                                                value_404 = value_403
                                                                if math.isnan(value_404):
                                                                    value_404 = 0
                                                                elif math.isinf(value_404):
                                                                    value_404 = ((1 << 64) - 1) if value_404 > 0 else 0
                                                                else:
                                                                    value_404 = int(value_404)
                                                                value_405 = int(value_404) & ((1 << 64) - 1)
                                                                if value_405 < 0 or value_405 >= len(value_402.cells):
                                                                    raise PortableFault(1, None)
                                                                value_406 = value_402.cells[value_405].get()
                                                                value_407 = value_400.capacity
                                                                try:
                                                                    value_400.cells.append(_Cell(value_406))
                                                                    value_408 = len(value_400.cells)
                                                                    value_400.capacity = value_407 if value_408 <= value_407 else max(value_408, max(1, value_407 * 2))
                                                                    if value_400.capacity != value_407:
                                                                        value_400.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_409 = local_t2p_l7759_f0820f0edb_393
                                                                value_410 = value_409 + 1.0
                                                                local_t2p_l7759_f0820f0edb_393 = value_410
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
                                                value_411 = local_t2p_l7739_cdf8c1b8bf_156.get()
                                                _stmt_stack[-1].append(value_411)
                                                value_412 = _Cell(value_411)
                                                _stmt_stack[-1].append(value_412)
                                                value_413 = local_t2p_l7754_f5ad90f00e_274.get()
                                                _stmt_stack[-1].append(value_413)
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_412, value_414)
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
                                                value_416 = local_t2p_l7746_f547b8bc4a_201
                                                value_417 = local_t2p_l7745_84b3eaea98_193.get()
                                                if value_417 is None:
                                                    raise PortableFault(1, None)
                                                value_418 = value_417.get()
                                                value_419 = len(value_418.cells)
                                                value_420 = int(value_419) & ((1 << 64) - 1)
                                                value_421 = float(value_420)
                                                value_422 = value_416 + value_421
                                                local_t2p_l7740_55d08ec6a1_157 = value_422
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_392()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_423 = local_t2p_l7741_a932d2d956_158
                                value_424 = value_423 + 1.0
                                local_t2p_l7741_a932d2d956_158 = value_424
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
                try:
                    value_425 = local_t2p_l7740_55d08ec6a1_157
                    local_t2p_l7760_a299b47d3f_425 = value_425
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_427 = local_t2p_l7760_a299b47d3f_425
                            value_428 = local_t2p_l7734_5feff3cfc7_89.get()
                            if value_428 is None:
                                raise PortableFault(1, None)
                            value_429 = value_428.get()
                            value_430 = len(value_429.cells)
                            value_431 = int(value_430) & ((1 << 64) - 1)
                            value_432 = float(value_431)
                            value_433 = value_427 < value_432
                            value_434 = value_433
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_434:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_435 = local_t2p_l7739_cdf8c1b8bf_156.get()
                                _stmt_stack[-1].append(value_435)
                                if value_435 is None:
                                    raise PortableFault(1, None)
                                value_436 = value_435.get()
                                _stmt_stack[-1].append(value_436)
                                value_437 = local_t2p_l7734_5feff3cfc7_89.get()
                                _stmt_stack[-1].append(value_437)
                                if value_437 is None:
                                    raise PortableFault(1, None)
                                value_438 = value_437.get()
                                _stmt_stack[-1].append(value_438)
                                value_439 = local_t2p_l7760_a299b47d3f_425
                                value_440 = value_439
                                if math.isnan(value_440):
                                    value_440 = 0
                                elif math.isinf(value_440):
                                    value_440 = ((1 << 64) - 1) if value_440 > 0 else 0
                                else:
                                    value_440 = int(value_440)
                                value_441 = int(value_440) & ((1 << 64) - 1)
                                if value_441 < 0 or value_441 >= len(value_438.cells):
                                    raise PortableFault(1, None)
                                value_442 = value_438.cells[value_441].get()
                                value_443 = value_436.capacity
                                try:
                                    value_436.cells.append(_Cell(value_442))
                                    value_444 = len(value_436.cells)
                                    value_436.capacity = value_443 if value_444 <= value_443 else max(value_444, max(1, value_443 * 2))
                                    if value_436.capacity != value_443:
                                        value_436.owner = object()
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
                                value_445 = local_t2p_l7760_a299b47d3f_425
                                value_446 = value_445 + 1.0
                                local_t2p_l7760_a299b47d3f_425 = value_446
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
                value_447 = local_t2p_l7739_cdf8c1b8bf_156.get()
                _stmt_stack[-1].append(value_447)
                if value_447 is None:
                    raise PortableFault(1, None)
                value_448 = value_447.get()
                _stmt_stack[-1].append(value_448)
                value_449 = 0.0
                if math.isnan(value_449):
                    value_449 = 0
                elif math.isinf(value_449):
                    value_449 = ((1 << 64) - 1) if value_449 > 0 else 0
                else:
                    value_449 = int(value_449)
                value_450 = int(value_449) & ((1 << 64) - 1)
                value_451 = local_t2p_l7739_cdf8c1b8bf_156.get()
                _stmt_stack[-1].append(value_451)
                if value_451 is None:
                    raise PortableFault(1, None)
                value_452 = value_451.get()
                _stmt_stack[-1].append(value_452)
                value_453 = len(value_452.cells)
                value_454 = int(value_453) & ((1 << 64) - 1)
                value_455 = float(value_454)
                value_456 = value_455
                if math.isnan(value_456):
                    value_456 = 0
                elif math.isinf(value_456):
                    value_456 = ((1 << 64) - 1) if value_456 > 0 else 0
                else:
                    value_456 = int(value_456)
                value_457 = int(value_456) & ((1 << 64) - 1)
                if value_450 < 0 or value_457 < value_450 or value_457 > len(value_448.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_458 = _roots.keep(bytearray())
                for value_459 in range(value_450, value_457):
                    value_460 = _roots.keep(value_448.cells[value_459].get())
                    if not (0 <= value_460 <= 65535) or int(value_460) != value_460:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_461 = int(value_460)
                    value_458.append(value_461 & 255)
                    value_458.append(value_461 >> 8)
                try:
                    value_462 = value_458.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_463 = value_462
                value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_463,))
                _stmt_stack[-1].append(value_464)
                _roots.operands[0].append(value_464)
                return value_464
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5 = False
def fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5, unit_4f482208d373, unit_7b3fe7ddb961, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_57308____05806cd6b5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0, argument1):
                        return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_1()
                    return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_regExpCall_54325____80d9d38c8f), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0, invoke, clone, state._function_code(unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_regExpSymbolMatch_41187_2c7b1326a0), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db, invoke, clone, state._function_code(unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_regExpSymbolMatchAll_43_1bf74486db), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolSearch_4495_a4c7c14100(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolSearch_4495_a4c7c14100, invoke, clone, state._function_code(unit_e6652cdee45c.fn_t2p_rt_regexp_ts_regExpSymbolSearch_4495_a4c7c14100), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_13()
                    return _Function(fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_regExpSymbolReplace_473_27ba2fc1a4), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1):
                        return unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_16()
                    return _Function(unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2, invoke, clone, state._function_code(unit_4f482208d373.fn_t2p_rt_regexp_ts_regExpSymbolSplit_50079_a33b332ca2), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4(state, value_3, value_6, value_9, value_12, value_15, value_18)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca = False
def fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_top_55561_done___in_d355c081ca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_55561____2dad2e6a6f(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829 = False
def fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_58156_done___in_c9581b8829 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_58156____fb69c11966(state)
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
