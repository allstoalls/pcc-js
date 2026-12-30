# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37 = False
def fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37(state, local_t2p_l15018_1e8acb714c_0, local_t2p_l15019_a58ac6a077_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37, unit_51fda80c043a, unit_6b6e53409227, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e1a960e6d875
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254 import types as unit_e1a960e6d875
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37 = True
    with state._heap.frame(state, (local_t2p_l15018_1e8acb714c_0, local_t2p_l15019_a58ac6a077_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l15018_1e8acb714c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l15018_1e8acb714c_0.get()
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
                        value_12 = _Cell("Intl.Segmenter")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("segment")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l15018_1e8acb714c_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, value_12, value_13, value_16)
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
                value_18 = local_t2p_l15019_a58ac6a077_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_22)
                local_t2p_l15020_b1dce3e58a_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.get()
                _stmt_stack[-1].append(value_25)
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l15021_369f0cf349_31 = value_31
                _roots.scopes[-1].append(local_t2p_l15021_369f0cf349_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = local_t2p_l15020_b1dce3e58a_23
                        with _roots.heap.scope_context:
                            try:
                                value_34 = local_t2p_l15020_b1dce3e58a_23
                                value_35 = value_34.encode('utf-16-le')
                                def value_36(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_37 = value_36(value_35)
                                local_t2p_l15022_19e75e6e39_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = _roots.keep(local_t2p_l15022_19e75e6e39_37)
                            value_40 = value_39
                        value_41 = _roots.keep(unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(value_33, value_40))
                        local_t2p_l15023_cb87cb9ac3_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l15023_cb87cb9ac3_41)
                    value_44 = value_43
                local_t2p_l15024_97d9fc33d9_44 = value_44
                _roots.scopes[-1].append(local_t2p_l15024_97d9fc33d9_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l15021_369f0cf349_31
                value_48 = local_t2p_l15024_97d9fc33d9_44
                if not isinstance(value_46, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_46.check(state._heap, value_47, 1, "t2p: invalid weak-table handle")
                value_46.set_entry(value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l15021_369f0cf349_31
                value_50 = value_49
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_50,))
                _roots.operands[0].append(value_51)
                return value_51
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

def fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 5.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 6.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_5b3262c271 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_5b3262c271(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_5b3262c271"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_5b3262c271, unit_fda03f4f6eb4
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_5b3262c271:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_d as unit_fda03f4f6eb4
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_5b3262c271 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fda03f4f6eb4.fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc36303afd = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc36303afd(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc36303afd"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc36303afd, unit_edc5c537b678
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc36303afd:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_6 as unit_edc5c537b678
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc36303afd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_edc5c537b678.fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19(state)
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
