# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_intl_date_time_format_ts_lower_13_1cbffa5fb6(state, local_t2p_l0_f2d30b3280_0) -> float:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_lower_13_1cbffa5fb6"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                value_3 = value_2 >= 65.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l0_f2d30b3280_0.get()
                    value_6 = value_5 <= 90.0
                    value_4 = value_6
                if value_4:
                    value_8 = local_t2p_l0_f2d30b3280_0.get()
                    value_9 = value_8 + 32.0
                    value_7 = value_9
                else:
                    value_10 = local_t2p_l0_f2d30b3280_0.get()
                    value_7 = value_10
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

_linked_fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6 = False
def fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6(state, local_t2p_l1_135d58562b_0) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6, unit_a15cf9477fc1
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6:
        from pcc_js.runtime.units.runtime_source import intl_time_zones_7c8137a87a as unit_a15cf9477fc1
        _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1_135d58562b_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l2_2f5406a576_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l2_2f5406a576_5)
                    value_8 = value_7
                local_t2p_l3_4724bf89c3_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3_4724bf89c3_8.get()
                _stmt_stack[-1].append(value_10)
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4_683efe3e44_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l4_683efe3e44_15
                            value_18 = state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_25 = state.global_t2p_rt_intl_time_zones_ts_intlTimeZones__da588395f4.get()
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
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
                                            value_30 = value_26.cells[value_29].get()
                                            value_31 = value_30.encode('utf-16-le')
                                            def value_32(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_33 = value_32(value_31)
                                            local_t2p_l5_b0cb50bf84_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_35 = _roots.keep(local_t2p_l5_b0cb50bf84_33)
                                        value_36 = value_35
                                    local_t2p_l6_67104717c4_36 = _roots.bind(_Cell(value_36))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l7_cf2c831fd4_37 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l8_73d7c64049_38 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_40 = local_t2p_l8_73d7c64049_38
                                                value_41 = local_t2p_l6_67104717c4_36.get()
                                                if value_41 is None:
                                                    raise PortableFault(1, None)
                                                value_42 = value_41.get()
                                                value_43 = len(value_42.cells)
                                                value_44 = int(value_43) & ((1 << 64) - 1)
                                                value_45 = float(value_44)
                                                value_46 = value_40 <= value_45
                                                value_47 = value_46
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_47:
                                                break
                                            try:
                                                def value_48():
                                                    nonlocal local_t2p_l4_683efe3e44_15, local_t2p_l7_cf2c831fd4_37, local_t2p_l8_73d7c64049_38
                                                    with _roots.heap.statement_context:
                                                        value_49 = local_t2p_l8_73d7c64049_38
                                                        value_50 = local_t2p_l6_67104717c4_36.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        if value_50 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_50.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = len(value_51.cells)
                                                        value_53 = int(value_52) & ((1 << 64) - 1)
                                                        value_54 = float(value_53)
                                                        value_55 = value_49 < value_54
                                                        value_56 = value_55
                                                        if value_55:
                                                            value_57 = local_t2p_l6_67104717c4_36.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            if value_57 is None:
                                                                raise PortableFault(1, None)
                                                            value_58 = value_57.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = local_t2p_l8_73d7c64049_38
                                                            value_60 = value_59
                                                            if math.isnan(value_60):
                                                                value_60 = 0
                                                            elif math.isinf(value_60):
                                                                value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                                            else:
                                                                value_60 = int(value_60)
                                                            value_61 = int(value_60) & ((1 << 64) - 1)
                                                            if value_61 < 0 or value_61 >= len(value_58.cells):
                                                                raise PortableFault(1, None)
                                                            value_62 = value_58.cells[value_61].get()
                                                            value_63 = value_62 != 32.0
                                                            value_56 = value_63
                                                        if value_56:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    try:
                                                        value_64 = local_t2p_l8_73d7c64049_38
                                                        value_65 = local_t2p_l7_cf2c831fd4_37
                                                        value_66 = value_64 - value_65
                                                        value_67 = local_t2p_l3_4724bf89c3_8.get()
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        value_69 = len(value_68.cells)
                                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                                        value_71 = float(value_70)
                                                        value_72 = value_66 == value_71
                                                        local_t2p_l9_48b1474cb7_72 = value_72
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l10_bfb1783f2d_73 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_75 = local_t2p_l9_48b1474cb7_72
                                                                    value_76 = value_75
                                                                    if value_75:
                                                                        value_77 = local_t2p_l10_bfb1783f2d_73
                                                                        value_78 = local_t2p_l3_4724bf89c3_8.get()
                                                                        if value_78 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_79 = value_78.get()
                                                                        value_80 = len(value_79.cells)
                                                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                                                        value_82 = float(value_81)
                                                                        value_83 = value_77 < value_82
                                                                        value_76 = value_83
                                                                    value_84 = value_76
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_84:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_85 = local_t2p_l6_67104717c4_36.get()
                                                                        _stmt_stack[-1].append(value_85)
                                                                        if value_85 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_86 = value_85.get()
                                                                        _stmt_stack[-1].append(value_86)
                                                                        value_87 = local_t2p_l7_cf2c831fd4_37
                                                                        value_88 = local_t2p_l10_bfb1783f2d_73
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
                                                                        value_92 = value_86.cells[value_91].get()
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = fn_t2p_rt_intl_date_time_format_ts_lower_13_1cbffa5fb6(state, value_93)
                                                                        value_95 = local_t2p_l3_4724bf89c3_8.get()
                                                                        _stmt_stack[-1].append(value_95)
                                                                        if value_95 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_96 = value_95.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = local_t2p_l10_bfb1783f2d_73
                                                                        value_98 = value_97
                                                                        if math.isnan(value_98):
                                                                            value_98 = 0
                                                                        elif math.isinf(value_98):
                                                                            value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                                                        else:
                                                                            value_98 = int(value_98)
                                                                        value_99 = int(value_98) & ((1 << 64) - 1)
                                                                        if value_99 < 0 or value_99 >= len(value_96.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_100 = value_96.cells[value_99].get()
                                                                        value_101 = _Cell(value_100)
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = fn_t2p_rt_intl_date_time_format_ts_lower_13_1cbffa5fb6(state, value_101)
                                                                        value_103 = value_94 == value_102
                                                                        local_t2p_l9_48b1474cb7_72 = value_103
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_104 = local_t2p_l10_bfb1783f2d_73
                                                                        value_105 = value_104 + 1.0
                                                                        local_t2p_l10_bfb1783f2d_73 = value_105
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
                                                        value_106 = local_t2p_l9_48b1474cb7_72
                                                        if value_106:
                                                            try:
                                                                local_t2p_l11_3de17e38ad_106 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_108 = local_t2p_l11_3de17e38ad_106
                                                                        value_109 = local_t2p_l6_67104717c4_36.get()
                                                                        if value_109 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_110 = value_109.get()
                                                                        value_111 = len(value_110.cells)
                                                                        value_112 = int(value_111) & ((1 << 64) - 1)
                                                                        value_113 = float(value_112)
                                                                        value_114 = value_108 < value_113
                                                                        value_115 = value_114
                                                                        if value_114:
                                                                            value_116 = local_t2p_l6_67104717c4_36.get()
                                                                            if value_116 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_117 = value_116.get()
                                                                            value_118 = local_t2p_l11_3de17e38ad_106
                                                                            value_119 = value_118
                                                                            if math.isnan(value_119):
                                                                                value_119 = 0
                                                                            elif math.isinf(value_119):
                                                                                value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                                                            else:
                                                                                value_119 = int(value_119)
                                                                            value_120 = int(value_119) & ((1 << 64) - 1)
                                                                            if value_120 < 0 or value_120 >= len(value_117.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_121 = value_117.cells[value_120].get()
                                                                            value_122 = value_121 != 32.0
                                                                            value_115 = value_122
                                                                        value_123 = value_115
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_123:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_124 = local_t2p_l11_3de17e38ad_106
                                                                            value_125 = value_124 + 1.0
                                                                            local_t2p_l11_3de17e38ad_106 = value_125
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
                                                                value_126 = local_t2p_l6_67104717c4_36.get()
                                                                _stmt_stack[-1].append(value_126)
                                                                if value_126 is None:
                                                                    raise PortableFault(1, None)
                                                                value_127 = value_126.get()
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = 0.0
                                                                if math.isnan(value_128):
                                                                    value_128 = 0
                                                                elif math.isinf(value_128):
                                                                    value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                                                else:
                                                                    value_128 = int(value_128)
                                                                value_129 = int(value_128) & ((1 << 64) - 1)
                                                                value_130 = local_t2p_l11_3de17e38ad_106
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
                                                                value_133 = _roots.keep(bytearray())
                                                                for value_134 in range(value_129, value_132):
                                                                    value_135 = _roots.keep(value_127.cells[value_134].get())
                                                                    if not (0 <= value_135 <= 65535) or int(value_135) != value_135:
                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                    value_136 = int(value_135)
                                                                    value_133.append(value_136 & 255)
                                                                    value_133.append(value_136 >> 8)
                                                                try:
                                                                    value_137 = value_133.decode('utf-16-le')
                                                                except UnicodeDecodeError:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                raise _Return(value_137)
                                                        else:
                                                            pass
                                                    try:
                                                        value_138 = local_t2p_l8_73d7c64049_38
                                                        value_139 = value_138 + 1.0
                                                        local_t2p_l7_cf2c831fd4_37 = value_139
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_48()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_140():
                                                    nonlocal local_t2p_l4_683efe3e44_15, local_t2p_l7_cf2c831fd4_37, local_t2p_l8_73d7c64049_38
                                                    try:
                                                        value_141 = local_t2p_l8_73d7c64049_38
                                                        value_142 = value_141 + 1.0
                                                        local_t2p_l8_73d7c64049_38 = value_142
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_140()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_143 = local_t2p_l4_683efe3e44_15
                                value_144 = value_143 + 1.0
                                local_t2p_l4_683efe3e44_15 = value_144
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

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d(state, local_t2p_l12_ce5cecb714_0) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d = True
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l12_ce5cecb714_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 1
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Intl.DateTimeFormat called on null or undefined")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_5)
                        _stmt_stack[-1].append(value_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l12_ce5cecb714_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: Intl.DateTimeFormat without a time zone needs the host's own zone")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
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
                with _roots.heap.scope_context:
                    try:
                        value_12 = [_Cell(item) for item in ("localeMatcher", "calendar", "numberingSystem", "hour12", "hourCycle", "timeZone", "weekday", "era", "year", "month", "day", "dayPeriod", "hour", "minute", "second", "fractionalSecondDigits", "timeZoneName", "formatMatcher", "dateStyle", "timeStyle",)]
                        value_13 = _Vector(value_12, 20)
                        local_t2p_l13_7c5e0b83ce_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l13_7c5e0b83ce_13)
                    value_16 = value_15
                local_t2p_l14_1e0578a88a_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l15_c11a0aeb31_17 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l16_0ee134e0ea_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l16_0ee134e0ea_18
                            value_21 = local_t2p_l14_1e0578a88a_16.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l12_ce5cecb714_0.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l14_1e0578a88a_16.get()
                                    _stmt_stack[-1].append(value_30)
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l16_0ee134e0ea_18
                                    value_33 = value_32
                                    if math.isnan(value_33):
                                        value_33 = 0
                                    elif math.isinf(value_33):
                                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                    else:
                                        value_33 = int(value_33)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    if value_34 < 0 or value_34 >= len(value_31.cells):
                                        raise PortableFault(1, None)
                                    value_35 = value_31.cells[value_34].get()
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l17_abcbcd630c_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_37)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_39 = local_t2p_l17_abcbcd630c_37
                                    value_40 = value_39.tag
                                    value_41 = value_40 == 0
                                    if value_41:
                                        def value_42():
                                            nonlocal local_t2p_l15_c11a0aeb31_17, local_t2p_l16_0ee134e0ea_18
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_42()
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
                                    value_43 = local_t2p_l14_1e0578a88a_16.get()
                                    _stmt_stack[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l16_0ee134e0ea_18
                                    value_46 = value_45
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    value_49 = value_48 != "timeZone"
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l15_c11a0aeb31_17, local_t2p_l16_0ee134e0ea_18
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l14_1e0578a88a_16.get()
                                                _stmt_stack[-1].append(value_51)
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = local_t2p_l16_0ee134e0ea_18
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
                                                value_56 = value_52.cells[value_55].get()
                                                value_57 = "t2p: Intl.DateTimeFormat option " + value_56
                                                value_58 = value_57 + " is not translated yet"
                                                value_59 = _Cell(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_59)
                                                _stmt_stack[-1].append(value_60)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_50()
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
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l17_abcbcd630c_37
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_62)
                                    local_t2p_l18_8601e4b9fd_63 = value_63
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_65 = local_t2p_l18_8601e4b9fd_63
                                            value_66 = value_65.encode('utf-16-le')
                                            def value_67(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_68 = value_67(value_66)
                                            local_t2p_l19_4c1a73dcb3_68 = _roots.bind(_Cell(value_68))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_70 = _roots.keep(local_t2p_l19_4c1a73dcb3_68)
                                        value_71 = value_70
                                    local_t2p_l20_414de710bd_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l20_414de710bd_71)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_73 = local_t2p_l20_414de710bd_71
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = len(value_74.cells)
                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                    value_77 = float(value_76)
                                    value_78 = value_77 > 0.0
                                    value_79 = value_78
                                    if value_78:
                                        value_80 = local_t2p_l20_414de710bd_71
                                        if value_80 is None:
                                            raise PortableFault(1, None)
                                        value_81 = value_80.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = 0.0
                                        if math.isnan(value_82):
                                            value_82 = 0
                                        elif math.isinf(value_82):
                                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                        else:
                                            value_82 = int(value_82)
                                        value_83 = int(value_82) & ((1 << 64) - 1)
                                        if value_83 < 0 or value_83 >= len(value_81.cells):
                                            raise PortableFault(1, None)
                                        value_84 = value_81.cells[value_83].get()
                                        value_85 = value_84 == 43.0
                                        value_86 = value_85
                                        if not value_85:
                                            value_87 = local_t2p_l20_414de710bd_71
                                            if value_87 is None:
                                                raise PortableFault(1, None)
                                            value_88 = value_87.get()
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = 0.0
                                            if math.isnan(value_89):
                                                value_89 = 0
                                            elif math.isinf(value_89):
                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                            else:
                                                value_89 = int(value_89)
                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                            if value_90 < 0 or value_90 >= len(value_88.cells):
                                                raise PortableFault(1, None)
                                            value_91 = value_88.cells[value_90].get()
                                            value_92 = value_91 == 45.0
                                            value_86 = value_92
                                        value_79 = value_86
                                    if value_79:
                                        def value_93():
                                            nonlocal local_t2p_l15_c11a0aeb31_17, local_t2p_l16_0ee134e0ea_18, local_t2p_l18_8601e4b9fd_63
                                            with _roots.heap.statement_context:
                                                value_94 = _Cell("t2p: Intl.DateTimeFormat with a UTC offset is not translated yet")
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_94)
                                                _stmt_stack[-1].append(value_95)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_93()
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
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l18_8601e4b9fd_63
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = fn_t2p_rt_intl_date_time_format_ts_canonica_b546b788a6(state, value_97)
                                    local_t2p_l15_c11a0aeb31_17 = value_98
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_99 = local_t2p_l15_c11a0aeb31_17
                                    value_100 = value_99 == ""
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l15_c11a0aeb31_17, local_t2p_l16_0ee134e0ea_18, local_t2p_l18_8601e4b9fd_63
                                            with _roots.heap.statement_context:
                                                value_102 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _Cell(value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = local_t2p_l18_8601e4b9fd_63
                                                value_105 = "Invalid time zone specified: " + value_104
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_103, value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_108)
                                                _stmt_stack[-1].append(value_109)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_101()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_110 = local_t2p_l16_0ee134e0ea_18
                                value_111 = value_110 + 1.0
                                local_t2p_l16_0ee134e0ea_18 = value_111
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
                value_112 = local_t2p_l15_c11a0aeb31_17
                value_113 = value_112 == ""
                if value_113:
                    _stmt_stack.append([])
                    try:
                        value_114 = _Cell("t2p: Intl.DateTimeFormat without a time zone needs the host's own zone")
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_114)
                        _stmt_stack[-1].append(value_115)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l15_c11a0aeb31_17
                return value_116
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

