# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395(state, local_t2p_l14712_e435178f96_0) -> float:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395"
    with state._heap.frame(state, (local_t2p_l14712_e435178f96_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14712_e435178f96_0.get()
                value_3 = value_2 >= 65.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l14712_e435178f96_0.get()
                    value_6 = value_5 <= 90.0
                    value_4 = value_6
                if value_4:
                    value_8 = local_t2p_l14712_e435178f96_0.get()
                    value_9 = value_8 + 32.0
                    value_7 = value_9
                else:
                    value_10 = local_t2p_l14712_e435178f96_0.get()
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

_linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e = False
def fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e(state, local_t2p_l14713_9dd4af0fa5_0) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e, unit_a15cf9477fc1
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e:
        from pcc_js.runtime.units.runtime_source import intl_time_zones_7c8137a87a as unit_a15cf9477fc1
        _linked_fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e = True
    with state._heap.frame(state, (local_t2p_l14713_9dd4af0fa5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14713_9dd4af0fa5_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14714_177def105e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l14714_177def105e_5)
                    value_8 = value_7
                local_t2p_l14715_dd9bed9bf0_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l14715_dd9bed9bf0_8.get()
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
                    local_t2p_l14716_63d615b1a8_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l14716_63d615b1a8_15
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
                                            value_27 = local_t2p_l14716_63d615b1a8_15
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
                                            local_t2p_l14717_b7bcb63983_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_35 = _roots.keep(local_t2p_l14717_b7bcb63983_33)
                                        value_36 = value_35
                                    local_t2p_l14718_aa169fabac_36 = _roots.bind(_Cell(value_36))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l14719_7322c72666_37 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l14720_7041ea5974_38 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_40 = local_t2p_l14720_7041ea5974_38
                                                value_41 = local_t2p_l14718_aa169fabac_36.get()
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
                                                    nonlocal local_t2p_l14716_63d615b1a8_15, local_t2p_l14719_7322c72666_37, local_t2p_l14720_7041ea5974_38
                                                    with _roots.heap.statement_context:
                                                        value_49 = local_t2p_l14720_7041ea5974_38
                                                        value_50 = local_t2p_l14718_aa169fabac_36.get()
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
                                                            value_57 = local_t2p_l14718_aa169fabac_36.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            if value_57 is None:
                                                                raise PortableFault(1, None)
                                                            value_58 = value_57.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = local_t2p_l14720_7041ea5974_38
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
                                                        value_64 = local_t2p_l14720_7041ea5974_38
                                                        value_65 = local_t2p_l14719_7322c72666_37
                                                        value_66 = value_64 - value_65
                                                        value_67 = local_t2p_l14715_dd9bed9bf0_8.get()
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        value_69 = len(value_68.cells)
                                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                                        value_71 = float(value_70)
                                                        value_72 = value_66 == value_71
                                                        local_t2p_l14721_17a1dfbbc1_72 = value_72
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l14722_fdd265bcbe_73 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_75 = local_t2p_l14721_17a1dfbbc1_72
                                                                    value_76 = value_75
                                                                    if value_75:
                                                                        value_77 = local_t2p_l14722_fdd265bcbe_73
                                                                        value_78 = local_t2p_l14715_dd9bed9bf0_8.get()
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
                                                                        value_85 = local_t2p_l14718_aa169fabac_36.get()
                                                                        _stmt_stack[-1].append(value_85)
                                                                        if value_85 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_86 = value_85.get()
                                                                        _stmt_stack[-1].append(value_86)
                                                                        value_87 = local_t2p_l14719_7322c72666_37
                                                                        value_88 = local_t2p_l14722_fdd265bcbe_73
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
                                                                        value_94 = fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395(state, value_93)
                                                                        value_95 = local_t2p_l14715_dd9bed9bf0_8.get()
                                                                        _stmt_stack[-1].append(value_95)
                                                                        if value_95 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_96 = value_95.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = local_t2p_l14722_fdd265bcbe_73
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
                                                                        value_102 = fn_t2p_rt_intl_date_time_format_ts_lower_14_6a82155395(state, value_101)
                                                                        value_103 = value_94 == value_102
                                                                        local_t2p_l14721_17a1dfbbc1_72 = value_103
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_104 = local_t2p_l14722_fdd265bcbe_73
                                                                        value_105 = value_104 + 1.0
                                                                        local_t2p_l14722_fdd265bcbe_73 = value_105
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
                                                        value_106 = local_t2p_l14721_17a1dfbbc1_72
                                                        if value_106:
                                                            try:
                                                                local_t2p_l14723_64568e2a1a_106 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_108 = local_t2p_l14723_64568e2a1a_106
                                                                        value_109 = local_t2p_l14718_aa169fabac_36.get()
                                                                        if value_109 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_110 = value_109.get()
                                                                        value_111 = len(value_110.cells)
                                                                        value_112 = int(value_111) & ((1 << 64) - 1)
                                                                        value_113 = float(value_112)
                                                                        value_114 = value_108 < value_113
                                                                        value_115 = value_114
                                                                        if value_114:
                                                                            value_116 = local_t2p_l14718_aa169fabac_36.get()
                                                                            if value_116 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_117 = value_116.get()
                                                                            value_118 = local_t2p_l14723_64568e2a1a_106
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
                                                                            value_124 = local_t2p_l14723_64568e2a1a_106
                                                                            value_125 = value_124 + 1.0
                                                                            local_t2p_l14723_64568e2a1a_106 = value_125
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
                                                                value_126 = local_t2p_l14718_aa169fabac_36.get()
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
                                                                value_130 = local_t2p_l14723_64568e2a1a_106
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
                                                        value_138 = local_t2p_l14720_7041ea5974_38
                                                        value_139 = value_138 + 1.0
                                                        local_t2p_l14719_7322c72666_37 = value_139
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
                                                    nonlocal local_t2p_l14716_63d615b1a8_15, local_t2p_l14719_7322c72666_37, local_t2p_l14720_7041ea5974_38
                                                    try:
                                                        value_141 = local_t2p_l14720_7041ea5974_38
                                                        value_142 = value_141 + 1.0
                                                        local_t2p_l14720_7041ea5974_38 = value_142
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
                                value_143 = local_t2p_l14716_63d615b1a8_15
                                value_144 = value_143 + 1.0
                                local_t2p_l14716_63d615b1a8_15 = value_144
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

_linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17 = False
def fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17(state) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17, unit_978244ecfe9e, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("TZ")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_1)
                _stmt_stack[-1].append(value_2)
                local_t2p_l14724_afa0db2a25_2 = value_2
                _roots.scopes[-1].append(local_t2p_l14724_afa0db2a25_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14724_afa0db2a25_2
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                if value_6:
                    value_8 = local_t2p_l14724_afa0db2a25_2
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e(state, value_11)
                    value_7 = value_12
                else:
                    value_7 = ""
                local_t2p_l14725_8ff36c512f_12 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l14725_8ff36c512f_12
                value_15 = value_14 == ""
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: Intl.DateTimeFormat needs an IANA time zone from its host")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
                        _stmt_stack[-1].append(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l14725_8ff36c512f_12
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

_linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75 = False
def fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75(state, local_t2p_l14726_0542a9a680_0) -> str:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75 = True
    with state._heap.frame(state, (local_t2p_l14726_0542a9a680_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14726_0542a9a680_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 1
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Intl.DateTimeFormat called on null or undefined")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_5)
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
                value_7 = local_t2p_l14726_0542a9a680_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17(state)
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
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14726_0542a9a680_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 != 7
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: Intl.DateTimeFormat primitive format options need object conversion")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
                        _stmt_stack[-1].append(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = [_Cell(item) for item in ("localeMatcher", "calendar", "numberingSystem", "hour12", "hourCycle", "timeZone", "weekday", "era", "year", "month", "day", "dayPeriod", "hour", "minute", "second", "fractionalSecondDigits", "timeZoneName", "formatMatcher", "dateStyle", "timeStyle",)]
                        value_17 = _Vector(value_16, 20)
                        local_t2p_l14727_b3a530012a_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l14727_b3a530012a_17)
                    value_20 = value_19
                local_t2p_l14728_f18b852670_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14729_3d625c33b7_21 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14730_c55b2289dc_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l14730_c55b2289dc_22
                            value_25 = local_t2p_l14728_f18b852670_20.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l14726_0542a9a680_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l14728_f18b852670_20.get()
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l14730_c55b2289dc_22
                                    value_38 = value_37
                                    if math.isnan(value_38):
                                        value_38 = 0
                                    elif math.isinf(value_38):
                                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                    else:
                                        value_38 = int(value_38)
                                    value_39 = int(value_38) & ((1 << 64) - 1)
                                    if value_39 < 0 or value_39 >= len(value_36.cells):
                                        raise PortableFault(1, None)
                                    value_40 = value_36.cells[value_39].get()
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l14731_fa9e377608_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l14731_fa9e377608_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l14731_fa9e377608_42
                                    value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                                    value_46 = value_45 == 0
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l14729_3d625c33b7_21, local_t2p_l14730_c55b2289dc_22
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_47()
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
                                    value_48 = local_t2p_l14728_f18b852670_20.get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l14730_c55b2289dc_22
                                    value_51 = value_50
                                    if math.isnan(value_51):
                                        value_51 = 0
                                    elif math.isinf(value_51):
                                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                    else:
                                        value_51 = int(value_51)
                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                    if value_52 < 0 or value_52 >= len(value_49.cells):
                                        raise PortableFault(1, None)
                                    value_53 = value_49.cells[value_52].get()
                                    value_54 = value_53 != "timeZone"
                                    if value_54:
                                        def value_55():
                                            nonlocal local_t2p_l14729_3d625c33b7_21, local_t2p_l14730_c55b2289dc_22
                                            with _roots.heap.statement_context:
                                                value_56 = local_t2p_l14728_f18b852670_20.get()
                                                _stmt_stack[-1].append(value_56)
                                                if value_56 is None:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = local_t2p_l14730_c55b2289dc_22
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
                                                value_61 = value_57.cells[value_60].get()
                                                value_62 = "t2p: Intl.DateTimeFormat option " + value_61
                                                value_63 = value_62 + " is not translated yet"
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_64)
                                                _stmt_stack[-1].append(value_65)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_55()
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
                                    value_66 = local_t2p_l14731_fa9e377608_42
                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_68)
                                    local_t2p_l14732_babac05c8c_69 = value_69
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_71 = local_t2p_l14732_babac05c8c_69
                                            value_72 = value_71.encode('utf-16-le')
                                            def value_73(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_74 = value_73(value_72)
                                            local_t2p_l14733_e7391c8947_74 = _roots.bind(_Cell(value_74))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_76 = _roots.keep(local_t2p_l14733_e7391c8947_74)
                                        value_77 = value_76
                                    local_t2p_l14734_d538052c38_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l14734_d538052c38_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l14734_d538052c38_77
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = len(value_80.cells)
                                    value_82 = int(value_81) & ((1 << 64) - 1)
                                    value_83 = float(value_82)
                                    value_84 = value_83 > 0.0
                                    value_85 = value_84
                                    if value_84:
                                        value_86 = local_t2p_l14734_d538052c38_77
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = 0.0
                                        if math.isnan(value_88):
                                            value_88 = 0
                                        elif math.isinf(value_88):
                                            value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                        else:
                                            value_88 = int(value_88)
                                        value_89 = int(value_88) & ((1 << 64) - 1)
                                        if value_89 < 0 or value_89 >= len(value_87.cells):
                                            raise PortableFault(1, None)
                                        value_90 = value_87.cells[value_89].get()
                                        value_91 = value_90 == 43.0
                                        value_92 = value_91
                                        if not value_91:
                                            value_93 = local_t2p_l14734_d538052c38_77
                                            if value_93 is None:
                                                raise PortableFault(1, None)
                                            value_94 = value_93.get()
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = 0.0
                                            if math.isnan(value_95):
                                                value_95 = 0
                                            elif math.isinf(value_95):
                                                value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                            else:
                                                value_95 = int(value_95)
                                            value_96 = int(value_95) & ((1 << 64) - 1)
                                            if value_96 < 0 or value_96 >= len(value_94.cells):
                                                raise PortableFault(1, None)
                                            value_97 = value_94.cells[value_96].get()
                                            value_98 = value_97 == 45.0
                                            value_92 = value_98
                                        value_85 = value_92
                                    if value_85:
                                        def value_99():
                                            nonlocal local_t2p_l14729_3d625c33b7_21, local_t2p_l14730_c55b2289dc_22, local_t2p_l14732_babac05c8c_69
                                            with _roots.heap.statement_context:
                                                value_100 = _Cell("t2p: Intl.DateTimeFormat with a UTC offset is not translated yet")
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_100)
                                                _stmt_stack[-1].append(value_101)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_99()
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
                                    value_102 = local_t2p_l14732_babac05c8c_69
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = fn_t2p_rt_intl_date_time_format_ts_canonica_d83a55505e(state, value_103)
                                    local_t2p_l14729_3d625c33b7_21 = value_104
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l14729_3d625c33b7_21
                                    value_106 = value_105 == ""
                                    if value_106:
                                        def value_107():
                                            nonlocal local_t2p_l14729_3d625c33b7_21, local_t2p_l14730_c55b2289dc_22, local_t2p_l14732_babac05c8c_69
                                            with _roots.heap.statement_context:
                                                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _Cell(value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = local_t2p_l14732_babac05c8c_69
                                                value_111 = "Invalid time zone specified: " + value_110
                                                value_112 = _Cell(value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_109, value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_114)
                                                _stmt_stack[-1].append(value_115)
                                            with _roots.heap.statement_context:
                                                return ("",)
                                        _forwarded = value_107()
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
                                value_116 = local_t2p_l14730_c55b2289dc_22
                                value_117 = value_116 + 1.0
                                local_t2p_l14730_c55b2289dc_22 = value_117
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
                value_118 = local_t2p_l14729_3d625c33b7_21
                value_119 = value_118 == ""
                if value_119:
                    value_121 = fn_t2p_rt_intl_date_time_format_ts_hostZone_2db046fe17(state)
                    value_120 = value_121
                else:
                    value_122 = local_t2p_l14729_3d625c33b7_21
                    value_120 = value_122
                return value_120
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769 = False
def fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769(state, local_t2p_l14735_60277f9572_0, local_t2p_l14736_5430557295_1) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769 = True
    with state._heap.frame(state, (local_t2p_l14735_60277f9572_0, local_t2p_l14736_5430557295_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14736_5430557295_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l14737_70ca047996_6 = value_6
                _roots.scopes[-1].append(local_t2p_l14737_70ca047996_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l14737_70ca047996_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l14737_70ca047996_6
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 4
                    value_15 = value_14
                    if not value_14:
                        value_16 = local_t2p_l14737_70ca047996_6
                        if value_16.tag != 4:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = value_17 != "en-US"
                        value_15 = value_18
                    value_11 = value_15
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: Intl.DateTimeFormat admits only the en-US locale")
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
                value_21 = state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l14735_60277f9572_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l14736_5430557295_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_intl_date_time_format_ts_jsIntlZo_82fa450d75(state, value_27)
                if not isinstance(value_21, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_21.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
                value_21.set_entry(value_22, value_28)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c = False
def fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c(state, local_t2p_l14738_386b791d2e_0, local_t2p_l14739_53e2bb35e3_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c = True
    with state._heap.frame(state, (local_t2p_l14738_386b791d2e_0, local_t2p_l14739_53e2bb35e3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l14740_3a8a6c827d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l14740_3a8a6c827d_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14740_3a8a6c827d_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14739_53e2bb35e3_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l14740_3a8a6c827d_9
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

def fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f(state, local_t2p_l14741_4475491b3f_0, local_t2p_l14742_a45a177412_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f"
    with state._heap.frame(state, (local_t2p_l14741_4475491b3f_0, local_t2p_l14742_a45a177412_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14741_4475491b3f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l14741_4475491b3f_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 7:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l14742_a45a177412_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = fn_t2p_rt_intl_date_time_format_ts_initiali_0893237769(state, value_8, value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l14741_4475491b3f_0.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569 = False
def fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569(state, local_t2p_l14743_4fef6b286d_0, local_t2p_l14744_754a77b15d_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569 = True
    with state._heap.frame(state, (local_t2p_l14743_4fef6b286d_0, local_t2p_l14744_754a77b15d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14743_4fef6b286d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l14743_4fef6b286d_0.get()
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
                        value_12 = local_t2p_l14743_4fef6b286d_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, value_14)
                        value_16 = "Method UnwrapDateTimeFormat called on incompatible receiver " + value_15
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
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
                        value_19 = [_Cell(item) for item in ("locale", "calendar", "numberingSystem", "timeZone", "year", "month", "day",)]
                        value_20 = _Vector(value_19, 7)
                        local_t2p_l14745_7b4248aa19_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l14745_7b4248aa19_20)
                    value_23 = value_22
                local_t2p_l14746_23e3d7c581_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14746_23e3d7c581_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_25 = _Cell("en-US")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("gregory")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("latn")
                        _stmt_stack[-1].append(value_27)
                        value_28 = state.global_t2p_rt_intl_date_time_format_ts_zones_12_96eee09797.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l14743_4fef6b286d_0.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29.tag != 7:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        _stmt_stack[-1].append(value_30)
                        if not isinstance(value_28, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_28.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
                        value_31 = _roots.keep(value_28.entries.get(id(value_30)))
                        if value_31 is None:
                            value_32 = ""
                        else:
                            value_32 = value_31[1]
                        value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("numeric")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("numeric")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("numeric")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _roots.keep(_Vector([value_25, value_26, value_27, value_34, value_35, value_36, value_37], 7))
                        local_t2p_l14747_1e4be31a00_38 = _roots.bind(_Cell(value_38))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l14747_1e4be31a00_38)
                    value_41 = value_40
                local_t2p_l14748_ef6eeab172_41 = value_41
                _roots.scopes[-1].append(local_t2p_l14748_ef6eeab172_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_43)
                local_t2p_l14749_a3822dafa5_43 = value_43
                _roots.scopes[-1].append(local_t2p_l14749_a3822dafa5_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14750_d85ca3879b_44 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_46 = local_t2p_l14750_d85ca3879b_44
                            value_47 = local_t2p_l14746_23e3d7c581_23
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            value_49 = len(value_48.cells)
                            value_50 = int(value_49) & ((1 << 64) - 1)
                            value_51 = float(value_50)
                            value_52 = value_46 < value_51
                            value_53 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_53:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l14749_a3822dafa5_43
                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l14746_23e3d7c581_23
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l14750_d85ca3879b_44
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
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l14748_ef6eeab172_41
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l14750_d85ca3879b_44
                                value_67 = value_66
                                if math.isnan(value_67):
                                    value_67 = 0
                                elif math.isinf(value_67):
                                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                else:
                                    value_67 = int(value_67)
                                value_68 = int(value_67) & ((1 << 64) - 1)
                                if value_68 < 0 or value_68 >= len(value_65.cells):
                                    raise PortableFault(1, None)
                                value_69 = value_65.cells[value_68].get()
                                value_70 = value_69
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                _stmt_stack[-1].append(value_71)
                                state._heap.poll()
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_56, value_63, value_72)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_74 = local_t2p_l14750_d85ca3879b_44
                                value_75 = value_74 + 1.0
                                local_t2p_l14750_d85ca3879b_44 = value_75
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
                value_76 = local_t2p_l14749_a3822dafa5_43
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _roots.operands[0].append(value_77)
                return value_77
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

_linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57 = False
def fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, local_t2p_l14751_19b0b95e78_0, local_t2p_l14752_85a87a405b_1, local_t2p_l14753_789acbcb24_2) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57 = True
    with state._heap.frame(state, (local_t2p_l14751_19b0b95e78_0, local_t2p_l14752_85a87a405b_1, local_t2p_l14753_789acbcb24_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                local_t2p_l14754_9af514de71_4 = value_4
                _roots.scopes[-1].append(local_t2p_l14754_9af514de71_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l14751_19b0b95e78_0.get()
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
                        value_10 = local_t2p_l14752_85a87a405b_1.get()
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
                        value_13 = local_t2p_l14754_9af514de71_4
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l14754_9af514de71_4
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l14754_9af514de71_4
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l14753_789acbcb24_2.get()
                        value_20 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_12, value_14, value_16, value_18, False, False, True, True, value_19))
                        local_t2p_l14755_008b7633df_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l14755_008b7633df_20)
                    value_23 = value_22
                value_24 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_23))
                    value_25 = len(value_9.cells)
                    value_9.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                    if value_9.capacity != value_24:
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

_linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9 = False
def fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, local_t2p_l14756_380ad7cead_0, local_t2p_l14757_4a470d53ed_1, local_t2p_l14758_3beb823ba5_2) -> None:
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9 = True
    with state._heap.frame(state, (local_t2p_l14756_380ad7cead_0, local_t2p_l14757_4a470d53ed_1, local_t2p_l14758_3beb823ba5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14756_380ad7cead_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l14758_3beb823ba5_2.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l14758_3beb823ba5_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14757_4a470d53ed_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14758_3beb823ba5_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_9, value_10, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_5, value_7, value_23, value_24, value_25, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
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
                local_t2p_l14759_c467954f8b_5 = "Intl.DurationFormat"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = _Cell("DurationFormat")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_9()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_7, value_8, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l14760_922bb85f19_15 = value_15
                _roots.scopes[-1].append(local_t2p_l14760_922bb85f19_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l14761_f12b0048a1_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14761_f12b0048a1_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l14761_f12b0048a1_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("constructor")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l14760_922bb85f19_15
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_26, value_27, value_30, value_31, value_32, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l14761_f12b0048a1_23
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l14759_c467954f8b_5
                value_39 = value_38 + ".prototype.resolvedOptions"
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_36, value_37, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l14761_f12b0048a1_23
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l14759_c467954f8b_5
                value_45 = value_44 + ".prototype"
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("format")
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_43, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l14761_f12b0048a1_23
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14759_c467954f8b_5
                value_52 = value_51 + ".prototype"
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("formatToParts")
                _stmt_stack[-1].append(value_54)
                value_55 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_50, value_53, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l14761_f12b0048a1_23
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l14759_c467954f8b_5
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                _stmt_stack[-1].append(value_63)
                state._heap.poll()
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_57, value_60, value_64, value_65, value_66, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l14760_922bb85f19_15
                value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                value_71 = value_70 == 7
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l14760_922bb85f19_15
                        if value_72.tag != 7:
                            raise PortableFault(1, None)
                        value_73 = value_72._read(0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("prototype")
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l14761_f12b0048a1_23
                        value_77 = value_76
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(False)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_74, value_75, value_79, value_80, value_81, value_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l14760_922bb85f19_15
                        if value_84.tag != 7:
                            raise PortableFault(1, None)
                        value_85 = value_84._read(0)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l14759_c467954f8b_5
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("supportedLocalesOf")
                        _stmt_stack[-1].append(value_89)
                        value_90 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_86, value_88, value_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l14760_922bb85f19_15
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.value = _storage._store_722c8d56560652(state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.value, value_92)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_93 = state.global_t2p_rt_intl_date_time_format_ts_duration_2157587c1f.get()
                value_94 = _storage._copy_722c8d56560652(value_93, False)
                _roots.operands[0].append(value_94)
                return value_94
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        _roots.operands[0].append(value_5)
                        return value_5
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
                value_6 = _Cell("DateTimeFormat")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_called_4_1896094a8c), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_construc_732bd44e5f), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_6, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l14762_495f80c88b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l14762_495f80c88b_14)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14763_35af51142a_15 = "Intl.DateTimeFormat"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("constructor")
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l14762_495f80c88b_14
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, value_19, value_22, value_23, value_24, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_32()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_resolved_77bb0a4569), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_28, value_29, value_36, value_37, value_38, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("formatToParts")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l14763_35af51142a_15
                value_45 = value_44 + ".prototype.formatToParts"
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_42, value_43, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("format")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("get format")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(0.0)
                _stmt_stack[-1].append(value_52)
                def value_53():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_53()
                    return _Function(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1, invoke, clone, state._function_code(fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1), (state, ))
                value_54 = _roots.keep(value_53())
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_51, value_52, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_49, value_50, value_57, value_59, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("formatRange")
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l14763_35af51142a_15
                value_66 = value_65 + ".prototype.formatRange"
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_63, value_64, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("formatRangeToParts")
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l14763_35af51142a_15
                value_73 = value_72 + ".prototype.formatRangeToParts"
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = fn_t2p_rt_intl_date_time_format_ts_unavaila_ac0fae2c57(state, value_70, value_71, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l14763_35af51142a_15
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                _stmt_stack[-1].append(value_83)
                state._heap.poll()
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(False)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_77, value_80, value_84, value_85, value_86, value_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l14762_495f80c88b_14
                value_90 = _storage._read_tag_722c8d56560652(value_89, _roots.operands[-1])
                value_91 = value_90 == 7
                if value_91:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l14762_495f80c88b_14
                        if value_92.tag != 7:
                            raise PortableFault(1, None)
                        value_93 = value_92._read(0)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("prototype")
                        _stmt_stack[-1].append(value_95)
                        value_96 = state.global_t2p_rt_intl_date_time_format_ts_prototyp_6205d2cead.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = value_96
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_97,))
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(False)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_94, value_95, value_99, value_100, value_101, value_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l14762_495f80c88b_14
                        if value_104.tag != 7:
                            raise PortableFault(1, None)
                        value_105 = value_104._read(0)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l14763_35af51142a_15
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("supportedLocalesOf")
                        _stmt_stack[-1].append(value_109)
                        value_110 = fn_t2p_rt_intl_date_time_format_ts_boundary_b1ff9a0ef9(state, value_106, value_108, value_109)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l14762_495f80c88b_14
                value_112 = _storage._copy_722c8d56560652(value_111, False)
                state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.value = _storage._store_722c8d56560652(state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.value, value_112)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_113 = state.global_t2p_rt_intl_date_time_format_ts_classVal_e5a4773fea.get()
                value_114 = _storage._copy_722c8d56560652(value_113, False)
                _roots.operands[0].append(value_114)
                return value_114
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40(state, local_t2p_l14764_0b2e11c787_0, local_t2p_l14765_d1f45233ee_1, local_t2p_l14766_0b4841e21e_2, local_t2p_l14767_80e04b0a12_3):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_72bac2bb40 = True
    with state._heap.frame(state, (local_t2p_l14764_0b2e11c787_0, local_t2p_l14765_d1f45233ee_1, local_t2p_l14766_0b4841e21e_2, local_t2p_l14767_80e04b0a12_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14764_0b2e11c787_0.get()
                value_6 = "t2p: " + value_5
                value_7 = value_6 + "."
                value_8 = local_t2p_l14765_d1f45233ee_1.get()
                value_9 = value_7 + value_8
                value_10 = value_9 + " is not translated yet"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455(state, local_t2p_l14768_6bb3158753_0, local_t2p_l14769_f974fbd393_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_8890b11455 = True
    with state._heap.frame(state, (local_t2p_l14768_6bb3158753_0, local_t2p_l14769_f974fbd393_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Intl.DurationFormat requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54(state, local_t2p_l14770_99a6a90a89_0, local_t2p_l14771_2f670b0d36_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_1785ee9a54 = True
    with state._heap.frame(state, (local_t2p_l14770_99a6a90a89_0, local_t2p_l14771_2f670b0d36_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Intl.DurationFormat is not translated yet")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1 = False
def fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1(state, local_t2p_l14772_84df4e7c61_0, local_t2p_l14773_52441b55dd_1):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_intl_date_time_format_ts_t2p_stat_b8e27d7bd1 = True
    with state._heap.frame(state, (local_t2p_l14772_84df4e7c61_0, local_t2p_l14773_52441b55dd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Intl.DateTimeFormat.prototype.format is not translated yet")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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

def fn_t2p_rt_intl_date_time_format_ts_zones_12_537724d9ef(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_zones_12_537724d9ef"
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

_linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413 = False
def fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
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

_linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e = False
def fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e = True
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

_linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe = False
def fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe"
    global _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe = True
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

def fn_t2p_rt_intl_date_time_format_ts_t2p_u743_d6230d46bb(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_u743_d6230d46bb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_intl_date_time_format_ts_zones_12_537724d9ef(state)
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

def fn_t2p_rt_intl_date_time_format_ts_t2p_u743_ad7ee999dc(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_u743_ad7ee999dc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_intl_date_time_format_ts_prototyp_d42b406413(state)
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

def fn_t2p_rt_intl_date_time_format_ts_t2p_u743_e8b612baf0(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_u743_e8b612baf0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_intl_date_time_format_ts_duration_ed3a403e5e(state)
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

def fn_t2p_rt_intl_date_time_format_ts_t2p_u743_0d22fb4c98(state):
    "Generated function: fn_t2p_rt_intl_date_time_format_ts_t2p_u743_0d22fb4c98"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_intl_date_time_format_ts_classVal_7a056601fe(state)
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
