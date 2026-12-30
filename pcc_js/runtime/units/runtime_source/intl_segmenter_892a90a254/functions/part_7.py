# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875 = False
def fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875(state, local_t2p_l14958_7eeeec261c_0) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875"
    global _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875, unit_2c61c2303840, unit_6b6e53409227
    if not _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875:
        from pcc_js.runtime.units.runtime_source import grapheme_break_table_7b1895b82f as unit_2c61c2303840
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875 = True
    with state._heap.frame(state, (local_t2p_l14958_7eeeec261c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l14959_7f99587d9b_1 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                local_t2p_l14960_60a5950cff_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_9 = local_t2p_l14960_60a5950cff_7
                        value_10 = local_t2p_l14959_7f99587d9b_1
                        value_11 = value_9 - value_10
                        value_12 = value_11 > 1.0
                        value_13 = value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_13:
                        break
                    try:
                        try:
                            value_14 = local_t2p_l14959_7f99587d9b_1
                            value_15 = local_t2p_l14960_60a5950cff_7
                            value_16 = local_t2p_l14959_7f99587d9b_1
                            value_17 = value_15 - value_16
                            value_18 = local_t2p_l14960_60a5950cff_7
                            value_19 = local_t2p_l14959_7f99587d9b_1
                            value_20 = value_18 - value_19
                            if 2.0 == 0.0:
                                value_21 = float('nan')
                            else:
                                try:
                                    value_21 = math.fmod(value_20, 2.0)
                                except ValueError:
                                    value_21 = float('nan')
                            value_22 = value_17 - value_21
                            if 2.0 == 0.0:
                                value_23 = float('nan') if value_22 == 0.0 or math.isnan(value_22) else math.copysign(float('inf'), value_22 * math.copysign(1.0, 2.0))
                            else:
                                value_23 = value_22 / 2.0
                            value_24 = value_14 + value_23
                            local_t2p_l14961_32fa59b4a6_24 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.get()
                            _stmt_stack[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l14961_32fa59b4a6_24
                            value_29 = value_28
                            if math.isnan(value_29):
                                value_29 = 0
                            elif math.isinf(value_29):
                                value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                            else:
                                value_29 = int(value_29)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            if value_30 < 0 or value_30 >= len(value_27.cells):
                                raise PortableFault(1, None)
                            value_31 = value_27.cells[value_30].get()
                            value_32 = local_t2p_l14958_7eeeec261c_0.get()
                            value_33 = value_32 * 32.0
                            value_34 = value_33 + 31.0
                            value_35 = value_31 > value_34
                            if value_35:
                                try:
                                    value_36 = local_t2p_l14961_32fa59b4a6_24
                                    local_t2p_l14960_60a5950cff_7 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_37 = local_t2p_l14961_32fa59b4a6_24
                                    local_t2p_l14959_7f99587d9b_1 = value_37
                                finally:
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
                value_38 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = local_t2p_l14959_7f99587d9b_1
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_39.cells):
                    raise PortableFault(1, None)
                value_43 = value_39.cells[value_42].get()
                if 32.0 == 0.0:
                    value_44 = float('nan')
                else:
                    try:
                        value_44 = math.fmod(value_43, 32.0)
                    except ValueError:
                        value_44 = float('nan')
                local_t2p_l14962_b3182ec1a3_44 = value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l14962_b3182ec1a3_44
                value_47 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf.get()
                value_48 = value_46 == value_47
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l14958_7eeeec261c_0.get()
                    value_51 = value_50 - 44032.0
                    if 28.0 == 0.0:
                        value_52 = float('nan')
                    else:
                        try:
                            value_52 = math.fmod(value_51, 28.0)
                        except ValueError:
                            value_52 = float('nan')
                    value_53 = value_52 != 0.0
                    value_49 = value_53
                if value_49:
                    value_55 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c.get()
                    value_54 = value_55
                else:
                    value_56 = local_t2p_l14962_b3182ec1a3_44
                    value_54 = value_56
                return value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e627285868 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e627285868(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e627285868"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e627285868, unit_53e814a63acd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e627285868:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_a as unit_53e814a63acd
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e627285868 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_53e814a63acd.fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b45c3fb120 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b45c3fb120(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b45c3fb120"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b45c3fb120, unit_2010d631dacc
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b45c3fb120:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_1 as unit_2010d631dacc
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b45c3fb120 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_2010d631dacc.fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_0a1e094662 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_0a1e094662(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_0a1e094662"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_0a1e094662, unit_6475e25e20c4
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_0a1e094662:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_b as unit_6475e25e20c4
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_0a1e094662 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6475e25e20c4.fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3(state)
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
