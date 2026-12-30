# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28 = False
def fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28(state, local_t2p_l1161_eed74e8b28_0, local_t2p_l1162_e6a8369cc0_1, local_t2p_l1163_0385e4fdb4_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28"
    global _linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28 = True
    with state._heap.frame(state, (local_t2p_l1161_eed74e8b28_0, local_t2p_l1162_e6a8369cc0_1, local_t2p_l1163_0385e4fdb4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1161_eed74e8b28_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6 == 3.0
                if value_7:
                    value_9 = local_t2p_l1163_0385e4fdb4_2.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_11)
                    value_8 = value_12
                else:
                    value_13 = local_t2p_l1163_0385e4fdb4_2.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._copy_722c8d56560652(value_13, False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_15)
                    value_8 = value_16
                local_t2p_l1164_4b9bf41520_16 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l1162_e6a8369cc0_1.get()
                value_19 = value_18 < 0.0
                if value_19:
                    try:
                        return None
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
                value_20 = local_t2p_l1161_eed74e8b28_0.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                local_t2p_l1165_8bd52573a1_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1165_8bd52573a1_24)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1161_eed74e8b28_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                value_29 = local_t2p_l1162_e6a8369cc0_1.get()
                value_30 = local_t2p_l1161_eed74e8b28_0.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypedElementSize_53290__0194a8fb65(state, value_33)
                value_35 = value_29 * value_34
                value_36 = value_28 + value_35
                local_t2p_l1166_b1b476dc6f_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l1161_eed74e8b28_0.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                value_41 = value_40 < 3.0
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l1165_8bd52573a1_24
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l1166_b1b476dc6f_36
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l1164_4b9bf41520_16
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, value_43, value_45, value_47)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_49 = local_t2p_l1164_4b9bf41520_16
                value_50 = value_49 < 0.0
                if value_50:
                    value_52 = local_t2p_l1164_4b9bf41520_16
                    value_53 = -(value_52)
                    value_51 = value_53
                else:
                    value_54 = local_t2p_l1164_4b9bf41520_16
                    value_51 = value_54
                local_t2p_l1167_fd2efa5cf4_54 = value_51
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1168_3f78e27409_55 = 1023.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1169_09211bbcc4_56 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_58 = local_t2p_l1164_4b9bf41520_16
                value_59 = local_t2p_l1164_4b9bf41520_16
                value_60 = value_58 != value_59
                if value_60:
                    try:
                        local_t2p_l1168_3f78e27409_55 = 2047.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l1169_09211bbcc4_56 = 0.5
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l1167_fd2efa5cf4_54 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_61 = local_t2p_l1167_fd2efa5cf4_54
                        if 0.0 == 0.0:
                            value_62 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_62 = 1.0 / 0.0
                        value_63 = value_61 == value_62
                        if value_63:
                            try:
                                local_t2p_l1168_3f78e27409_55 = 2047.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_64 = local_t2p_l1167_fd2efa5cf4_54
                                value_65 = value_64 == 0.0
                                if value_65:
                                    try:
                                        local_t2p_l1168_3f78e27409_55 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_66 = local_t2p_l1167_fd2efa5cf4_54
                                                value_67 = value_66 >= 2.0
                                                value_68 = value_67
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_68:
                                                break
                                            try:
                                                def value_69():
                                                    nonlocal local_t2p_l1164_4b9bf41520_16, local_t2p_l1166_b1b476dc6f_36, local_t2p_l1167_fd2efa5cf4_54, local_t2p_l1168_3f78e27409_55, local_t2p_l1169_09211bbcc4_56
                                                    try:
                                                        value_70 = local_t2p_l1167_fd2efa5cf4_54
                                                        if 2.0 == 0.0:
                                                            value_71 = float('nan') if value_70 == 0.0 or math.isnan(value_70) else math.copysign(float('inf'), value_70 * math.copysign(1.0, 2.0))
                                                        else:
                                                            value_71 = value_70 / 2.0
                                                        local_t2p_l1167_fd2efa5cf4_54 = value_71
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_72 = local_t2p_l1168_3f78e27409_55
                                                        value_73 = value_72 + 1.0
                                                        local_t2p_l1168_3f78e27409_55 = value_73
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_69()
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
                                        while True:
                                            try:
                                                value_74 = local_t2p_l1167_fd2efa5cf4_54
                                                value_75 = value_74 < 1.0
                                                value_76 = value_75
                                                if value_75:
                                                    value_77 = local_t2p_l1168_3f78e27409_55
                                                    value_78 = value_77 > 1.0
                                                    value_76 = value_78
                                                value_79 = value_76
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_79:
                                                break
                                            try:
                                                def value_80():
                                                    nonlocal local_t2p_l1164_4b9bf41520_16, local_t2p_l1166_b1b476dc6f_36, local_t2p_l1167_fd2efa5cf4_54, local_t2p_l1168_3f78e27409_55, local_t2p_l1169_09211bbcc4_56
                                                    try:
                                                        value_81 = local_t2p_l1167_fd2efa5cf4_54
                                                        value_82 = value_81 * 2.0
                                                        local_t2p_l1167_fd2efa5cf4_54 = value_82
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_83 = local_t2p_l1168_3f78e27409_55
                                                        value_84 = value_83 - 1.0
                                                        local_t2p_l1168_3f78e27409_55 = value_84
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_80()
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
                                        value_85 = local_t2p_l1167_fd2efa5cf4_54
                                        value_86 = value_85 < 1.0
                                        if value_86:
                                            def value_87():
                                                nonlocal local_t2p_l1164_4b9bf41520_16, local_t2p_l1166_b1b476dc6f_36, local_t2p_l1167_fd2efa5cf4_54, local_t2p_l1168_3f78e27409_55, local_t2p_l1169_09211bbcc4_56
                                                try:
                                                    local_t2p_l1168_3f78e27409_55 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_88 = local_t2p_l1167_fd2efa5cf4_54
                                                    local_t2p_l1169_09211bbcc4_56 = value_88
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_87()
                                        else:
                                            def value_89():
                                                nonlocal local_t2p_l1164_4b9bf41520_16, local_t2p_l1166_b1b476dc6f_36, local_t2p_l1167_fd2efa5cf4_54, local_t2p_l1168_3f78e27409_55, local_t2p_l1169_09211bbcc4_56
                                                try:
                                                    value_90 = local_t2p_l1167_fd2efa5cf4_54
                                                    value_91 = value_90 - 1.0
                                                    local_t2p_l1169_09211bbcc4_56 = value_91
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_89()
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l1169_09211bbcc4_56
                value_93 = value_92 * 4503599627370496.0
                local_t2p_l1170_35fe6f9258_93 = value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_95 = local_t2p_l1170_35fe6f9258_93
                if 4294967296.0 == 0.0:
                    value_96 = float('nan')
                else:
                    try:
                        value_96 = math.fmod(value_95, 4294967296.0)
                    except ValueError:
                        value_96 = float('nan')
                local_t2p_l1171_ea6239606a_96 = value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l1165_8bd52573a1_24
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l1166_b1b476dc6f_36
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l1171_ea6239606a_96
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, value_99, value_101, value_103)
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l1165_8bd52573a1_24
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l1166_b1b476dc6f_36
                value_108 = value_107 + 4.0
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l1170_35fe6f9258_93
                value_111 = local_t2p_l1171_ea6239606a_96
                value_112 = value_110 - value_111
                if 4294967296.0 == 0.0:
                    value_113 = float('nan') if value_112 == 0.0 or math.isnan(value_112) else math.copysign(float('inf'), value_112 * math.copysign(1.0, 4294967296.0))
                else:
                    value_113 = value_112 / 4294967296.0
                value_114 = local_t2p_l1168_3f78e27409_55
                value_115 = value_114 * 1048576.0
                value_116 = value_113 + value_115
                value_117 = local_t2p_l1164_4b9bf41520_16
                value_118 = value_117 < 0.0
                value_119 = value_118
                if not value_118:
                    value_120 = local_t2p_l1164_4b9bf41520_16
                    value_121 = value_120 == 0.0
                    value_122 = value_121
                    if value_121:
                        value_123 = local_t2p_l1164_4b9bf41520_16
                        if value_123 == 0.0:
                            value_124 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_123))
                        else:
                            value_124 = 1.0 / value_123
                        value_125 = value_124 < 0.0
                        value_122 = value_125
                    value_119 = value_122
                if value_119:
                    value_126 = 2147483648.0
                else:
                    value_126 = 0.0
                value_127 = value_116 + value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_storeWord_53542____d22e4a807f(state, value_106, value_109, value_128)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378 = False
def fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, local_t2p_l1243_5b54c06045_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378"
    global _linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378 = True
    with state._heap.frame(state, (local_t2p_l1243_5b54c06045_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1243_5b54c06045_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1243_5b54c06045_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                    value_11 = value_10 == 3
                    value_5 = value_11
                if value_5:
                    try:
                        value_12 = local_t2p_l1243_5b54c06045_0.get()
                        if value_12.tag != 7:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                        if value_15.tag != 3:
                            raise PortableFault(1, None)
                        value_16 = value_15._read(2)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        return value_18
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
                value_19 = _Cell("t2p: this array operation needs its source receiver protocol")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
                _stmt_stack[-1].append(value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717 = False
def fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, local_t2p_l1272_9f2f24446b_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717"
    global _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717 = True
    with state._heap.frame(state, (local_t2p_l1272_9f2f24446b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1272_9f2f24446b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = _Cell("get [Symbol.species]")
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(0.0)
                            _stmt_stack[-1].append(value_6)
                            def value_7():
                                def invoke(argument0, argument1):
                                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_7()
                                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_speciesThis_67086____7b0c3b9e4a), (state, ))
                            value_8 = _roots.keep(value_7())
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_5, value_6, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l1273_f9a4ae6046_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l1273_f9a4ae6046_10)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_12 = None
                            try:
                                value_14 = local_t2p_l1272_9f2f24446b_0.get()
                                if value_14.tag != 7:
                                    raise PortableFault(1, None)
                                value_15 = value_14._read(0)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_13 = value_16
                            except PortableFault as value_17:
                                value_12 = value_17
                                value_13 = None
                            value_18 = local_t2p_l1273_f9a4ae6046_10
                            value_19 = _storage._copy_722c8d56560652(value_18, False)
                            if value_12 is not None:
                                raise value_12
                            value_13._cell(7).value = _storage._store_722c8d56560652(value_13._cell(7).value, value_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l1272_9f2f24446b_0.get()
                            _stmt_stack[-1].append(value_20)
                            if value_20.tag != 7:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("species")
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1273_f9a4ae6046_10
                            value_27 = _storage._copy_722c8d56560652(value_26, False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_29)
                            state._heap.poll()
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_22, value_25, value_28, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db = False
def fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, local_t2p_l1316_94b83c0777_0, local_t2p_l1317_65ba9e4b78_1, local_t2p_l1318_7602cd944c_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db"
    global _linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db = True
    with state._heap.frame(state, (local_t2p_l1316_94b83c0777_0, local_t2p_l1317_65ba9e4b78_1, local_t2p_l1318_7602cd944c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1316_94b83c0777_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("length")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1318_7602cd944c_2.get()
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_5, value_6, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l1316_94b83c0777_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("name")
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1317_65ba9e4b78_1.get()
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_16, value_17, value_21, value_22, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5 = False
def fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5(state, local_t2p_l1359_dba9e304f4_0, local_t2p_l1360_d60e91241d_1):
    "Generated function: fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5"
    global _linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5 = True
    with state._heap.frame(state, (local_t2p_l1359_dba9e304f4_0, local_t2p_l1360_d60e91241d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8 = False
def fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8(state, local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1):
    "Generated function: fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8"
    global _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsCreateNativeReceiver_84_1d5c90aad8 = True
    with state._heap.frame(state, (local_t2p_l1419_3bca362783_0, local_t2p_l1420_5cc24457d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1419_3bca362783_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1420_5cc24457d0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee = False
def fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee(state, local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1):
    "Generated function: fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee"
    global _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsOrdinaryToPrimitive_125_c0f3bca4ee = True
    with state._heap.frame(state, (local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1714_0656b8ade9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1715_87f095d5a5_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26 = False
def fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, local_t2p_l1790_450274f35e_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26"
    global _linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26 = True
    with state._heap.frame(state, (local_t2p_l1790_450274f35e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1790_450274f35e_0.get()
                    value_3 = _storage._read_tag_722c8d56560652(value_2, None)
                    local_t2p_l1791_50f7ecbecc_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1791_50f7ecbecc_3
                    value_6 = value_5 == 0
                    if value_6:
                        try:
                            return "undefined"
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l1791_50f7ecbecc_3
                            value_8 = value_7 == 1
                            if value_8:
                                try:
                                    return "object"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_9 = local_t2p_l1791_50f7ecbecc_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l1791_50f7ecbecc_3
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return("boolean")
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_11()
                                    else:
                                        def value_12():
                                            nonlocal local_t2p_l1791_50f7ecbecc_3
                                            with _roots.heap.statement_context:
                                                value_13 = local_t2p_l1791_50f7ecbecc_3
                                                value_14 = value_13 == 3
                                                if value_14:
                                                    with _roots.heap.statement_context:
                                                        raise _Return("number")
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_15 = local_t2p_l1791_50f7ecbecc_3
                                                        value_16 = value_15 == 5
                                                        if value_16:
                                                            with _roots.heap.statement_context:
                                                                raise _Return("string")
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_17 = local_t2p_l1791_50f7ecbecc_3
                                                                value_18 = value_17 == 4
                                                                if value_18:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("string")
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_19 = local_t2p_l1791_50f7ecbecc_3
                                                                        value_20 = value_19 == 6
                                                                        if value_20:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return("symbol")
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_21 = local_t2p_l1791_50f7ecbecc_3
                                                                                value_22 = value_21 == 8
                                                                                if value_22:
                                                                                    def value_23():
                                                                                        nonlocal local_t2p_l1791_50f7ecbecc_3
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return("bigint")
                                                                                    value_23()
                                                                                else:
                                                                                    def value_24():
                                                                                        nonlocal local_t2p_l1791_50f7ecbecc_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_25 = local_t2p_l1791_50f7ecbecc_3
                                                                                            value_26 = value_25 == 7
                                                                                            if value_26:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_27 = local_t2p_l1790_450274f35e_0.get()
                                                                                                    _stmt_stack[-1].append(value_27)
                                                                                                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                                                                                                    _stmt_stack[-1].append(value_28)
                                                                                                    value_29 = _Cell(value_28)
                                                                                                    _stmt_stack[-1].append(value_29)
                                                                                                    value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_29)
                                                                                                    if value_30:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            raise _Return("function")
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return("object")
                                                                                            else:
                                                                                                pass
                                                                                    value_24()
                                        value_12()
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

_linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0 = False
def fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0(state, local_t2p_l1863_e76151f006_0, local_t2p_l1864_a067946e3c_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0"
    global _linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0, unit_4d89f1d7a209, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_bigintCompareText_142424__dbd9f81ac0 = True
    with state._heap.frame(state, (local_t2p_l1863_e76151f006_0, local_t2p_l1864_a067946e3c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1863_e76151f006_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_4)
                local_t2p_l1865_3054ec7dc7_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l1864_a067946e3c_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_8)
                local_t2p_l1866_e0aae943ee_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l1865_3054ec7dc7_5
                value_12 = local_t2p_l1866_e0aae943ee_9
                value_13 = value_11 != value_12
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1865_3054ec7dc7_5
                        if value_14:
                            value_16 = -(1.0)
                            value_15 = value_16
                        else:
                            value_15 = 1.0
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
                value_17 = local_t2p_l1863_e76151f006_0.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1864_a067946e3c_1.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_digitTextCompare_142199___edad7b806e(state, value_20, value_24)
                local_t2p_l1867_e9ac9d80de_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l1865_3054ec7dc7_5
                if value_27:
                    value_29 = local_t2p_l1867_e9ac9d80de_25
                    value_30 = -(value_29)
                    value_28 = value_30
                else:
                    value_31 = local_t2p_l1867_e9ac9d80de_25
                    value_28 = value_31
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa = False
def fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa(state, local_t2p_l1883_7eedaf20ca_0):
    "Generated function: fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa"
    global _linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_primitiveToBigInt_145223__3048d9f4fa = True
    with state._heap.frame(state, (local_t2p_l1883_7eedaf20ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1883_7eedaf20ca_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 8
                if value_4:
                    try:
                        value_5 = local_t2p_l1883_7eedaf20ca_0.get()
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _roots.operands[0].append(value_6)
                        return value_6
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
                value_7 = local_t2p_l1883_7eedaf20ca_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 2
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell(False)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l1883_7eedaf20ca_0.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11.tag != 2:
                                    raise PortableFault(1, None)
                                value_12 = value_11._read(0)
                                if value_12:
                                    value_13 = 1.0
                                else:
                                    value_13 = 0.0
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _roots.keep(_Vector([value_14], 1))
                                local_t2p_l1884_e2935acd67_15 = _roots.bind(_Cell(value_15))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l1884_e2935acd67_15)
                            value_18 = value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_10, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l1883_7eedaf20ca_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                value_23 = value_22 == 4
                if value_23:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l1883_7eedaf20ca_0.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24.tag != 4:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, value_26)
                            _stmt_stack[-1].append(value_27)
                            local_t2p_l1885_76ecdb8310_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l1885_76ecdb8310_27)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_29 = local_t2p_l1885_76ecdb8310_27
                            value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                            value_31 = value_30 == 8
                            if value_31:
                                try:
                                    value_32 = local_t2p_l1885_76ecdb8310_27
                                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                                    _roots.operands[0].append(value_33)
                                    return value_33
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
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l1883_7eedaf20ca_0.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36.tag != 4:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            value_38 = "Cannot convert " + value_37
                            value_39 = value_38 + " to a BigInt"
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_35, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_42)
                            _stmt_stack[-1].append(value_43)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_44)
                            state._heap.poll()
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
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l1883_7eedaf20ca_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._read_tag_722c8d56560652(value_45, _roots.operands[-1])
                value_47 = value_46 == 6
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1883_7eedaf20ca_0.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48.tag != 6:
                            raise PortableFault(1, None)
                        value_49 = value_48._read(0)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_50)
                        value_52 = "Cannot convert " + value_51
                        value_53 = value_52 + " to a BigInt"
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l1883_7eedaf20ca_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_58)
                value_60 = "Cannot convert " + value_59
                value_61 = value_60 + " to a BigInt"
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565 = False
def fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565(state):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565"
    global _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsBigIntGlobal_147973____8b41647565 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("BigInt")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCall_145864____070c505b79(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCall_145864____070c505b79, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintCall_145864____070c505b79), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l1913_c6d270a1f2_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1913_c6d270a1f2_9)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_11 = local_t2p_l1913_c6d270a1f2_9
                            value_12 = _storage._copy_722c8d56560652(value_11, False)
                            state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4.value, value_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1913_c6d270a1f2_9
                            value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                            value_15 = value_14 == 7
                            if value_15:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l1913_c6d270a1f2_9
                                    if value_16.tag != 7:
                                        raise PortableFault(1, None)
                                    value_17 = value_16._read(0)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, value_19, value_23, value_24, value_25, value_26)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("constructor")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l1913_c6d270a1f2_9
                            value_32 = _storage._copy_722c8d56560652(value_31, False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(False)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(True)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_29, value_30, value_33, value_34, value_35, value_36)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_38 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("toString")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("toString")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(0.0)
                            _stmt_stack[-1].append(value_42)
                            def value_43():
                                def invoke(argument0, argument1):
                                    return unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_43()
                                return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintToStringMethod_1462_de7831c943), (state, ))
                            value_44 = _roots.keep(value_43())
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_41, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_39, value_40, value_47, value_48, value_49, value_50)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_52 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(0.0)
                            _stmt_stack[-1].append(value_56)
                            def value_57():
                                def invoke(argument0, argument1):
                                    return unit_73e301235121.fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_57()
                                return _Function(unit_73e301235121.fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d), (state, ))
                            value_58 = _roots.keep(value_57())
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_55, value_56, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_53, value_54, value_61, value_62, value_63, value_64)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_66 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell("toLocaleString")
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("toLocaleString")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(0.0)
                            _stmt_stack[-1].append(value_70)
                            def value_71():
                                def invoke(argument0, argument1):
                                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_71()
                                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f), (state, ))
                            value_72 = _roots.keep(value_71())
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_69, value_70, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(False)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(True)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(True)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_67, value_68, value_75, value_76, value_77, value_78)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_80 = state.global_t2p_rt_core_ts_bigintPrototype_139139____83fd331e71.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = "BigInt"
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                            _stmt_stack[-1].append(value_86)
                            state._heap.poll()
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_81, value_84, value_87, value_88, value_89, value_90)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_92 = state.global_t2p_rt_core_ts_bigintGlobalCache_139247__9731ad94a4.get()
                value_93 = _storage._copy_722c8d56560652(value_92, False)
                _roots.operands[0].append(value_93)
                return value_93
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

_linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947 = False
def fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947(state, local_t2p_l2031_33834f0902_0, local_t2p_l2032_92ed1c5f80_1, local_t2p_l2033_b77441ff6e_2):
    "Generated function: fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947"
    global _linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947 = True
    with state._heap.frame(state, (local_t2p_l2031_33834f0902_0, local_t2p_l2032_92ed1c5f80_1, local_t2p_l2033_b77441ff6e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2031_33834f0902_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2032_92ed1c5f80_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2033_b77441ff6e_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_5, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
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

_linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43 = False
def fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, local_t2p_l2054_6957ba8b43_0, local_t2p_l2055_903339b70d_1):
    "Generated function: fn_t2p_rt_core_ts_argUnits_163799____4650281b43"
    global _linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43, unit_51fda80c043a, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_argUnits_163799____4650281b43 = True
    with state._heap.frame(state, (local_t2p_l2054_6957ba8b43_0, local_t2p_l2055_903339b70d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2054_6957ba8b43_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2055_903339b70d_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736 = False
def fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736(state, local_t2p_l2066_d5a66c5a64_0, local_t2p_l2067_d8eca857ac_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736"
    global _linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_rejectRegExp_165155____679b431736 = True
    with state._heap.frame(state, (local_t2p_l2066_d5a66c5a64_0, local_t2p_l2067_d8eca857ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2066_d5a66c5a64_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2067_d8eca857ac_1.get()
                        value_8 = value_7 + " must not be a regular expression"
                        value_9 = "First argument to String.prototype." + value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520 = False
def fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520(state, local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520"
    global _linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520 = True
    with state._heap.frame(state, (local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2158_8e8c6bef3e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("trim")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, value_5, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b = False
def fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b(state, local_t2p_l2203_03124d8564_0, local_t2p_l2204_b1cee2ea92_1):
    "Generated function: fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b"
    global _linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b = True
    with state._heap.frame(state, (local_t2p_l2203_03124d8564_0, local_t2p_l2204_b1cee2ea92_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2203_03124d8564_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l2203_03124d8564_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("String.prototype.split called on null or undefined")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        _roots.operands[0].append(value_11)
                        return value_11
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l2204_b1cee2ea92_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2205_6b8e7f2aa9_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2205_6b8e7f2aa9_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l2204_b1cee2ea92_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2206_50b2a06aa9_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2206_50b2a06aa9_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l2205_6b8e7f2aa9_15
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("split")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l2207_7e6b794f58_26 = value_26
                _roots.scopes[-1].append(local_t2p_l2207_7e6b794f58_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l2207_7e6b794f58_26
                value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                value_30 = value_29 != 0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l2207_7e6b794f58_26
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l2205_6b8e7f2aa9_15
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            try:
                                value_37 = local_t2p_l2203_03124d8564_0.get()
                                value_38 = _storage._copy_722c8d56560652(value_37, False)
                                value_39 = _Cell(value_38)
                                value_40 = local_t2p_l2206_50b2a06aa9_20
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                value_42 = _Cell(value_41)
                                value_43 = _Vector([value_39, value_42], 2)
                                local_t2p_l2208_2e513eded3_43 = _roots.bind(_Cell(value_43))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = _roots.keep(local_t2p_l2208_2e513eded3_43)
                            value_46 = value_45
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_36, value_47)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l2203_03124d8564_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("split")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_51, value_52)
                local_t2p_l2209_153e489c1a_53 = value_53
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l2206_50b2a06aa9_20
                value_56 = _storage._read_tag_722c8d56560652(value_55, _roots.operands[-1])
                value_57 = value_56 == 0
                if value_57:
                    value_58 = 4294967295.0
                else:
                    value_59 = local_t2p_l2206_50b2a06aa9_20
                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_61)
                    value_58 = value_62
                local_t2p_l2210_b4a30a906c_62 = value_58
            except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = local_t2p_l2205_6b8e7f2aa9_15
                        value_65 = _storage._copy_722c8d56560652(value_64, False)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_66)
                        value_68 = value_67.encode('utf-16-le')
                        def value_69(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_70 = _roots.keep(value_69(value_68))
                        local_t2p_l2211_88f19e068a_70 = _roots.bind(_Cell(value_70))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l2211_88f19e068a_70)
                    value_73 = value_72
                local_t2p_l2212_cbd54913f3_73 = value_73
                _roots.scopes[-1].append(local_t2p_l2212_cbd54913f3_73)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = _Vector([], 0)
                        local_t2p_l2213_3f617efb4d_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l2213_3f617efb4d_75)
                    value_78 = value_77
                local_t2p_l2214_f5d40c78d1_78 = value_78
                _roots.scopes[-1].append(local_t2p_l2214_f5d40c78d1_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l2210_b4a30a906c_62
                value_81 = value_80 == 0.0
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l2214_f5d40c78d1_78
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        _roots.operands[0].append(value_84)
                        return value_84
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l2205_6b8e7f2aa9_15
                value_86 = _storage._read_tag_722c8d56560652(value_85, _roots.operands[-1])
                value_87 = value_86 == 0
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l2214_f5d40c78d1_78
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l2209_153e489c1a_53
                        value_91 = value_90
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = value_89.capacity
                        try:
                            value_89.cells.append(_Cell(value_92))
                            value_94 = len(value_89.cells)
                            value_89.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                            if value_89.capacity != value_93:
                                value_89.owner = object()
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
                        value_95 = local_t2p_l2214_f5d40c78d1_78
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        _roots.operands[0].append(value_97)
                        return value_97
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l2209_153e489c1a_53
                        value_99 = value_98.encode('utf-16-le')
                        def value_100(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_101 = value_100(value_99)
                        local_t2p_l2215_cc92003ec6_101 = _roots.bind(_Cell(value_101))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = _roots.keep(local_t2p_l2215_cc92003ec6_101)
                    value_104 = value_103
                local_t2p_l2216_a79b808d12_104 = value_104
                _roots.scopes[-1].append(local_t2p_l2216_a79b808d12_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l2212_cbd54913f3_73
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106.get()
                _stmt_stack[-1].append(value_107)
                value_108 = len(value_107.cells)
                value_109 = int(value_108) & ((1 << 64) - 1)
                value_110 = float(value_109)
                value_111 = value_110 == 0.0
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l2210_b4a30a906c_62
                        value_113 = local_t2p_l2216_a79b808d12_104
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = len(value_114.cells)
                        value_116 = int(value_115) & ((1 << 64) - 1)
                        value_117 = float(value_116)
                        value_118 = value_112 < value_117
                        if value_118:
                            value_120 = local_t2p_l2210_b4a30a906c_62
                            value_119 = value_120
                        else:
                            value_121 = local_t2p_l2216_a79b808d12_104
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = len(value_122.cells)
                            value_124 = int(value_123) & ((1 << 64) - 1)
                            value_125 = float(value_124)
                            value_119 = value_125
                        local_t2p_l2217_917c6f84b1_125 = value_119
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l2218_286f39190c_126 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_128 = local_t2p_l2218_286f39190c_126
                                    value_129 = local_t2p_l2217_917c6f84b1_125
                                    value_130 = value_128 < value_129
                                    value_131 = value_130
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_131:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_132 = local_t2p_l2214_f5d40c78d1_78
                                        if value_132 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_132.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = local_t2p_l2216_a79b808d12_104
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = local_t2p_l2218_286f39190c_126
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = local_t2p_l2218_286f39190c_126
                                        value_139 = value_138 + 1.0
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_135, value_137, value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = value_133.capacity
                                        try:
                                            value_133.cells.append(_Cell(value_141))
                                            value_143 = len(value_133.cells)
                                            value_133.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
                                            if value_133.capacity != value_142:
                                                value_133.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_144 = local_t2p_l2218_286f39190c_126
                                        value_145 = value_144 + 1.0
                                        local_t2p_l2218_286f39190c_126 = value_145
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
                        value_146 = local_t2p_l2214_f5d40c78d1_78
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_147)
                        _stmt_stack[-1].append(value_148)
                        _roots.operands[0].append(value_148)
                        return value_148
                    except (_Return, _Thrown) as _stmt_error:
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
                value_149 = local_t2p_l2216_a79b808d12_104
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                _stmt_stack[-1].append(value_150)
                value_151 = len(value_150.cells)
                value_152 = int(value_151) & ((1 << 64) - 1)
                value_153 = float(value_152)
                value_154 = value_153 == 0.0
                if value_154:
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l2214_f5d40c78d1_78
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l2209_153e489c1a_53
                        value_158 = value_157
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = value_156.capacity
                        try:
                            value_156.cells.append(_Cell(value_159))
                            value_161 = len(value_156.cells)
                            value_156.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                            if value_156.capacity != value_160:
                                value_156.owner = object()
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
                        value_162 = local_t2p_l2214_f5d40c78d1_78
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_163)
                        _stmt_stack[-1].append(value_164)
                        _roots.operands[0].append(value_164)
                        return value_164
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2219_71a3c29293_164 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = local_t2p_l2216_a79b808d12_104
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l2212_cbd54913f3_73
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(0.0)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_167, value_169, value_170)
                local_t2p_l2220_a1cb645d3d_171 = value_171
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_173 = local_t2p_l2220_a1cb645d3d_171
                        value_174 = value_173 >= 0.0
                        value_175 = value_174
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_175:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_176 = local_t2p_l2214_f5d40c78d1_78
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l2216_a79b808d12_104
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l2219_71a3c29293_164
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l2220_a1cb645d3d_171
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_179, value_181, value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = value_177.capacity
                            try:
                                value_177.cells.append(_Cell(value_184))
                                value_186 = len(value_177.cells)
                                value_177.capacity = value_185 if value_186 <= value_185 else max(value_186, max(1, value_185 * 2))
                                if value_177.capacity != value_185:
                                    value_177.owner = object()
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
                            value_187 = local_t2p_l2214_f5d40c78d1_78
                            if value_187 is None:
                                raise PortableFault(1, None)
                            value_188 = value_187.get()
                            _stmt_stack[-1].append(value_188)
                            value_189 = len(value_188.cells)
                            value_190 = int(value_189) & ((1 << 64) - 1)
                            value_191 = float(value_190)
                            value_192 = local_t2p_l2210_b4a30a906c_62
                            value_193 = value_191 == value_192
                            if value_193:
                                _stmt_stack.append([])
                                try:
                                    value_194 = local_t2p_l2214_f5d40c78d1_78
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    _roots.operands[0].append(value_196)
                                    return value_196
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_197 = local_t2p_l2220_a1cb645d3d_171
                            value_198 = local_t2p_l2212_cbd54913f3_73
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            value_200 = len(value_199.cells)
                            value_201 = int(value_200) & ((1 << 64) - 1)
                            value_202 = float(value_201)
                            value_203 = value_197 + value_202
                            local_t2p_l2219_71a3c29293_164 = value_203
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_204 = local_t2p_l2216_a79b808d12_104
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = local_t2p_l2212_cbd54913f3_73
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l2219_71a3c29293_164
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_205, value_207, value_209)
                            local_t2p_l2220_a1cb645d3d_171 = value_210
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_211 = local_t2p_l2214_f5d40c78d1_78
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211.get()
                _stmt_stack[-1].append(value_212)
                value_213 = local_t2p_l2216_a79b808d12_104
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = local_t2p_l2219_71a3c29293_164
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l2216_a79b808d12_104
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217.get()
                _stmt_stack[-1].append(value_218)
                value_219 = len(value_218.cells)
                value_220 = int(value_219) & ((1 << 64) - 1)
                value_221 = float(value_220)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_214, value_216, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = value_212.capacity
                try:
                    value_212.cells.append(_Cell(value_223))
                    value_225 = len(value_212.cells)
                    value_212.capacity = value_224 if value_225 <= value_224 else max(value_225, max(1, value_224 * 2))
                    if value_212.capacity != value_224:
                        value_212.owner = object()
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
                value_226 = local_t2p_l2214_f5d40c78d1_78
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_227)
                _stmt_stack[-1].append(value_228)
                _roots.operands[0].append(value_228)
                return value_228
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943(state, local_t2p_l2365_28709fb8c6_0, local_t2p_l2366_fa80a698da_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseRangeContains_190053__45911be943"
    with state._heap.frame(state, (local_t2p_l2365_28709fb8c6_0, local_t2p_l2366_fa80a698da_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l2367_4ccd34bbf2_2 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l2365_28709fb8c6_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                if 2.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                else:
                    value_9 = value_8 / 2.0
                local_t2p_l2368_391cf6e2d5_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_11 = local_t2p_l2367_4ccd34bbf2_2
                        value_12 = local_t2p_l2368_391cf6e2d5_9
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
                            value_15 = local_t2p_l2367_4ccd34bbf2_2
                            value_16 = local_t2p_l2368_391cf6e2d5_9
                            value_17 = local_t2p_l2367_4ccd34bbf2_2
                            value_18 = value_16 - value_17
                            value_19 = local_t2p_l2368_391cf6e2d5_9
                            value_20 = local_t2p_l2367_4ccd34bbf2_2
                            value_21 = value_19 - value_20
                            if 2.0 == 0.0:
                                value_22 = float('nan')
                            else:
                                try:
                                    value_22 = math.fmod(value_21, 2.0)
                                except ValueError:
                                    value_22 = float('nan')
                            value_23 = value_18 - value_22
                            if 2.0 == 0.0:
                                value_24 = float('nan') if value_23 == 0.0 or math.isnan(value_23) else math.copysign(float('inf'), value_23 * math.copysign(1.0, 2.0))
                            else:
                                value_24 = value_23 / 2.0
                            value_25 = value_15 + value_24
                            local_t2p_l2369_25b630f2fa_25 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l2366_fa80a698da_1.get()
                            value_28 = local_t2p_l2365_28709fb8c6_0.get()
                            _stmt_stack[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l2369_25b630f2fa_25
                            value_31 = value_30 * 2.0
                            value_32 = value_31
                            if math.isnan(value_32):
                                value_32 = 0
                            elif math.isinf(value_32):
                                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                            else:
                                value_32 = int(value_32)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            if value_33 < 0 or value_33 >= len(value_29.cells):
                                raise PortableFault(1, None)
                            value_34 = value_29.cells[value_33].get()
                            value_35 = value_27 < value_34
                            if value_35:
                                try:
                                    value_36 = local_t2p_l2369_25b630f2fa_25
                                    local_t2p_l2368_391cf6e2d5_9 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l2366_fa80a698da_1.get()
                                    value_38 = local_t2p_l2365_28709fb8c6_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2369_25b630f2fa_25
                                    value_41 = value_40 * 2.0
                                    value_42 = value_41 + 1.0
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_39.cells[value_44].get()
                                    value_46 = value_37 > value_45
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l2367_4ccd34bbf2_2, local_t2p_l2368_391cf6e2d5_9, local_t2p_l2369_25b630f2fa_25
                                            try:
                                                value_48 = local_t2p_l2369_25b630f2fa_25
                                                value_49 = value_48 + 1.0
                                                local_t2p_l2367_4ccd34bbf2_2 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    else:
                                        def value_50():
                                            nonlocal local_t2p_l2367_4ccd34bbf2_2, local_t2p_l2368_391cf6e2d5_9, local_t2p_l2369_25b630f2fa_25
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_50()
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590 = False
def fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590(state, local_t2p_l2394_09b31e8bbe_0):
    "Generated function: fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590"
    global _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsStringLowerCaseBuiltin__6b21a71590 = True
    with state._heap.frame(state, (local_t2p_l2394_09b31e8bbe_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2394_09b31e8bbe_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l2395_24c24955ca_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l2395_24c24955ca_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_stringToLowerCase_191893__85597c953b(state, value_4, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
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

_linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c = False
def fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, local_t2p_l2432_aefe558300_0, local_t2p_l2433_d9b92b555e_1, local_t2p_l2434_8b4f865e85_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c"
    global _linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c = True
    with state._heap.frame(state, (local_t2p_l2432_aefe558300_0, local_t2p_l2433_d9b92b555e_1, local_t2p_l2434_8b4f865e85_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2432_aefe558300_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    try:
                        value_7 = local_t2p_l2434_8b4f865e85_2.get()
                        return value_7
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
                value_8 = local_t2p_l2432_aefe558300_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_10)
                local_t2p_l2435_e2d637ac33_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l2435_e2d637ac33_11
                value_14 = value_13 < 0.0
                if value_14:
                    try:
                        value_15 = local_t2p_l2433_d9b92b555e_1.get()
                        value_16 = local_t2p_l2435_e2d637ac33_11
                        value_17 = value_15 + value_16
                        local_t2p_l2436_95b0ca7cbf_17 = value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2436_95b0ca7cbf_17
                        value_20 = value_19 < 0.0
                        if value_20:
                            value_21 = 0.0
                        else:
                            value_22 = local_t2p_l2436_95b0ca7cbf_17
                            value_21 = value_22
                        return value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l2435_e2d637ac33_11
                value_24 = local_t2p_l2433_d9b92b555e_1.get()
                value_25 = value_23 > value_24
                if value_25:
                    value_27 = local_t2p_l2433_d9b92b555e_1.get()
                    value_26 = value_27
                else:
                    value_28 = local_t2p_l2435_e2d637ac33_11
                    value_26 = value_28
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b = False
def fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b(state, local_t2p_l2548_f7114f6555_0, local_t2p_l2549_8e839331d5_1):
    "Generated function: fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b"
    global _linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayForEach_204127____099ccbce6b = True
    with state._heap.frame(state, (local_t2p_l2548_f7114f6555_0, local_t2p_l2549_8e839331d5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2548_f7114f6555_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2550_631005aba6_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2549_8e839331d5_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2551_8c75d7a2aa_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2551_8c75d7a2aa_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l2551_8c75d7a2aa_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l2549_8e839331d5_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2552_532de5ce98_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2552_532de5ce98_20)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2553_eb9a87f8f5_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2553_eb9a87f8f5_21
                            value_24 = local_t2p_l2550_631005aba6_6
                            value_25 = value_23 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2548_f7114f6555_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l2553_eb9a87f8f5_21
                                        local_t2p_l2554_6908a723ec_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l2554_6908a723ec_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l2554_6908a723ec_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_29, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l2551_8c75d7a2aa_11
                                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l2552_532de5ce98_20
                                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        def value_47():
                                            nonlocal local_t2p_l2550_631005aba6_6, local_t2p_l2553_eb9a87f8f5_21
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_48 = local_t2p_l2548_f7114f6555_0.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _storage._copy_722c8d56560652(value_48, False)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l2553_eb9a87f8f5_21
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_50, value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l2553_eb9a87f8f5_21
                                                    value_56 = value_55
                                                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                                    _stmt_stack[-1].append(value_57)
                                                    state._heap.poll()
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = local_t2p_l2548_f7114f6555_0.get()
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _roots.keep(_Vector([value_54, value_58, value_61], 3))
                                                    local_t2p_l2555_01ba3e12d7_62 = _roots.bind(_Cell(value_62))
                                                value_64 = _roots.keep(local_t2p_l2555_01ba3e12d7_62)
                                                value_65 = value_64
                                            return value_65
                                        value_66 = _roots.keep(value_47())
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_43, value_46, value_67)
                                        _stmt_stack[-1].append(value_68)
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
                                value_69 = local_t2p_l2553_eb9a87f8f5_21
                                value_70 = value_69 + 1.0
                                local_t2p_l2553_eb9a87f8f5_21 = value_70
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
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_71)
                state._heap.poll()
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d(state, local_t2p_l2736_cb9a03fa13_0, local_t2p_l2737_844783ef6a_1, local_t2p_l2738_8852c151a6_2):
    "Generated function: fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d"
    with state._heap.frame(state, (local_t2p_l2736_cb9a03fa13_0, local_t2p_l2737_844783ef6a_1, local_t2p_l2738_8852c151a6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l2739_4a749b00f8_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l2739_4a749b00f8_4)
                    value_7 = value_6
                local_t2p_l2740_876a097b68_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2740_876a097b68_7)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2741_3ccf936f28_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l2741_3ccf936f28_8
                            value_11 = local_t2p_l2738_8852c151a6_2.get()
                            value_12 = value_10 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l2740_876a097b68_7
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l2736_cb9a03fa13_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2737_844783ef6a_1.get()
                                value_19 = local_t2p_l2741_3ccf936f28_8
                                value_20 = value_18 + value_19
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
                                value_23 = value_17.cells[value_22].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = value_15.capacity
                                try:
                                    value_15.cells.append(_Cell(value_24))
                                    value_26 = len(value_15.cells)
                                    value_15.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_15.capacity != value_25:
                                        value_15.owner = object()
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
                                value_27 = local_t2p_l2741_3ccf936f28_8
                                value_28 = value_27 + 1.0
                                local_t2p_l2741_3ccf936f28_8 = value_28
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
                value_29 = local_t2p_l2740_876a097b68_7
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55 = False
def fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, local_t2p_l2922_03dfb49f2b_0, local_t2p_l2923_ad271c2979_1):
    "Generated function: fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55"
    global _linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55 = True
    with state._heap.frame(state, (local_t2p_l2922_03dfb49f2b_0, local_t2p_l2923_ad271c2979_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2924_edf74d251e_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2924_edf74d251e_3)
                    value_6 = value_5
                local_t2p_l2925_dc1e7ef6a5_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2925_dc1e7ef6a5_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2922_03dfb49f2b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("CreateListFromArrayLike called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
                        value_13 = local_t2p_l2925_dc1e7ef6a5_6
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l2922_03dfb49f2b_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("length")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_19)
                local_t2p_l2926_6ab9830b34_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2927_e8a0277a4c_21 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2926_6ab9830b34_20
                value_24 = value_23 > 0.0
                if value_24:
                    try:
                        value_25 = local_t2p_l2926_6ab9830b34_20
                        value_26 = local_t2p_l2926_6ab9830b34_20
                        if 1.0 == 0.0:
                            value_27 = float('nan')
                        else:
                            try:
                                value_27 = math.fmod(value_26, 1.0)
                            except ValueError:
                                value_27 = float('nan')
                        value_28 = value_25 - value_27
                        local_t2p_l2927_e8a0277a4c_21 = value_28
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
                value_29 = local_t2p_l2926_6ab9830b34_20
                if 0.0 == 0.0:
                    value_30 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_30 = 1.0 / 0.0
                value_31 = value_29 == value_30
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l2927_e8a0277a4c_21
                    value_34 = value_33 > 65536.0
                    value_32 = value_34
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2923_ad271c2979_1.get()
                        value_36 = value_35 + " argument list exceeds the admitted 65536-element resource bound"
                        value_37 = "t2p: " + value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
                        _stmt_stack[-1].append(value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l2925_dc1e7ef6a5_6
                        _roots.operands[0].append(value_40)
                        return value_40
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
                try:
                    local_t2p_l2928_99ec78c52f_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l2928_99ec78c52f_40
                            value_43 = local_t2p_l2927_e8a0277a4c_21
                            value_44 = value_42 < value_43
                            value_45 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_45:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l2925_dc1e7ef6a5_6
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l2922_03dfb49f2b_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._copy_722c8d56560652(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l2928_99ec78c52f_40
                                        local_t2p_l2929_f30514be7d_51 = value_51
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = local_t2p_l2929_f30514be7d_51
                                    value_54 = value_53 == 0.0
                                    if value_54:
                                        value_55 = "0"
                                    else:
                                        value_56 = local_t2p_l2929_f30514be7d_51
                                        value_57 = _roots.keep(_t2p_float_text(value_56, 64, "Decimal"))
                                        value_55 = value_57
                                    value_58 = _roots.keep(value_55)
                                value_59 = value_58 + ""
                                value_60 = "" + value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = value_47.capacity
                                try:
                                    value_47.cells.append(_Cell(value_62))
                                    value_64 = len(value_47.cells)
                                    value_47.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                    if value_47.capacity != value_63:
                                        value_47.owner = object()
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
                                value_65 = local_t2p_l2928_99ec78c52f_40
                                value_66 = value_65 + 1.0
                                local_t2p_l2928_99ec78c52f_40 = value_66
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
                value_67 = local_t2p_l2925_dc1e7ef6a5_6
                _roots.operands[0].append(value_67)
                return value_67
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

_linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e = False
def fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e(state, local_t2p_l2968_14d9bf9c0d_0, local_t2p_l2969_b7268b6272_1, local_t2p_l2970_da61af7284_2, local_t2p_l2971_c8a9e9d2c3_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e"
    global _linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_setWithReceiver_242575____96695f781e = True
    with state._heap.frame(state, (local_t2p_l2968_14d9bf9c0d_0, local_t2p_l2969_b7268b6272_1, local_t2p_l2970_da61af7284_2, local_t2p_l2971_c8a9e9d2c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2968_14d9bf9c0d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2969_b7268b6272_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2970_da61af7284_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2971_c8a9e9d2c3_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, value_7, value_10, value_13, value_16, value_17)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9 = False
def fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, local_t2p_l3100_8d32b6bfb6_0, local_t2p_l3101_d0e9644744_1, local_t2p_l3102_e6b468c85a_2, local_t2p_l3103_a6426f0e42_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9"
    global _linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9 = True
    with state._heap.frame(state, (local_t2p_l3100_8d32b6bfb6_0, local_t2p_l3101_d0e9644744_1, local_t2p_l3102_e6b468c85a_2, local_t2p_l3103_a6426f0e42_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3100_8d32b6bfb6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3104_9f7f2b62e2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3104_9f7f2b62e2_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l3104_9f7f2b62e2_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                local_t2p_l3105_6e629efb99_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3105_6e629efb99_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l3104_9f7f2b62e2_9
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                local_t2p_l3106_0b7e172603_19 = value_19
                _roots.scopes[-1].append(local_t2p_l3106_0b7e172603_19)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3106_0b7e172603_19
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l3107_3d5b985799_25 = value_25
                _roots.scopes[-1].append(local_t2p_l3107_3d5b985799_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l3107_3d5b985799_25
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 == 0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l3103_a6426f0e42_3.get()
                        value_31 = not (value_30)
                        if value_31:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l3105_6e629efb99_14
                                value_33 = _storage._copy_722c8d56560652(value_32, False)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l3101_d0e9644744_1.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _storage._copy_722c8d56560652(value_35, False)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l3102_e6b468c85a_2.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _storage._copy_722c8d56560652(value_38, False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, value_34, value_37, value_40)
                                return value_41
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l3105_6e629efb99_14
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l3101_d0e9644744_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l3102_e6b468c85a_2.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_44, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_52)
                local_t2p_l3108_67448000dc_52 = value_52
                _roots.scopes[-1].append(local_t2p_l3108_67448000dc_52)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = [_Cell(item) for item in ("value", "writable", "get", "set", "enumerable", "configurable",)]
                        value_55 = _Vector(value_54, 6)
                        local_t2p_l3109_29bdcc360c_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l3109_29bdcc360c_55)
                    value_58 = value_57
                local_t2p_l3110_03467bd73a_58 = value_58
                _roots.scopes[-1].append(local_t2p_l3110_03467bd73a_58)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3111_24f8cf993e_59 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_61 = local_t2p_l3111_24f8cf993e_59
                            value_62 = local_t2p_l3110_03467bd73a_58
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_64 = len(value_63.cells)
                            value_65 = int(value_64) & ((1 << 64) - 1)
                            value_66 = float(value_65)
                            value_67 = value_61 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            try:
                                value_69 = local_t2p_l3110_03467bd73a_58
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                value_71 = local_t2p_l3111_24f8cf993e_59
                                value_72 = value_71
                                if math.isnan(value_72):
                                    value_72 = 0
                                elif math.isinf(value_72):
                                    value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                else:
                                    value_72 = int(value_72)
                                value_73 = int(value_72) & ((1 << 64) - 1)
                                if value_73 < 0 or value_73 >= len(value_70.cells):
                                    raise PortableFault(1, None)
                                value_74 = value_70.cells[value_73].get()
                                local_t2p_l3112_0f9e52150b_74 = value_74
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l3102_e6b468c85a_2.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _storage._copy_722c8d56560652(value_76, False)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l3112_0f9e52150b_74
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_78, value_80)
                                if value_81:
                                    with _roots.heap.statement_context:
                                        value_82 = local_t2p_l3108_67448000dc_52
                                        value_83 = _storage._copy_722c8d56560652(value_82, False)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = local_t2p_l3112_0f9e52150b_74
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l3102_e6b468c85a_2.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l3112_0f9e52150b_74
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_84, value_86, value_93)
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
                                value_95 = local_t2p_l3111_24f8cf993e_59
                                value_96 = value_95 + 1.0
                                local_t2p_l3111_24f8cf993e_59 = value_96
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
                value_97 = local_t2p_l3101_d0e9644744_1.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_99)
                value_101 = "'" + value_100
                value_102 = value_101 + "'"
                local_t2p_l3113_ef9a7a62f9_102 = value_102
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3114_2b5dd8e47c_103 = "'defineProperty' on proxy: trap returned "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l3107_3d5b985799_25
                value_106 = _storage._copy_722c8d56560652(value_105, False)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l3106_0b7e172603_19
                value_109 = _storage._copy_722c8d56560652(value_108, False)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                with _roots.heap.scope_context:
                    try:
                        value_111 = local_t2p_l3105_6e629efb99_14
                        value_112 = _storage._copy_722c8d56560652(value_111, False)
                        value_113 = _Cell(value_112)
                        value_114 = local_t2p_l3101_d0e9644744_1.get()
                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                        value_116 = _Cell(value_115)
                        value_117 = local_t2p_l3108_67448000dc_52
                        value_118 = _storage._copy_722c8d56560652(value_117, False)
                        value_119 = _Cell(value_118)
                        value_120 = _Vector([value_113, value_116, value_119], 3)
                        local_t2p_l3115_b7f9135b16_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l3115_b7f9135b16_120)
                    value_123 = value_122
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_107, value_110, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_126)
                value_128 = not (value_127)
                if value_128:
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l3103_a6426f0e42_3.get()
                        if value_129:
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l3114_2b5dd8e47c_103
                                value_131 = value_130 + "falsish for property "
                                value_132 = local_t2p_l3113_ef9a7a62f9_102
                                value_133 = value_131 + value_132
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_134)
                                _stmt_stack[-1].append(value_135)
                            except (_Return, _Thrown) as _stmt_error:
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
                        return False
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
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_136)
                state._heap.poll()
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                with _roots.heap.scope_context:
                    try:
                        value_138 = local_t2p_l3105_6e629efb99_14
                        value_139 = _storage._copy_722c8d56560652(value_138, False)
                        value_140 = _Cell(value_139)
                        value_141 = local_t2p_l3101_d0e9644744_1.get()
                        value_142 = _storage._copy_722c8d56560652(value_141, False)
                        value_143 = _Cell(value_142)
                        value_144 = _Vector([value_140, value_143], 2)
                        local_t2p_l3116_c5b73a65bf_144 = _roots.bind(_Cell(value_144))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_146 = _roots.keep(local_t2p_l3116_c5b73a65bf_144)
                    value_147 = value_146
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_137, value_148)
                _stmt_stack[-1].append(value_149)
                local_t2p_l3117_5fc5e3bfd6_149 = value_149
                _roots.scopes[-1].append(local_t2p_l3117_5fc5e3bfd6_149)
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l3105_6e629efb99_14
                value_152 = _storage._copy_722c8d56560652(value_151, False)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_153)
                local_t2p_l3118_3b84a237d3_154 = value_154
            except (_Return, _Thrown) as _stmt_error:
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
                value_156 = local_t2p_l3102_e6b468c85a_2.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("configurable")
                _stmt_stack[-1].append(value_159)
                value_160 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_158, value_159)
                value_161 = value_160
                if value_160:
                    value_162 = local_t2p_l3102_e6b468c85a_2.get()
                    _stmt_stack[-1].append(value_162)
                    value_163 = _storage._copy_722c8d56560652(value_162, False)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = _Cell("configurable")
                    _stmt_stack[-1].append(value_165)
                    value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167)
                    value_169 = not (value_168)
                    value_161 = value_169
                local_t2p_l3119_29b6ccba9a_169 = value_161
            except (_Return, _Thrown) as _stmt_error:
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
                value_171 = local_t2p_l3117_5fc5e3bfd6_149
                value_172 = _storage._read_tag_722c8d56560652(value_171, _roots.operands[-1])
                value_173 = value_172 == 0
                value_174 = value_173
                if value_173:
                    value_175 = local_t2p_l3118_3b84a237d3_154
                    value_176 = not (value_175)
                    value_174 = value_176
                if value_174:
                    _stmt_stack.append([])
                    try:
                        value_177 = local_t2p_l3114_2b5dd8e47c_103
                        value_178 = value_177 + "truish for adding property "
                        value_179 = local_t2p_l3113_ef9a7a62f9_102
                        value_180 = value_178 + value_179
                        value_181 = value_180 + "  to the non-extensible proxy target"
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_182)
                        _stmt_stack[-1].append(value_183)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_184 = local_t2p_l3117_5fc5e3bfd6_149
                value_185 = _storage._read_tag_722c8d56560652(value_184, _roots.operands[-1])
                value_186 = value_185 != 0
                value_187 = value_186
                if value_186:
                    value_188 = local_t2p_l3117_5fc5e3bfd6_149
                    value_189 = _storage._copy_722c8d56560652(value_188, False)
                    _stmt_stack[-1].append(value_189)
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l3102_e6b468c85a_2.get()
                    _stmt_stack[-1].append(value_191)
                    value_192 = _storage._copy_722c8d56560652(value_191, False)
                    _stmt_stack[-1].append(value_192)
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l3118_3b84a237d3_154
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_compatibleDescriptor_2406_d793bfe4f4(state, value_190, value_193, value_195)
                    value_197 = not (value_196)
                    value_187 = value_197
                if value_187:
                    _stmt_stack.append([])
                    try:
                        value_198 = local_t2p_l3114_2b5dd8e47c_103
                        value_199 = value_198 + "truish for adding property "
                        value_200 = local_t2p_l3113_ef9a7a62f9_102
                        value_201 = value_199 + value_200
                        value_202 = value_201 + "  that is incompatible with the existing property in the proxy target"
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_203)
                        _stmt_stack[-1].append(value_204)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_205 = local_t2p_l3119_29b6ccba9a_169
                value_206 = value_205
                if value_205:
                    value_207 = local_t2p_l3117_5fc5e3bfd6_149
                    value_208 = _storage._read_tag_722c8d56560652(value_207, _roots.operands[-1])
                    value_209 = value_208 == 0
                    value_210 = value_209
                    if not value_209:
                        value_211 = local_t2p_l3117_5fc5e3bfd6_149
                        value_212 = _storage._copy_722c8d56560652(value_211, False)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("configurable")
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_213, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_216)
                        value_210 = value_217
                    value_206 = value_210
                if value_206:
                    _stmt_stack.append([])
                    try:
                        value_218 = local_t2p_l3114_2b5dd8e47c_103
                        value_219 = value_218 + "truish for defining non-configurable property "
                        value_220 = local_t2p_l3113_ef9a7a62f9_102
                        value_221 = value_219 + value_220
                        value_222 = value_221 + " which is either non-existent or configurable in the proxy target"
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_223)
                        _stmt_stack[-1].append(value_224)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_225 = local_t2p_l3117_5fc5e3bfd6_149
                value_226 = _storage._read_tag_722c8d56560652(value_225, _roots.operands[-1])
                value_227 = value_226 != 0
                value_228 = value_227
                if value_227:
                    value_229 = local_t2p_l3117_5fc5e3bfd6_149
                    value_230 = _storage._copy_722c8d56560652(value_229, False)
                    _stmt_stack[-1].append(value_230)
                    value_231 = _Cell(value_230)
                    _stmt_stack[-1].append(value_231)
                    value_232 = _Cell("configurable")
                    _stmt_stack[-1].append(value_232)
                    value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_231, value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = _Cell(value_233)
                    _stmt_stack[-1].append(value_234)
                    value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_234)
                    value_236 = not (value_235)
                    value_228 = value_236
                value_237 = value_228
                if value_228:
                    value_238 = local_t2p_l3117_5fc5e3bfd6_149
                    value_239 = _storage._copy_722c8d56560652(value_238, False)
                    _stmt_stack[-1].append(value_239)
                    value_240 = _Cell(value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = _Cell("writable")
                    _stmt_stack[-1].append(value_241)
                    value_242 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_240, value_241)
                    value_237 = value_242
                value_243 = value_237
                if value_237:
                    value_244 = local_t2p_l3117_5fc5e3bfd6_149
                    value_245 = _storage._copy_722c8d56560652(value_244, False)
                    _stmt_stack[-1].append(value_245)
                    value_246 = _Cell(value_245)
                    _stmt_stack[-1].append(value_246)
                    value_247 = _Cell("writable")
                    _stmt_stack[-1].append(value_247)
                    value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_246, value_247)
                    _stmt_stack[-1].append(value_248)
                    value_249 = _Cell(value_248)
                    _stmt_stack[-1].append(value_249)
                    value_250 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_249)
                    value_243 = value_250
                value_251 = value_243
                if value_243:
                    value_252 = local_t2p_l3102_e6b468c85a_2.get()
                    _stmt_stack[-1].append(value_252)
                    value_253 = _storage._copy_722c8d56560652(value_252, False)
                    _stmt_stack[-1].append(value_253)
                    value_254 = _Cell(value_253)
                    _stmt_stack[-1].append(value_254)
                    value_255 = _Cell("writable")
                    _stmt_stack[-1].append(value_255)
                    value_256 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_254, value_255)
                    value_251 = value_256
                value_257 = value_251
                if value_251:
                    value_258 = local_t2p_l3102_e6b468c85a_2.get()
                    _stmt_stack[-1].append(value_258)
                    value_259 = _storage._copy_722c8d56560652(value_258, False)
                    _stmt_stack[-1].append(value_259)
                    value_260 = _Cell(value_259)
                    _stmt_stack[-1].append(value_260)
                    value_261 = _Cell("writable")
                    _stmt_stack[-1].append(value_261)
                    value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_260, value_261)
                    _stmt_stack[-1].append(value_262)
                    value_263 = _Cell(value_262)
                    _stmt_stack[-1].append(value_263)
                    value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_263)
                    value_265 = not (value_264)
                    value_257 = value_265
                if value_257:
                    _stmt_stack.append([])
                    try:
                        value_266 = local_t2p_l3114_2b5dd8e47c_103
                        value_267 = value_266 + "truish for defining non-configurable property "
                        value_268 = local_t2p_l3113_ef9a7a62f9_102
                        value_269 = value_267 + value_268
                        value_270 = value_269 + " which cannot be non-writable, unless there exists a corresponding non-configurable, non-writable own property of the target object."
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_271)
                        _stmt_stack[-1].append(value_272)
                    except (_Return, _Thrown) as _stmt_error:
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
                return True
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

_linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c = False
def fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("name")
                _stmt_stack[-1].append(value_3)
                value_4 = ""
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d = False
def fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("call")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("call")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_233380____163220df3b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_233380____163220df3b, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_functionCall_233380____163220df3b), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067 = False
def fn_t2p_rt_core_ts_t2p_top_272417____d27955e067(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272417____d27955e067"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272417____d27955e067 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(8).value = "AsyncFunction"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6 = False
def fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("join")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691 = False
def fn_t2p_rt_core_ts_t2p_top_272839____1098666691(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272839____1098666691"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272839____1098666691 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_198961____d45307805f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_198961____d45307805f, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayToString_198961____d45307805f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2 = False
def fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, local_t2p_l3313_2444d29389_0, local_t2p_l3314_2cf82e7b8c_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2"
    global _linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2 = True
    with state._heap.frame(state, (local_t2p_l3313_2444d29389_0, local_t2p_l3314_2cf82e7b8c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3314_2cf82e7b8c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3315_861362f56d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3315_861362f56d_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l3315_861362f56d_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_10, value_11)
                local_t2p_l3316_a145409be9_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_14 = local_t2p_l3316_a145409be9_12
                        value_15 = value_14 >= 0.0
                        value_16 = value_15
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_16:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l3313_2444d29389_0.get()
                            _stmt_stack[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l3315_861362f56d_6
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l3316_a145409be9_12
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_21, value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = value_18.capacity
                            try:
                                value_18.cells.append(_Cell(value_24))
                                value_26 = len(value_18.cells)
                                value_18.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                if value_18.capacity != value_25:
                                    value_18.owner = object()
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
                            value_27 = local_t2p_l3315_861362f56d_6
                            value_28 = _storage._copy_722c8d56560652(value_27, False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l3316_a145409be9_12
                            value_31 = value_30 + 1.0
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_29, value_32)
                            local_t2p_l3316_a145409be9_12 = value_33
                        except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd = False
def fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, local_t2p_l3328_9ad2bfd0f0_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd"
    global _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd = True
    with state._heap.frame(state, (local_t2p_l3328_9ad2bfd0f0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3328_9ad2bfd0f0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_4)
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

_linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e = False
def fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e(state, local_t2p_l3341_d35751435c_0, local_t2p_l3342_12ec423b7e_1, local_t2p_l3343_17f29730df_2):
    "Generated function: fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e"
    global _linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakPut_295839____d5f42e682e = True
    with state._heap.frame(state, (local_t2p_l3341_d35751435c_0, local_t2p_l3342_12ec423b7e_1, local_t2p_l3343_17f29730df_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3341_d35751435c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3343_17f29730df_2.get()
                if value_7:
                    value_8 = "WeakSet"
                else:
                    value_8 = "WeakMap"
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3343_17f29730df_2.get()
                if value_10:
                    value_11 = "add"
                else:
                    value_11 = "set"
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3344_46a6be13f7_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3344_46a6be13f7_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l3342_12ec423b7e_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3345_f8a30502d6_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3345_f8a30502d6_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l3343_17f29730df_2.get()
                if value_20:
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_22)
                    state._heap.poll()
                    value_21 = value_22
                else:
                    value_23 = local_t2p_l3342_12ec423b7e_1.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(1.0)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_21 = value_26
                local_t2p_l3346_feac028b09_26 = value_21
                _roots.scopes[-1].append(local_t2p_l3346_feac028b09_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l3345_f8a30502d6_18
                value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                value_30 = value_29 == 7
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l3344_46a6be13f7_13
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3345_f8a30502d6_18
                        if value_34.tag != 7:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l3346_feac028b09_26
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        if not isinstance(value_33, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_33.check(state._heap, value_35, 1, "t2p: invalid weak-table handle")
                        value_33.set_entry(value_35, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l3345_f8a30502d6_18
                        value_39 = _storage._read_tag_722c8d56560652(value_38, _roots.operands[-1])
                        value_40 = value_39 == 6
                        value_41 = value_40
                        if value_40:
                            value_42 = local_t2p_l3345_f8a30502d6_18
                            if value_42.tag != 6:
                                raise PortableFault(1, None)
                            value_43 = value_42._read(0)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_44)
                            value_41 = value_45
                        if value_41:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l3344_46a6be13f7_13
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l3345_f8a30502d6_18
                                if value_49.tag != 6:
                                    raise PortableFault(1, None)
                                value_50 = value_49._read(0)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l3346_feac028b09_26
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                if not isinstance(value_48, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_48.check(state._heap, value_50, 1, "t2p: invalid weak-table handle")
                                value_48.set_entry(value_50, value_52)
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l3343_17f29730df_2.get()
                                if value_53:
                                    value_54 = "Invalid value used in weak set"
                                else:
                                    value_54 = "Invalid value used as weak map key"
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_55)
                                _stmt_stack[-1].append(value_56)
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l3341_d35751435c_0.get()
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _roots.operands[0].append(value_58)
                return value_58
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

_linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75 = False
def fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, local_t2p_l3351_37a63b0dd7_0, local_t2p_l3352_6ac09cb387_1, local_t2p_l3353_2216a74225_2, local_t2p_l3354_ea9d3c9293_3):
    "Generated function: fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75"
    global _linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75 = True
    with state._heap.frame(state, (local_t2p_l3351_37a63b0dd7_0, local_t2p_l3352_6ac09cb387_1, local_t2p_l3353_2216a74225_2, local_t2p_l3354_ea9d3c9293_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3351_37a63b0dd7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3353_2216a74225_2.get()
                if value_8:
                    value_9 = "WeakSet"
                else:
                    value_9 = "WeakMap"
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3354_ea9d3c9293_3.get()
                if value_11:
                    value_12 = "delete"
                else:
                    value_12 = "has"
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3355_5d9054c667_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3355_5d9054c667_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l3352_6ac09cb387_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l3356_34d34071fc_19 = value_19
                _roots.scopes[-1].append(local_t2p_l3356_34d34071fc_19)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3357_685f156751_20 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3356_34d34071fc_19
                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                value_24 = value_23 == 7
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l3354_ea9d3c9293_3.get()
                        if value_25:
                            value_27 = local_t2p_l3355_5d9054c667_14
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l3356_34d34071fc_19
                            if value_30.tag != 7:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            _stmt_stack[-1].append(value_31)
                            if not isinstance(value_29, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_29.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                            value_32 = id(value_31) in value_29.entries
                            if value_32:
                                del value_29.entries[id(value_31)]
                            value_26 = value_32
                        else:
                            value_33 = local_t2p_l3355_5d9054c667_14
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l3356_34d34071fc_19
                            if value_36.tag != 7:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            _stmt_stack[-1].append(value_37)
                            if not isinstance(value_35, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_35.check(state._heap, value_37, 1, "t2p: invalid weak-table handle")
                            value_38 = id(value_37) in value_35.entries
                            value_26 = value_38
                        local_t2p_l3357_685f156751_20 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l3356_34d34071fc_19
                value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                value_41 = value_40 == 6
                value_42 = value_41
                if value_41:
                    value_43 = local_t2p_l3356_34d34071fc_19
                    if value_43.tag != 6:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(0)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_45)
                    value_42 = value_46
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l3354_ea9d3c9293_3.get()
                        if value_47:
                            value_49 = local_t2p_l3355_5d9054c667_14
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l3356_34d34071fc_19
                            if value_52.tag != 6:
                                raise PortableFault(1, None)
                            value_53 = value_52._read(0)
                            _stmt_stack[-1].append(value_53)
                            if not isinstance(value_51, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_51.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                            value_54 = id(value_53) in value_51.entries
                            if value_54:
                                del value_51.entries[id(value_53)]
                            value_48 = value_54
                        else:
                            value_55 = local_t2p_l3355_5d9054c667_14
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l3356_34d34071fc_19
                            if value_58.tag != 6:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            _stmt_stack[-1].append(value_59)
                            if not isinstance(value_57, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_57.check(state._heap, value_59, 1, "t2p: invalid weak-table handle")
                            value_60 = id(value_59) in value_57.entries
                            value_48 = value_60
                        local_t2p_l3357_685f156751_20 = value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l3357_685f156751_20
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                _stmt_stack[-1].append(value_63)
                state._heap.poll()
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221 = False
def fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221(state, local_t2p_l3403_788eb3bf76_0, local_t2p_l3404_2dad1aeb62_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221"
    global _linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221 = True
    with state._heap.frame(state, (local_t2p_l3403_788eb3bf76_0, local_t2p_l3404_2dad1aeb62_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3403_788eb3bf76_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3404_2dad1aeb62_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a(state, value_5, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707 = False
def fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707(state, local_t2p_l3649_ec9a710ef4_0, local_t2p_l3650_c51fcd0a87_1):
    "Generated function: fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707"
    global _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_8c982cc707 = True
    with state._heap.frame(state, (local_t2p_l3649_ec9a710ef4_0, local_t2p_l3650_c51fcd0a87_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3650_c51fcd0a87_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3651_f4f1aec9b2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3651_f4f1aec9b2_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3649_ec9a710ef4_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3651_f4f1aec9b2_8
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_14, value_17, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                state._heap.poll()
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c = False
def fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c(state, local_t2p_l3660_1d5d4ce995_0):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsPrimordialObjectToStrin_dc5531001c = True
    with state._heap.frame(state, (local_t2p_l3660_1d5d4ce995_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3660_1d5d4ce995_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l3661_4dc90b18b4_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l3661_4dc90b18b4_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, value_4, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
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

def fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, local_t2p_l3676_b0de08b962_0, local_t2p_l3677_cc2af31005_1, local_t2p_l3678_ef54f503e0_2, local_t2p_l3679_fe9c90829c_3, local_t2p_l3680_bf2fc2cf3b_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_insertAt_329379____3d665467b5"
    with state._heap.frame(state, (local_t2p_l3676_b0de08b962_0, local_t2p_l3677_cc2af31005_1, local_t2p_l3678_ef54f503e0_2, local_t2p_l3679_fe9c90829c_3, local_t2p_l3680_bf2fc2cf3b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3676_b0de08b962_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3679_fe9c90829c_3.get()
                value_9 = value_7.capacity
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = len(value_7.cells)
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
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
                value_11 = local_t2p_l3677_cc2af31005_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3680_bf2fc2cf3b_4.get()
                value_14 = value_12.capacity
                try:
                    value_12.cells.append(_Cell(value_13))
                    value_15 = len(value_12.cells)
                    value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                    if value_12.capacity != value_14:
                        value_12.owner = object()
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
                try:
                    value_16 = local_t2p_l3676_b0de08b962_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_20 - 1.0
                    local_t2p_l3681_bc52da312e_21 = value_21
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l3681_bc52da312e_21
                            value_24 = local_t2p_l3678_ef54f503e0_2.get()
                            value_25 = value_23 > value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = None
                                try:
                                    value_29 = local_t2p_l3676_b0de08b962_0.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_28 = value_30
                                except PortableFault as value_31:
                                    value_27 = value_31
                                    value_28 = None
                                value_32 = local_t2p_l3681_bc52da312e_21
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                value_35 = local_t2p_l3676_b0de08b962_0.get()
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                value_37 = local_t2p_l3681_bc52da312e_21
                                value_38 = value_37 - 1.0
                                value_39 = value_38
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_36.cells[value_40].get()
                                if value_27 is not None:
                                    raise value_27
                                if value_34 < 0 or value_34 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_28.cells[value_34].value = value_41
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_42 = None
                                try:
                                    value_44 = local_t2p_l3677_cc2af31005_1.get()
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_43 = value_45
                                except PortableFault as value_46:
                                    value_42 = value_46
                                    value_43 = None
                                value_47 = local_t2p_l3681_bc52da312e_21
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                value_50 = local_t2p_l3677_cc2af31005_1.get()
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = local_t2p_l3681_bc52da312e_21
                                value_53 = value_52 - 1.0
                                value_54 = value_53
                                if math.isnan(value_54):
                                    value_54 = 0
                                elif math.isinf(value_54):
                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                else:
                                    value_54 = int(value_54)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                if value_55 < 0 or value_55 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_56 = value_51.cells[value_55].get()
                                if value_42 is not None:
                                    raise value_42
                                if value_49 < 0 or value_49 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_43.cells[value_49].value = value_56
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
                                value_57 = local_t2p_l3681_bc52da312e_21
                                value_58 = value_57 - 1.0
                                local_t2p_l3681_bc52da312e_21 = value_58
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
                value_59 = None
                try:
                    value_61 = local_t2p_l3676_b0de08b962_0.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                value_64 = local_t2p_l3678_ef54f503e0_2.get()
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = local_t2p_l3679_fe9c90829c_3.get()
                if value_59 is not None:
                    raise value_59
                if value_66 < 0 or value_66 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_60.cells[value_66].value = value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = None
                try:
                    value_70 = local_t2p_l3677_cc2af31005_1.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                value_73 = local_t2p_l3678_ef54f503e0_2.get()
                value_74 = value_73
                if math.isnan(value_74):
                    value_74 = 0
                elif math.isinf(value_74):
                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                else:
                    value_74 = int(value_74)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = local_t2p_l3680_bf2fc2cf3b_4.get()
                if value_68 is not None:
                    raise value_68
                if value_75 < 0 or value_75 >= len(value_69.cells):
                    raise PortableFault(1, None)
                value_69.cells[value_75].value = value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b = False
def fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, local_t2p_l3874_b49b831bde_0, local_t2p_l3875_7d3782a292_1, local_t2p_l3876_9e67303504_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b"
    global _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b = True
    with state._heap.frame(state, (local_t2p_l3874_b49b831bde_0, local_t2p_l3875_7d3782a292_1, local_t2p_l3876_9e67303504_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3874_b49b831bde_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3874_b49b831bde_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                    value_10 = value_9 == 1
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
                        return False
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
                value_13 = local_t2p_l3874_b49b831bde_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3875_7d3782a292_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3876_9e67303504_2.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_15, value_20, value_22)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42 = False
def fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42(state, local_t2p_l3880_8562d86ede_0, local_t2p_l3881_7c32a11c9d_1, local_t2p_l3882_dec969d01c_2):
    "Generated function: fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42"
    global _linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_nullishPropertyError_3556_51ef731d42 = True
    with state._heap.frame(state, (local_t2p_l3880_8562d86ede_0, local_t2p_l3881_7c32a11c9d_1, local_t2p_l3882_dec969d01c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3882_dec969d01c_2.get()
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l3881_7c32a11c9d_1.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                    value_8 = value_7 == 6
                    value_5 = value_8
                value_9 = value_5
                if value_5:
                    value_10 = local_t2p_l3881_7c32a11c9d_1.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_722c8d56560652(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("iterator")
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_12, value_15)
                    value_9 = value_16
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3880_8562d86ede_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                        value_19 = value_18 == 1
                        if value_19:
                            value_20 = "object null"
                        else:
                            value_20 = "undefined"
                        value_21 = value_20 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_22 = "" + value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l3881_7c32a11c9d_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a(state, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l3883_43b2620de2_28 = value_28
                _roots.scopes[-1].append(local_t2p_l3883_43b2620de2_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l3883_43b2620de2_28
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = not (value_32)
                if value_33:
                    value_34 = ""
                else:
                    value_35 = local_t2p_l3882_dec969d01c_2.get()
                    if value_35:
                        value_37 = local_t2p_l3883_43b2620de2_28
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                        value_40 = value_39 + "')"
                        value_41 = " (reading '" + value_40
                        value_36 = value_41
                    else:
                        value_42 = local_t2p_l3883_43b2620de2_28
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                        value_45 = value_44 + "')"
                        value_46 = " (setting '" + value_45
                        value_36 = value_46
                    value_34 = value_36
                local_t2p_l3884_1986341455_46 = value_34
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l3882_dec969d01c_2.get()
                if value_48:
                    value_49 = "read"
                else:
                    value_49 = "set"
                value_50 = value_49 + " properties of "
                value_51 = "Cannot " + value_50
                value_52 = local_t2p_l3880_8562d86ede_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_54)
                value_56 = value_55 + ""
                value_57 = local_t2p_l3884_1986341455_46
                value_58 = value_57 + ""
                value_59 = value_56 + value_58
                value_60 = value_51 + value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_61)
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

_linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0 = False
def fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, local_t2p_l3924_56a3c0dc2f_0):
    "Generated function: fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0"
    global _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0 = True
    with state._heap.frame(state, (local_t2p_l3924_56a3c0dc2f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3924_56a3c0dc2f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3924_56a3c0dc2f_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        _roots.operands[0].append(value_10)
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
                value_11 = local_t2p_l3924_56a3c0dc2f_0.get()
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277 = False
def fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, local_t2p_l3976_eb1f63db46_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277"
    global _linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277 = True
    with state._heap.frame(state, (local_t2p_l3976_eb1f63db46_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l3976_eb1f63db46_0.get()
                    value_3 = _storage._read_tag_722c8d56560652(value_2, None)
                    local_t2p_l3977_61a4bd5ac0_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l3977_61a4bd5ac0_3
                    value_6 = value_5 == 3
                    if value_6:
                        try:
                            value_7 = local_t2p_l3976_eb1f63db46_0.get()
                            if value_7.tag != 3:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            return value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_9 = local_t2p_l3977_61a4bd5ac0_3
                            value_10 = value_9 == 2
                            if value_10:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l3976_eb1f63db46_0.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11.tag != 2:
                                        raise PortableFault(1, None)
                                    value_12 = value_11._read(0)
                                    if value_12:
                                        value_13 = 1.0
                                    else:
                                        value_13 = 0.0
                                    return value_13
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_14 = local_t2p_l3977_61a4bd5ac0_3
                                    value_15 = value_14 == 1
                                    if value_15:
                                        def value_16():
                                            nonlocal local_t2p_l3977_61a4bd5ac0_3
                                            _stmt_stack.append([])
                                            try:
                                                return (0.0,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_16()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_17():
                                            nonlocal local_t2p_l3977_61a4bd5ac0_3
                                            with _roots.heap.statement_context:
                                                value_18 = local_t2p_l3977_61a4bd5ac0_3
                                                value_19 = value_18 == 0
                                                if value_19:
                                                    with _roots.heap.statement_context:
                                                        if 0.0 == 0.0:
                                                            value_20 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                                        else:
                                                            value_20 = 0.0 / 0.0
                                                        raise _Return(value_20)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_21 = local_t2p_l3977_61a4bd5ac0_3
                                                        value_22 = value_21 == 5
                                                        if value_22:
                                                            with _roots.heap.statement_context:
                                                                if 0.0 == 0.0:
                                                                    value_23 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                                                else:
                                                                    value_23 = 0.0 / 0.0
                                                                raise _Return(value_23)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_24 = local_t2p_l3977_61a4bd5ac0_3
                                                                value_25 = value_24 == 4
                                                                if value_25:
                                                                    with _roots.heap.statement_context:
                                                                        value_26 = local_t2p_l3976_eb1f63db46_0.get()
                                                                        _stmt_stack[-1].append(value_26)
                                                                        if value_26.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_27 = value_26._read(0)
                                                                        value_28 = _Cell(value_27)
                                                                        _stmt_stack[-1].append(value_28)
                                                                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringToNumber_375158___3bff6426bf(state, value_28)
                                                                        raise _Return(value_29)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_30 = local_t2p_l3977_61a4bd5ac0_3
                                                                        value_31 = value_30 == 8
                                                                        if value_31:
                                                                            with _roots.heap.statement_context:
                                                                                value_32 = _Cell("Cannot convert a BigInt value to a number")
                                                                                _stmt_stack[-1].append(value_32)
                                                                                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_32)
                                                                                _stmt_stack[-1].append(value_33)
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return(0.0)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_34 = local_t2p_l3977_61a4bd5ac0_3
                                                                                value_35 = value_34 == 6
                                                                                if value_35:
                                                                                    def value_36():
                                                                                        nonlocal local_t2p_l3977_61a4bd5ac0_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_37 = _Cell("Cannot convert a Symbol value to a number")
                                                                                            _stmt_stack[-1].append(value_37)
                                                                                            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_37)
                                                                                            _stmt_stack[-1].append(value_38)
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return(0.0)
                                                                                    value_36()
                                                                                else:
                                                                                    def value_39():
                                                                                        nonlocal local_t2p_l3977_61a4bd5ac0_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_40 = local_t2p_l3977_61a4bd5ac0_3
                                                                                            value_41 = value_40 == 7
                                                                                            if value_41:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_42 = local_t2p_l3976_eb1f63db46_0.get()
                                                                                                    _stmt_stack[-1].append(value_42)
                                                                                                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                                                                                                    _stmt_stack[-1].append(value_43)
                                                                                                    value_44 = _Cell(value_43)
                                                                                                    _stmt_stack[-1].append(value_44)
                                                                                                    value_45 = _Cell("number")
                                                                                                    _stmt_stack[-1].append(value_45)
                                                                                                    value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_44, value_45)
                                                                                                    _stmt_stack[-1].append(value_46)
                                                                                                    value_47 = _Cell(value_46)
                                                                                                    _stmt_stack[-1].append(value_47)
                                                                                                    value_48 = fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_47)
                                                                                                    raise _Return(value_48)
                                                                                            else:
                                                                                                pass
                                                                                    value_39()
                                        value_17()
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

_linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab = False
def fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state):
    "Generated function: fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab"
    global _linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(0.6931471805599453, 2.3190468138462996e-17)
                        local_t2p_l4143_43b65b1995_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l4143_43b65b1995_1)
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

_linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387 = False
def fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387"
    global _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_393910_19e4d97387 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("isFinite")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_isFiniteCache_15488____68b66d04b0.get()
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4 = False
def fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4(state):
    "Generated function: fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4"
    global _linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsNumberGlobal_394368____ad2134e2c4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = value_4
                            _stmt_stack[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = "Number"
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = value_10
                            _stmt_stack[-1].append(value_11)
                            def value_12():
                                def invoke(argument0, argument1):
                                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_12()
                                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755), (state, ))
                            value_13 = _roots.keep(value_12())
                            value_14 = value_13
                            _stmt_stack[-1].append(value_14)
                            value_15 = ""
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_8, value_11, value_14, value_15,))
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l4244_6b8076311e_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l4244_6b8076311e_20)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_22 = local_t2p_l4244_6b8076311e_20
                            if value_22.tag != 7:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("Number")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l4244_6b8076311e_20
                            value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                            value_30 = value_29 == 7
                            if value_30:
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l4244_6b8076311e_20
                                    if value_31.tag != 7:
                                        raise PortableFault(1, None)
                                    value_32 = value_31._read(0)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("parseInt")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsParseIntFunction_393207_eac048ab85(state)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(True)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(True)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, value_34, value_36, value_37, value_38, value_39)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_41 = local_t2p_l4244_6b8076311e_20
                                    if value_41.tag != 7:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("parseFloat")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b(state)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(True)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(True)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, value_44, value_46, value_47, value_48, value_49)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_51 = local_t2p_l4244_6b8076311e_20
                                    if value_51.tag != 7:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("isInteger")
                                    _stmt_stack[-1].append(value_54)
                                    def value_55():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_55()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9), (state, ))
                                    value_56 = _roots.keep(value_55())
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_53, value_54, value_57)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_59 = local_t2p_l4244_6b8076311e_20
                                    if value_59.tag != 7:
                                        raise PortableFault(1, None)
                                    value_60 = value_59._read(0)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("isSafeInteger")
                                    _stmt_stack[-1].append(value_62)
                                    def value_63():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_63()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406), (state, ))
                                    value_64 = _roots.keep(value_63())
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_61, value_62, value_65)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_67 = local_t2p_l4244_6b8076311e_20
                                    if value_67.tag != 7:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("isFinite")
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_69, value_70, value_73)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_75 = local_t2p_l4244_6b8076311e_20
                                    if value_75.tag != 7:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("isNaN")
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberIsNaN_391892____c0d1641a7d), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_77, value_78, value_81)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_83 = local_t2p_l4244_6b8076311e_20
                                    if value_83.tag != 7:
                                        raise PortableFault(1, None)
                                    value_84 = value_83._read(0)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("MAX_SAFE_INTEGER")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = 9007199254740991.0
                                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(False)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(False)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_85, value_86, value_89, value_90, value_91, value_92)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_94 = local_t2p_l4244_6b8076311e_20
                                    if value_94.tag != 7:
                                        raise PortableFault(1, None)
                                    value_95 = value_94._read(0)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("MIN_SAFE_INTEGER")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = -(9007199254740991.0)
                                    value_99 = value_98
                                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(False)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(False)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(False)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_96, value_97, value_101, value_102, value_103, value_104)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_106 = local_t2p_l4244_6b8076311e_20
                                    if value_106.tag != 7:
                                        raise PortableFault(1, None)
                                    value_107 = value_106._read(0)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell("EPSILON")
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = 2.220446049250313e-16
                                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_110,))
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(False)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(False)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_108, value_109, value_112, value_113, value_114, value_115)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_117 = local_t2p_l4244_6b8076311e_20
                                    if value_117.tag != 7:
                                        raise PortableFault(1, None)
                                    value_118 = value_117._read(0)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("POSITIVE_INFINITY")
                                    _stmt_stack[-1].append(value_120)
                                    if 0.0 == 0.0:
                                        value_121 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_121 = 1.0 / 0.0
                                    value_122 = value_121
                                    value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_122,))
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(False)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(False)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_119, value_120, value_124, value_125, value_126, value_127)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_129 = local_t2p_l4244_6b8076311e_20
                                    if value_129.tag != 7:
                                        raise PortableFault(1, None)
                                    value_130 = value_129._read(0)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("NEGATIVE_INFINITY")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = -(1.0)
                                    if 0.0 == 0.0:
                                        value_134 = float('nan') if value_133 == 0.0 or math.isnan(value_133) else math.copysign(float('inf'), value_133 * math.copysign(1.0, 0.0))
                                    else:
                                        value_134 = value_133 / 0.0
                                    value_135 = value_134
                                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(False)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(False)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(False)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_131, value_132, value_137, value_138, value_139, value_140)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_142 = local_t2p_l4244_6b8076311e_20
                                    if value_142.tag != 7:
                                        raise PortableFault(1, None)
                                    value_143 = value_142._read(0)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("NaN")
                                    _stmt_stack[-1].append(value_145)
                                    if 0.0 == 0.0:
                                        value_146 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                    else:
                                        value_146 = 0.0 / 0.0
                                    value_147 = value_146
                                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(False)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(False)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(False)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_144, value_145, value_149, value_150, value_151, value_152)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_154 = local_t2p_l4244_6b8076311e_20
                                    if value_154.tag != 7:
                                        raise PortableFault(1, None)
                                    value_155 = value_154._read(0)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(False)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(False)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(False)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_156, value_157, value_161, value_162, value_163, value_164)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_166 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = local_t2p_l4244_6b8076311e_20
                                    value_170 = _storage._copy_722c8d56560652(value_169, False)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(False)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(True)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(True)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_167, value_168, value_171, value_172, value_173, value_174)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_176 = local_t2p_l4244_6b8076311e_20
                            value_177 = _storage._read_tag_722c8d56560652(value_176, _roots.operands[-1])
                            value_178 = value_177 == 7
                            if value_178:
                                _stmt_stack.append([])
                                try:
                                    value_179 = local_t2p_l4244_6b8076311e_20
                                    if value_179.tag != 7:
                                        raise PortableFault(1, None)
                                    value_180 = value_179._read(0)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell("Number")
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_181, value_182)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_184 = local_t2p_l4244_6b8076311e_20
                            value_185 = _storage._copy_722c8d56560652(value_184, False)
                            state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.value, value_185)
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
                value_186 = state.global_t2p_rt_core_ts_numberGlobalCache_15170___009c426a88.get()
                value_187 = _storage._copy_722c8d56560652(value_186, False)
                _roots.operands[0].append(value_187)
                return value_187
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

def fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd(state, local_t2p_l4323_656f5dfdcb_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4323_656f5dfdcb_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9 = False
def fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408502____9ec0f891b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Object.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b = False
def fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Array.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038 = False
def fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409189____c7612b7038 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Error.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216(state, local_t2p_l4342_5c002719ae_0):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216"
    with state._heap.frame(state, (local_t2p_l4342_5c002719ae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4342_5c002719ae_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe = False
def fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe(state, local_t2p_l4376_d81b473d27_0, local_t2p_l4377_dffec84233_1):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe = True
    with state._heap.frame(state, (local_t2p_l4376_d81b473d27_0, local_t2p_l4377_dffec84233_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4377_dffec84233_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4377_dffec84233_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                state._heap.poll()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a = False
def fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a(state):
    "Generated function: fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a"
    global _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_uriErrorClassCache_14788__ea776f813a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_sourceCallFrames_105378___68743097af(state):
    "Generated function: fn_t2p_rt_core_ts_sourceCallFrames_105378___68743097af"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71363_0c83eb9512_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71363_0c83eb9512_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df = False
def fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274336_done___ini_a9a07868df = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f = False
def fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e(state)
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

_linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3 = False
def fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3"
    global _linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_realmHostRelease_404893___10799da9b3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de(state)
                    def clone():
                        return value_1()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_emptyRealmJob_404974____9aeec168de), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ca353b042 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ca353b042(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ca353b042"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ca353b042, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ca353b042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2ca353b042 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_19c430a37a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_19c430a37a(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_19c430a37a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_19c430a37a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_19c430a37a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_19c430a37a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_indexedCollections_28171__8583dd449d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7c92679359 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7c92679359(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7c92679359"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7c92679359, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7c92679359:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7c92679359 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272077_done___ini_a388541da0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2926bd8cfb = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2926bd8cfb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2926bd8cfb"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2926bd8cfb, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2926bd8cfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2926bd8cfb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272931_done___ini_74bbc34315(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_48dcced50b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_48dcced50b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_48dcced50b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_48dcced50b, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_48dcced50b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_48dcced50b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275265_done___ini_ce01d46053(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6d4899042 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6d4899042(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6d4899042"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6d4899042, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6d4899042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6d4899042 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275770_done___ini_20a84c6732(state)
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
