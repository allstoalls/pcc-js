# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d = False
def fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d(state, local_t2p_l15011_5b8e4e3bcd_0, local_t2p_l15012_f1f1c400f8_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d, unit_51fda80c043a, unit_6b6e53409227, unit_978244ecfe9e, unit_a625ee96df3c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_e as unit_a625ee96df3c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d = True
    with state._heap.frame(state, (local_t2p_l15011_5b8e4e3bcd_0, local_t2p_l15012_f1f1c400f8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l15012_f1f1c400f8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l15013_dd2944b0df_6 = value_6
                _roots.scopes[-1].append(local_t2p_l15013_dd2944b0df_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l15012_f1f1c400f8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l15014_1379e6ce91_11 = value_11
                _roots.scopes[-1].append(local_t2p_l15014_1379e6ce91_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l15013_dd2944b0df_6
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: Intl.Segmenter locales need their original canonicalization")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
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
            try:
                local_t2p_l15015_eb36e1719b_17 = "grapheme"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l15014_1379e6ce91_11
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 != 0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l15014_1379e6ce91_11
                        value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                        value_24 = value_23 != 7
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                value_25 = _Cell("invalid_argument")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
                                _stmt_stack[-1].append(value_26)
                                _roots.operands[0].append(value_26)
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
                        value_27 = local_t2p_l15014_1379e6ce91_11
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("localeMatcher")
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Cell("lookup")
                                value_32 = _Cell("best fit")
                                value_33 = _Vector([value_31, value_32], 2)
                                local_t2p_l15016_b426858938_33 = _roots.bind(_Cell(value_33))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = _roots.keep(local_t2p_l15016_b426858938_33)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("best fit")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a625ee96df3c.fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, value_29, value_30, value_37, value_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l15014_1379e6ce91_11
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("granularity")
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = _Cell("grapheme")
                                value_45 = _Cell("word")
                                value_46 = _Cell("sentence")
                                value_47 = _Vector([value_44, value_45, value_46], 3)
                                local_t2p_l15017_e02651e933_47 = _roots.bind(_Cell(value_47))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = _roots.keep(local_t2p_l15017_e02651e933_47)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("grapheme")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a625ee96df3c.fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, value_42, value_43, value_51, value_52)
                        local_t2p_l15015_eb36e1719b_17 = value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l15015_eb36e1719b_17
                value_55 = value_54 != "grapheme"
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l15015_eb36e1719b_17
                        value_57 = "t2p: Intl.Segmenter granularity " + value_56
                        value_58 = value_57 + " needs its original break rules"
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l15011_5b8e4e3bcd_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                value_63 = value_62 == 7
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l15011_5b8e4e3bcd_0.get()
                        _stmt_stack[-1].append(value_65)
                        if value_65.tag != 7:
                            raise PortableFault(1, None)
                        value_66 = value_65._read(0)
                        _stmt_stack[-1].append(value_66)
                        if not isinstance(value_64, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_64.check(state._heap, value_66, 1, "t2p: invalid weak-table handle")
                        value_64.set_entry(value_66, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l15011_5b8e4e3bcd_0.get()
                value_68 = _storage._copy_722c8d56560652(value_67, False)
                _roots.operands[0].append(value_68)
                return value_68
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

def fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 2.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 8.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 16.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_4dc709d31c = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_4dc709d31c(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_4dc709d31c"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_4dc709d31c, unit_6475e25e20c4
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_4dc709d31c:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_b as unit_6475e25e20c4
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_4dc709d31c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6475e25e20c4.fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_97c7fabfff = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_97c7fabfff(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_97c7fabfff"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_97c7fabfff, unit_2010d631dacc
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_97c7fabfff:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_1 as unit_2010d631dacc
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_97c7fabfff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_2010d631dacc.fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41(state)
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