_linked_fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0 = False
def fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22_ac72df1520_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l23_70c7383ef8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l23_70c7383ef8_6
                value_9 = value_8.tag
                value_10 = value_9 != 4
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l23_70c7383ef8_6
                    if value_12.tag != 4:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = value_13 != "en-US"
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: Intl.DateTimeFormat admits only the en-US locale")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = state.global_t2p_rt_intl_date_time_format_ts_zones_11_b9cdc45813.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l21_5df930dc86_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l22_ac72df1520_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_0f8aba8d5d(state, value_23)
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_18, 1, "t2p: invalid weak-table handle")
                value_17.set_entry(value_18, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e = False
def fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l26_3953cfda15_9 = value_9
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l26_3953cfda15_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l25_e68f9c066f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l26_3953cfda15_9
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
                _roots.operands[0].append(value_18)
                return value_18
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

def fn_t2p_rt_intl_date_time_format_ts_construc_a3ce885c31(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_construc_a3ce885c31"
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l27_bbe1d21ecf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l27_bbe1d21ecf_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 7:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l28_fa5f01525c_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = fn_t2p_rt_intl_date_time_format_ts_initiali_01b0a847c0(state, value_8, value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l27_bbe1d21ecf_0.get()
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

_linked_fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b = False
def fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_date_time_format_ts_zones_11_b9cdc45813.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l29_4c5d1997b2_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_292_f2c1dde707(state, value_13)
                        value_15 = "Method UnwrapDateTimeFormat called on incompatible receiver " + value_14
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = [_Cell(item) for item in ("locale", "calendar", "numberingSystem", "timeZone", "year", "month", "day",)]
                        value_19 = _Vector(value_18, 7)
                        local_t2p_l31_c45a39a612_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l31_c45a39a612_19)
                    value_22 = value_21
                local_t2p_l32_adacdc6612_22 = value_22
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_22)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = _Cell("en-US")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("gregory")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("latn")
                        _stmt_stack[-1].append(value_26)
                        value_27 = state.global_t2p_rt_intl_date_time_format_ts_zones_11_b9cdc45813.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28.tag != 7:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        _stmt_stack[-1].append(value_29)
                        if not isinstance(value_27, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_27.check(state._heap, value_29, 1, "t2p: invalid weak-table handle")
                        value_30 = _roots.keep(value_27.entries.get(id(value_29)))
                        if value_30 is None:
                            value_31 = ""
                        else:
                            value_31 = value_30[1]
                        value_32 = _roots.keep(value_31)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("numeric")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("numeric")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("numeric")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _roots.keep(_Vector([value_24, value_25, value_26, value_33, value_34, value_35, value_36], 7))
                        local_t2p_l33_2273933e52_37 = _roots.bind(_Cell(value_37))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l33_2273933e52_37)
                    value_40 = value_39
                local_t2p_l34_ff37ecc8ca_40 = value_40
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_42)
                local_t2p_l35_b2aa569bbd_42 = value_42
                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_42)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l36_817f2a98e4_43 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_45 = local_t2p_l36_817f2a98e4_43
                            value_46 = local_t2p_l32_adacdc6612_22
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_45 < value_50
                            value_52 = value_51
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_52:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l35_b2aa569bbd_42
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l32_adacdc6612_22
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l36_817f2a98e4_43
                                value_58 = value_57
                                if math.isnan(value_58):
                                    value_58 = 0
                                elif math.isinf(value_58):
                                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                else:
                                    value_58 = int(value_58)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                if value_59 < 0 or value_59 >= len(value_56.cells):
                                    raise PortableFault(1, None)
                                value_60 = value_56.cells[value_59].get()
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l34_ff37ecc8ca_40
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l36_817f2a98e4_43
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
                                value_67 = value_63.cells[value_66].get()
                                value_68 = value_67
                                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                _stmt_stack[-1].append(value_69)
                                state._heap.poll()
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_54, value_61, value_70)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_72 = local_t2p_l36_817f2a98e4_43
                                value_73 = value_72 + 1.0
                                local_t2p_l36_817f2a98e4_43 = value_73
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
                value_74 = local_t2p_l35_b2aa569bbd_42
                _roots.operands[0].append(value_74)
                return value_74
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

_linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19 = False
def fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                local_t2p_l40_8779ef86a9_4 = value_4
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l38_1ba6fabe56_1.get()
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
                        value_13 = local_t2p_l40_8779ef86a9_4
                        value_14 = local_t2p_l40_8779ef86a9_4
                        value_15 = local_t2p_l40_8779ef86a9_4
                        value_16 = local_t2p_l39_f5e4bdac94_2.get()
                        value_17 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_12, value_13, value_14, value_15, False, False, True, True, value_16))
                        local_t2p_l41_2e65edf862_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l41_2e65edf862_17)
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee = False
def fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l42_cf6373f4d7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l44_98e87f3811_2.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l44_98e87f3811_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l43_afdf41e8b9_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l44_98e87f3811_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_9, value_10, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_5, value_7, value_23, value_24, value_25, value_26)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_89a66eb40b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                local_t2p_l45_43479e4ff3_4 = "Intl.DurationFormat"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = _Cell("DurationFormat")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_6, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l46_1d7e83e9bb_14 = value_14
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l47_e24738c294_22 = value_22
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l47_e24738c294_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("constructor")
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l46_1d7e83e9bb_14
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_25, value_26, value_28, value_29, value_30, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l47_e24738c294_22
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l45_43479e4ff3_4
                value_37 = value_36 + ".prototype.resolvedOptions"
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19(state, value_34, value_35, value_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l47_e24738c294_22
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l45_43479e4ff3_4
                value_43 = value_42 + ".prototype"
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("format")
                _stmt_stack[-1].append(value_45)
                value_46 = fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee(state, value_41, value_44, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l47_e24738c294_22
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l45_43479e4ff3_4
                value_50 = value_49 + ".prototype"
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("formatToParts")
                _stmt_stack[-1].append(value_52)
                value_53 = fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee(state, value_48, value_51, value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l47_e24738c294_22
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l45_43479e4ff3_4
                value_60 = value_59
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                _stmt_stack[-1].append(value_61)
                state._heap.poll()
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_55, value_58, value_62, value_63, value_64, value_65)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l46_1d7e83e9bb_14
                value_68 = value_67.tag
                value_69 = value_68 == 7
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l46_1d7e83e9bb_14
                        if value_70.tag != 7:
                            raise PortableFault(1, None)
                        value_71 = value_70._read(0)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("prototype")
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l47_e24738c294_22
                        value_75 = value_74
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_75,))
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(False)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_72, value_73, value_77, value_78, value_79, value_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l46_1d7e83e9bb_14
                        if value_82.tag != 7:
                            raise PortableFault(1, None)
                        value_83 = value_82._read(0)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l45_43479e4ff3_4
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("supportedLocalesOf")
                        _stmt_stack[-1].append(value_87)
                        value_88 = fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee(state, value_84, value_86, value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l46_1d7e83e9bb_14
                state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc.value = value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_90 = state.global_t2p_rt_intl_date_time_format_ts_duration_14ee7a1ebc.get()
                _roots.operands[0].append(value_90)
                return value_90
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

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964 = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_6b0fd0f964 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520.get()
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = _Cell("DateTimeFormat")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_called_3_e449ca2e4e), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_construc_a3ce885c31(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_construc_a3ce885c31, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_construc_a3ce885c31), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_5, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l48_6e13c3f6c3_13 = value_13
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_13)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l49_dfa465f779_14 = "Intl.DateTimeFormat"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("constructor")
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l48_6e13c3f6c3_13
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_17, value_18, value_20, value_21, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                def value_30():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_30()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_resolved_4c47623f7b), (state, ))
                value_31 = _roots.keep(value_30())
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_28, value_29, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_26, value_27, value_34, value_35, value_36, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("formatToParts")
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l49_dfa465f779_14
                value_43 = value_42 + ".prototype.formatToParts"
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19(state, value_40, value_41, value_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("format")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("get format")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(0.0)
                _stmt_stack[-1].append(value_50)
                def value_51():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba), (state, ))
                value_52 = _roots.keep(value_51())
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_49, value_50, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_56)
                state._heap.poll()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_47, value_48, value_55, value_57, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("formatRange")
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l49_dfa465f779_14
                value_64 = value_63 + ".prototype.formatRange"
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19(state, value_61, value_62, value_65)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("formatRangeToParts")
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l49_dfa465f779_14
                value_71 = value_70 + ".prototype.formatRangeToParts"
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = fn_t2p_rt_intl_date_time_format_ts_unavaila_cef7547b19(state, value_68, value_69, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_76)
                value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l49_dfa465f779_14
                value_80 = value_79
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                _stmt_stack[-1].append(value_81)
                state._heap.poll()
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_75, value_78, value_82, value_83, value_84, value_85)
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l48_6e13c3f6c3_13
                value_88 = value_87.tag
                value_89 = value_88 == 7
                if value_89:
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l48_6e13c3f6c3_13
                        if value_90.tag != 7:
                            raise PortableFault(1, None)
                        value_91 = value_90._read(0)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("prototype")
                        _stmt_stack[-1].append(value_93)
                        value_94 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_1acc9f85dd.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = value_94
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(False)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(False)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_92, value_93, value_97, value_98, value_99, value_100)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_102 = local_t2p_l48_6e13c3f6c3_13
                        if value_102.tag != 7:
                            raise PortableFault(1, None)
                        value_103 = value_102._read(0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l49_dfa465f779_14
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("supportedLocalesOf")
                        _stmt_stack[-1].append(value_107)
                        value_108 = fn_t2p_rt_intl_date_time_format_ts_boundary_71e34360ee(state, value_104, value_106, value_107)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l48_6e13c3f6c3_13
                state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520.value = value_109
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_110 = state.global_t2p_rt_intl_date_time_format_ts_classVal_11cc11f520.get()
                _roots.operands[0].append(value_110)
                return value_110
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_0d45dad24b = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l50_a93244f920_0.get()
                value_6 = "t2p: " + value_5
                value_7 = value_6 + "."
                value_8 = local_t2p_l51_495981ac44_1.get()
                value_9 = value_7 + value_8
                value_10 = value_9 + " is not translated yet"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30, unit_232313f05355
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_ed91ba9f30 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Intl.DurationFormat requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_986950e924 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Intl.DurationFormat is not translated yet")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_df5cacfcba = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Intl.DateTimeFormat.prototype.format is not translated yet")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
                _stmt_stack[-1].append(value_4)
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

def fn_t2p_rt_intl_date_time_format_ts_zones_11_be3d282497(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_zones_11_be3d282497"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

_linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97 = False
def fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_2b79d38f97 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6 = False
def fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_duration_25bb44a1a6 = True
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

_linked_fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559 = False
def fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_0cb8335559 = True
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
