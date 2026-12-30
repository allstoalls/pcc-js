# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422 = False
def fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, local_t2p_l15002_e092bf1ea2_0, local_t2p_l15003_4d4582d46e_1, local_t2p_l15004_902f8db304_2, local_t2p_l15005_931b976b73_3) -> str:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422"
    global _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422 = True
    with state._heap.frame(state, (local_t2p_l15002_e092bf1ea2_0, local_t2p_l15003_4d4582d46e_1, local_t2p_l15004_902f8db304_2, local_t2p_l15005_931b976b73_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l15002_e092bf1ea2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l15003_4d4582d46e_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l15006_460efa0688_10 = value_10
                _roots.scopes[-1].append(local_t2p_l15006_460efa0688_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l15006_460efa0688_10
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 0
                if value_14:
                    try:
                        value_15 = local_t2p_l15005_931b976b73_3.get()
                        return value_15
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
                value_16 = local_t2p_l15006_460efa0688_10
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_18)
                local_t2p_l15007_09ab8f80a3_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l15008_4b2f7b758e_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l15008_4b2f7b758e_20
                            value_23 = local_t2p_l15004_902f8db304_2.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l15004_902f8db304_2.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l15008_4b2f7b758e_20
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
                                value_36 = local_t2p_l15007_09ab8f80a3_19
                                value_37 = value_35 == value_36
                                if value_37:
                                    try:
                                        value_38 = local_t2p_l15007_09ab8f80a3_19
                                        return value_38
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
                                value_39 = local_t2p_l15008_4b2f7b758e_20
                                value_40 = value_39 + 1.0
                                local_t2p_l15008_4b2f7b758e_20 = value_40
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
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l15007_09ab8f80a3_19
                value_44 = "Value " + value_43
                value_45 = value_44 + " out of range for Intl.Segmenter options property "
                value_46 = local_t2p_l15003_4d4582d46e_1.get()
                value_47 = value_45 + value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_42, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_50)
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
                value_52 = local_t2p_l15005_931b976b73_3.get()
                return value_52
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e31622cb10 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e31622cb10(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e31622cb10"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e31622cb10, unit_53e814a63acd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e31622cb10:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_a as unit_53e814a63acd
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_e31622cb10 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_53e814a63acd.fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e48c3bfc8 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e48c3bfc8(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e48c3bfc8"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e48c3bfc8, unit_53e814a63acd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e48c3bfc8:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_a as unit_53e814a63acd
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e48c3bfc8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_53e814a63acd.fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_763cdbd992 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_763cdbd992(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_763cdbd992"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_763cdbd992, unit_616830b66fed
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_763cdbd992:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_0 as unit_616830b66fed
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_763cdbd992 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_616830b66fed.fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76(state)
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
