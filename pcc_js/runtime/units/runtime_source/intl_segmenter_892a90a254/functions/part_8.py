# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472(state, local_t2p_l14963_24ed559bbe_0, local_t2p_l14964_c4193e32e7_1) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472"
    with state._heap.frame(state, (local_t2p_l14963_24ed559bbe_0, local_t2p_l14964_c4193e32e7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l14963_24ed559bbe_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = local_t2p_l14964_c4193e32e7_1.get()
                value_6 = value_5
                if math.isnan(value_6):
                    value_6 = 0
                elif math.isinf(value_6):
                    value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
                else:
                    value_6 = int(value_6)
                value_7 = int(value_6) & ((1 << 64) - 1)
                if value_7 < 0 or value_7 >= len(value_4.cells):
                    raise PortableFault(1, None)
                value_8 = value_4.cells[value_7].get()
                local_t2p_l14965_c19d9b3ac3_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l14965_c19d9b3ac3_8
                value_11 = value_10 >= 55296.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l14965_c19d9b3ac3_8
                    value_14 = value_13 <= 56319.0
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l14964_c4193e32e7_1.get()
                    value_17 = value_16 + 1.0
                    value_18 = local_t2p_l14963_24ed559bbe_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = len(value_19.cells)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_17 < value_22
                    value_15 = value_23
                if value_15:
                    try:
                        value_24 = local_t2p_l14963_24ed559bbe_0.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = local_t2p_l14964_c4193e32e7_1.get()
                        value_27 = value_26 + 1.0
                        value_28 = value_27
                        if math.isnan(value_28):
                            value_28 = 0
                        elif math.isinf(value_28):
                            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                        else:
                            value_28 = int(value_28)
                        value_29 = int(value_28) & ((1 << 64) - 1)
                        if value_29 < 0 or value_29 >= len(value_25.cells):
                            raise PortableFault(1, None)
                        value_30 = value_25.cells[value_29].get()
                        local_t2p_l14966_76f7fcc7fd_30 = value_30
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l14966_76f7fcc7fd_30
                        value_33 = value_32 >= 56320.0
                        value_34 = value_33
                        if value_33:
                            value_35 = local_t2p_l14966_76f7fcc7fd_30
                            value_36 = value_35 <= 57343.0
                            value_34 = value_36
                        if value_34:
                            try:
                                value_37 = local_t2p_l14965_c19d9b3ac3_8
                                value_38 = value_37 - 55296.0
                                value_39 = value_38 * 1024.0
                                value_40 = local_t2p_l14966_76f7fcc7fd_30
                                value_41 = value_40 - 56320.0
                                value_42 = value_39 + value_41
                                value_43 = value_42 + 65536.0
                                return value_43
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l14965_c19d9b3ac3_8
                return value_44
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

_linked_fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f = False
def fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, local_t2p_l14967_8ad7c8f7ac_0, local_t2p_l14968_50addc45a8_1) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f"
    global _linked_fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f, unit_6b6e53409227, unit_fc95398b0bc4
    if not _linked_fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f:
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_7 as unit_fc95398b0bc4
        _linked_fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f = True
    with state._heap.frame(state, (local_t2p_l14967_8ad7c8f7ac_0, local_t2p_l14968_50addc45a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l14968_50addc45a8_1.get()
                local_t2p_l14969_a11e8017ef_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = -(1.0)
                local_t2p_l14970_3ee7c48141_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14971_b2adc7b93c_6 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14972_13fc4ff5e1_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14973_7260de8039_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_10 = local_t2p_l14969_a11e8017ef_3
                        value_11 = local_t2p_l14967_8ad7c8f7ac_0.get()
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = len(value_12.cells)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        value_15 = float(value_14)
                        value_16 = value_10 < value_15
                        value_17 = value_16
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_17:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l14967_8ad7c8f7ac_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l14969_a11e8017ef_3
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472(state, value_19, value_21)
                            local_t2p_l14974_56e2ccd639_22 = value_22
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l14974_56e2ccd639_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_fc95398b0bc4.fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875(state, value_25)
                            local_t2p_l14975_192e7f3532_26 = value_26
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l14975_192e7f3532_26
                            value_29 = state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33.get()
                            value_30 = value_28 == value_29
                            value_31 = value_30
                            if not value_30:
                                value_32 = local_t2p_l14975_192e7f3532_26
                                value_33 = state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3.get()
                                value_34 = value_32 == value_33
                                value_31 = value_34
                            value_35 = value_31
                            if not value_31:
                                value_36 = local_t2p_l14975_192e7f3532_26
                                value_37 = state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87.get()
                                value_38 = value_36 == value_37
                                value_35 = value_38
                            value_39 = value_35
                            if not value_35:
                                value_40 = local_t2p_l14975_192e7f3532_26
                                value_41 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.get()
                                value_42 = value_40 == value_41
                                value_39 = value_42
                            local_t2p_l14976_10818962d9_42 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l14970_3ee7c48141_5
                            value_45 = value_44 >= 0.0
                            if value_45:
                                try:
                                    local_t2p_l14977_f2b4a43ff2_45 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l14970_3ee7c48141_5
                                    value_48 = state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6.get()
                                    value_49 = value_47 == value_48
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42, local_t2p_l14977_f2b4a43ff2_45
                                            try:
                                                value_51 = local_t2p_l14975_192e7f3532_26
                                                value_52 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.get()
                                                value_53 = value_51 == value_52
                                                local_t2p_l14977_f2b4a43ff2_45 = value_53
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_50()
                                    else:
                                        def value_54():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42, local_t2p_l14977_f2b4a43ff2_45
                                            with _roots.heap.statement_context:
                                                value_55 = local_t2p_l14970_3ee7c48141_5
                                                value_56 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.get()
                                                value_57 = value_55 == value_56
                                                value_58 = value_57
                                                if not value_57:
                                                    value_59 = local_t2p_l14970_3ee7c48141_5
                                                    value_60 = state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5.get()
                                                    value_61 = value_59 == value_60
                                                    value_58 = value_61
                                                value_62 = value_58
                                                if not value_58:
                                                    value_63 = local_t2p_l14975_192e7f3532_26
                                                    value_64 = state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6.get()
                                                    value_65 = value_63 == value_64
                                                    value_62 = value_65
                                                value_66 = value_62
                                                if not value_62:
                                                    value_67 = local_t2p_l14975_192e7f3532_26
                                                    value_68 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61.get()
                                                    value_69 = value_67 == value_68
                                                    value_66 = value_69
                                                value_70 = value_66
                                                if not value_66:
                                                    value_71 = local_t2p_l14975_192e7f3532_26
                                                    value_72 = state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5.get()
                                                    value_73 = value_71 == value_72
                                                    value_70 = value_73
                                                if value_70:
                                                    try:
                                                        local_t2p_l14977_f2b4a43ff2_45 = False
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l14976_10818962d9_42
                                                        value_75 = value_74
                                                        if not value_74:
                                                            value_76 = local_t2p_l14975_192e7f3532_26
                                                            value_77 = state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d.get()
                                                            value_78 = value_76 == value_77
                                                            value_75 = value_78
                                                        value_79 = value_75
                                                        if not value_75:
                                                            value_80 = local_t2p_l14970_3ee7c48141_5
                                                            value_81 = state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486.get()
                                                            value_82 = value_80 == value_81
                                                            value_79 = value_82
                                                        if value_79:
                                                            try:
                                                                local_t2p_l14977_f2b4a43ff2_45 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_83 = local_t2p_l14970_3ee7c48141_5
                                                                value_84 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983.get()
                                                                value_85 = value_83 == value_84
                                                                if value_85:
                                                                    try:
                                                                        value_86 = local_t2p_l14975_192e7f3532_26
                                                                        value_87 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983.get()
                                                                        value_88 = value_86 == value_87
                                                                        value_89 = value_88
                                                                        if not value_88:
                                                                            value_90 = local_t2p_l14975_192e7f3532_26
                                                                            value_91 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.get()
                                                                            value_92 = value_90 == value_91
                                                                            value_89 = value_92
                                                                        value_93 = value_89
                                                                        if not value_89:
                                                                            value_94 = local_t2p_l14975_192e7f3532_26
                                                                            value_95 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.get()
                                                                            value_96 = value_94 == value_95
                                                                            value_93 = value_96
                                                                        value_97 = value_93
                                                                        if not value_93:
                                                                            value_98 = local_t2p_l14975_192e7f3532_26
                                                                            value_99 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.get()
                                                                            value_100 = value_98 == value_99
                                                                            value_97 = value_100
                                                                        local_t2p_l14977_f2b4a43ff2_45 = value_97
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_101 = local_t2p_l14970_3ee7c48141_5
                                                                        value_102 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.get()
                                                                        value_103 = value_101 == value_102
                                                                        value_104 = value_103
                                                                        if not value_103:
                                                                            value_105 = local_t2p_l14970_3ee7c48141_5
                                                                            value_106 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.get()
                                                                            value_107 = value_105 == value_106
                                                                            value_104 = value_107
                                                                        if value_104:
                                                                            try:
                                                                                value_108 = local_t2p_l14975_192e7f3532_26
                                                                                value_109 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800.get()
                                                                                value_110 = value_108 == value_109
                                                                                value_111 = value_110
                                                                                if not value_110:
                                                                                    value_112 = local_t2p_l14975_192e7f3532_26
                                                                                    value_113 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.get()
                                                                                    value_114 = value_112 == value_113
                                                                                    value_111 = value_114
                                                                                local_t2p_l14977_f2b4a43ff2_45 = value_111
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_115 = local_t2p_l14970_3ee7c48141_5
                                                                                value_116 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.get()
                                                                                value_117 = value_115 == value_116
                                                                                value_118 = value_117
                                                                                if not value_117:
                                                                                    value_119 = local_t2p_l14970_3ee7c48141_5
                                                                                    value_120 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.get()
                                                                                    value_121 = value_119 == value_120
                                                                                    value_118 = value_121
                                                                                if value_118:
                                                                                    def value_122():
                                                                                        nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42, local_t2p_l14977_f2b4a43ff2_45
                                                                                        try:
                                                                                            value_123 = local_t2p_l14975_192e7f3532_26
                                                                                            value_124 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1.get()
                                                                                            value_125 = value_123 == value_124
                                                                                            local_t2p_l14977_f2b4a43ff2_45 = value_125
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    value_122()
                                                                                else:
                                                                                    def value_126():
                                                                                        nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42, local_t2p_l14977_f2b4a43ff2_45
                                                                                        with _roots.heap.statement_context:
                                                                                            value_127 = local_t2p_l14975_192e7f3532_26
                                                                                            value_128 = state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488.get()
                                                                                            value_129 = value_127 == value_128
                                                                                            if value_129:
                                                                                                try:
                                                                                                    value_130 = local_t2p_l14972_13fc4ff5e1_7
                                                                                                    value_131 = value_130 == 2.0
                                                                                                    local_t2p_l14977_f2b4a43ff2_45 = value_131
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            else:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_132 = local_t2p_l14975_192e7f3532_26
                                                                                                    value_133 = state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994.get()
                                                                                                    value_134 = value_132 == value_133
                                                                                                    if value_134:
                                                                                                        try:
                                                                                                            value_135 = local_t2p_l14973_7260de8039_8
                                                                                                            value_136 = value_135 == 2.0
                                                                                                            local_t2p_l14977_f2b4a43ff2_45 = value_136
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                    else:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_137 = local_t2p_l14975_192e7f3532_26
                                                                                                            value_138 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                                                                                                            value_139 = value_137 == value_138
                                                                                                            if value_139:
                                                                                                                try:
                                                                                                                    value_140 = local_t2p_l14970_3ee7c48141_5
                                                                                                                    value_141 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                                                                                                                    value_142 = value_140 == value_141
                                                                                                                    value_143 = value_142
                                                                                                                    if value_142:
                                                                                                                        value_144 = local_t2p_l14971_b2adc7b93c_6
                                                                                                                        value_143 = value_144
                                                                                                                    local_t2p_l14977_f2b4a43ff2_45 = value_143
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                            else:
                                                                                                                pass
                                                                                    value_126()
                                        value_54()
                                _stmt_stack.append([])
                                try:
                                    value_145 = local_t2p_l14977_f2b4a43ff2_45
                                    value_146 = not (value_145)
                                    if value_146:
                                        def value_147():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42, local_t2p_l14977_f2b4a43ff2_45
                                            _stmt_stack.append([])
                                            try:
                                                value_148 = local_t2p_l14969_a11e8017ef_3
                                                return (value_148,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_147()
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
                            else:
                                pass
                        try:
                            value_149 = local_t2p_l14975_192e7f3532_26
                            value_150 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                            value_151 = value_149 == value_150
                            value_152 = value_151
                            if value_151:
                                value_153 = local_t2p_l14970_3ee7c48141_5
                                value_154 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434.get()
                                value_155 = value_153 == value_154
                                value_156 = value_155
                                if value_155:
                                    value_157 = local_t2p_l14971_b2adc7b93c_6
                                    value_156 = value_157
                                value_158 = not (value_156)
                                value_152 = value_158
                            local_t2p_l14971_b2adc7b93c_6 = value_152
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l14975_192e7f3532_26
                            value_160 = state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488.get()
                            value_161 = value_159 == value_160
                            if value_161:
                                try:
                                    local_t2p_l14972_13fc4ff5e1_7 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l14972_13fc4ff5e1_7
                                    value_163 = value_162 == 1.0
                                    value_164 = value_163
                                    if value_163:
                                        value_165 = local_t2p_l14976_10818962d9_42
                                        value_164 = value_165
                                    if value_164:
                                        def value_166():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42
                                            _stmt_stack.append([])
                                            try:
                                                value_167 = local_t2p_l14975_192e7f3532_26
                                                value_168 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.get()
                                                value_169 = value_167 == value_168
                                                if value_169:
                                                    value_170 = 2.0
                                                else:
                                                    value_170 = 1.0
                                                local_t2p_l14972_13fc4ff5e1_7 = value_170
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_166()
                                    else:
                                        def value_171():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42
                                            try:
                                                local_t2p_l14972_13fc4ff5e1_7 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_171()
                                except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.statement_context:
                            value_172 = local_t2p_l14975_192e7f3532_26
                            value_173 = state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994.get()
                            value_174 = value_172 == value_173
                            if value_174:
                                try:
                                    local_t2p_l14973_7260de8039_8 = 1.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_175 = local_t2p_l14973_7260de8039_8
                                    value_176 = value_175 > 0.0
                                    value_177 = value_176
                                    if value_176:
                                        value_178 = local_t2p_l14975_192e7f3532_26
                                        value_179 = state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87.get()
                                        value_180 = value_178 == value_179
                                        value_177 = value_180
                                    if value_177:
                                        def value_181():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42
                                            try:
                                                local_t2p_l14973_7260de8039_8 = 2.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_181()
                                    else:
                                        def value_182():
                                            nonlocal local_t2p_l14969_a11e8017ef_3, local_t2p_l14970_3ee7c48141_5, local_t2p_l14971_b2adc7b93c_6, local_t2p_l14972_13fc4ff5e1_7, local_t2p_l14973_7260de8039_8, local_t2p_l14974_56e2ccd639_22, local_t2p_l14975_192e7f3532_26, local_t2p_l14976_10818962d9_42
                                            with _roots.heap.statement_context:
                                                value_183 = local_t2p_l14973_7260de8039_8
                                                value_184 = value_183 > 0.0
                                                value_185 = value_184
                                                if value_184:
                                                    value_186 = local_t2p_l14975_192e7f3532_26
                                                    value_187 = state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3.get()
                                                    value_188 = value_186 == value_187
                                                    value_189 = value_188
                                                    if not value_188:
                                                        value_190 = local_t2p_l14975_192e7f3532_26
                                                        value_191 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c.get()
                                                        value_192 = value_190 == value_191
                                                        value_189 = value_192
                                                    value_185 = value_189
                                                value_193 = not (value_185)
                                                if value_193:
                                                    try:
                                                        local_t2p_l14973_7260de8039_8 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_182()
                        try:
                            value_194 = local_t2p_l14975_192e7f3532_26
                            local_t2p_l14970_3ee7c48141_5 = value_194
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_195 = local_t2p_l14969_a11e8017ef_3
                            value_196 = local_t2p_l14974_56e2ccd639_22
                            value_197 = value_196 > 65535.0
                            if value_197:
                                value_198 = 2.0
                            else:
                                value_198 = 1.0
                            value_199 = value_195 + value_198
                            local_t2p_l14969_a11e8017ef_3 = value_199
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_200 = local_t2p_l14969_a11e8017ef_3
                return value_200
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

def fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 10.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 15.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
