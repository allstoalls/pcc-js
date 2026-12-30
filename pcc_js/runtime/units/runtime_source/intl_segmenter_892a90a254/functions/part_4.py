# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08 = False
def fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08(state, local_t2p_l14987_0241e9fbcf_0, local_t2p_l14988_f3df5dd5c9_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08, unit_0a5f894a2e6c, unit_4fd25891786a, unit_51fda80c043a, unit_6b6e53409227, unit_af00f3403b14, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_8 as unit_0a5f894a2e6c
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_2 as unit_4fd25891786a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_c as unit_af00f3403b14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08 = True
    with state._heap.frame(state, (local_t2p_l14987_0241e9fbcf_0, local_t2p_l14988_f3df5dd5c9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14987_0241e9fbcf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l14987_0241e9fbcf_0.get()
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
                        value_12 = _Cell("%Segments.prototype%.containing")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l14987_0241e9fbcf_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_4fd25891786a.fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l14987_0241e9fbcf_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.get()
                _stmt_stack[-1].append(value_20)
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                value_21 = _roots.keep(value_17.entries.get(id(value_19)))
                if value_21 is None:
                    value_22 = value_20
                else:
                    value_22 = value_21[1]
                value_23 = _roots.keep(value_22)
                local_t2p_l14989_fafab6a50b_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14989_fafab6a50b_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l14988_f3df5dd5c9_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_29)
                local_t2p_l14990_acab0ca7be_30 = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l14990_acab0ca7be_30
                value_33 = value_32 < 0.0
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l14990_acab0ca7be_30
                    value_36 = local_t2p_l14989_fafab6a50b_23
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = len(value_39.cells)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    value_42 = float(value_41)
                    value_43 = value_35 >= value_42
                    value_34 = value_43
                if value_34:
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
            try:
                local_t2p_l14991_d901e497eb_44 = 0.0
            finally:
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
                            value_46 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_46:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l14989_fafab6a50b_23
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l14991_d901e497eb_44
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_0a5f894a2e6c.fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, value_50, value_52)
                                local_t2p_l14992_9bd4b7b7cf_53 = value_53
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l14990_acab0ca7be_30
                                value_56 = local_t2p_l14992_9bd4b7b7cf_53
                                value_57 = value_55 < value_56
                                if value_57:
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l14989_fafab6a50b_23
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l14991_d901e497eb_44
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l14992_9bd4b7b7cf_53
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_af00f3403b14.fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, value_59, value_61, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        _roots.operands[0].append(value_64)
                                        return value_64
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
                                value_65 = local_t2p_l14992_9bd4b7b7cf_53
                                local_t2p_l14991_d901e497eb_44 = value_65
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
                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28 = False
def fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28"
    global _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28, unit_0a6bd290a948, unit_1f19c0fbe97a, unit_2010d631dacc, unit_232313f05355, unit_26e96d36a567, unit_6b6e53409227, unit_7b3fe7ddb961, unit_88de740a6397, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bff6aad3f74b, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_edc5c537b678, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28:
        from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_9 as unit_1f19c0fbe97a
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_1 as unit_2010d631dacc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_3 as unit_26e96d36a567
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_f as unit_88de740a6397
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_5 as unit_bff6aad3f74b
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_6 as unit_edc5c537b678
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.get()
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
                value_6 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("containing")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("containing")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_7, value_8, value_15, value_16, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("iterator")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(0.0)
                _stmt_stack[-1].append(value_26)
                def value_27():
                    def invoke(argument0, argument1):
                        return unit_1f19c0fbe97a.fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_27()
                    return _Function(unit_1f19c0fbe97a.fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a, invoke, clone, state._function_code(unit_1f19c0fbe97a.fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a), (state, ))
                value_28 = _roots.keep(value_27())
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_25, value_26, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_21, value_24, value_31, value_32, value_33, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("next")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("next")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke(argument0, argument1):
                        return unit_88de740a6397.fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_41()
                    return _Function(unit_88de740a6397.fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856, invoke, clone, state._function_code(unit_88de740a6397.fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_37, value_38, value_45, value_46, value_47, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = "Segmenter String Iterator"
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                _stmt_stack[-1].append(value_56)
                state._heap.poll()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_51, value_54, value_57, value_58, value_59, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = _Cell("Segmenter")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(0.0)
                _stmt_stack[-1].append(value_63)
                def value_64():
                    def invoke(argument0, argument1):
                        return unit_26e96d36a567.fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_64()
                    return _Function(unit_26e96d36a567.fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15, invoke, clone, state._function_code(unit_26e96d36a567.fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15), (state, ))
                value_65 = _roots.keep(value_64())
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67():
                    def invoke(argument0, argument1):
                        return unit_edc5c537b678.fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_67()
                    return _Function(unit_edc5c537b678.fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d, invoke, clone, state._function_code(unit_edc5c537b678.fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d), (state, ))
                value_68 = _roots.keep(value_67())
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_62, value_63, value_66, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l15030_977d684b77_70 = value_70
                _roots.scopes[-1].append(local_t2p_l15030_977d684b77_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_72)
                value_73 = value_72
                _stmt_stack[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_73,))
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_75, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l15031_40fac5cd7f_78 = value_78
                _roots.scopes[-1].append(local_t2p_l15031_40fac5cd7f_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l15031_40fac5cd7f_78
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("constructor")
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l15030_977d684b77_70
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(False)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(True)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_81, value_82, value_85, value_86, value_87, value_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l15031_40fac5cd7f_78
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("resolvedOptions")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("Intl.Segmenter.prototype.resolvedOptions")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_bff6aad3f74b.fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_91, value_92, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l15031_40fac5cd7f_78
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("segment")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("segment")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(1.0)
                _stmt_stack[-1].append(value_99)
                def value_100():
                    def invoke(argument0, argument1):
                        return unit_2010d631dacc.fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_100()
                    return _Function(unit_2010d631dacc.fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37, invoke, clone, state._function_code(unit_2010d631dacc.fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37), (state, ))
                value_101 = _roots.keep(value_100())
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_98, value_99, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(False)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_96, value_97, value_104, value_105, value_106, value_107)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l15031_40fac5cd7f_78
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_111)
                value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = "Intl.Segmenter"
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                _stmt_stack[-1].append(value_115)
                state._heap.poll()
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(False)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(True)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_110, value_113, value_116, value_117, value_118, value_119)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_121 = local_t2p_l15030_977d684b77_70
                value_122 = _storage._read_tag_722c8d56560652(value_121, _roots.operands[-1])
                value_123 = value_122 == 7
                if value_123:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l15030_977d684b77_70
                        if value_124.tag != 7:
                            raise PortableFault(1, None)
                        value_125 = value_124._read(0)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell("prototype")
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l15031_40fac5cd7f_78
                        value_129 = value_128
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(False)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(False)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(False)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_126, value_127, value_131, value_132, value_133, value_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l15030_977d684b77_70
                        if value_136.tag != 7:
                            raise PortableFault(1, None)
                        value_137 = value_136._read(0)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("supportedLocalesOf")
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("Intl.Segmenter.supportedLocalesOf")
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_bff6aad3f74b.fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_138, value_139, value_140)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_142)
                local_t2p_l15032_c08db45d7c_142 = _roots.bind(_Cell(value_142))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = local_t2p_l15032_c08db45d7c_142.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _storage._read_tag_722c8d56560652(value_144, _roots.operands[-1])
                value_146 = value_145 == 7
                if value_146:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_147 = local_t2p_l15032_c08db45d7c_142.get()
                            _stmt_stack[-1].append(value_147)
                            if value_147.tag != 7:
                                raise PortableFault(1, None)
                            value_148 = value_147._read(0)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell("getCanonicalLocales")
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell("Intl.getCanonicalLocales")
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_bff6aad3f74b.fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_149, value_150, value_151)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_153 = local_t2p_l15032_c08db45d7c_142.get()
                            _stmt_stack[-1].append(value_153)
                            if value_153.tag != 7:
                                raise PortableFault(1, None)
                            value_154 = value_153._read(0)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell("supportedValuesOf")
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell("Intl.supportedValuesOf")
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_bff6aad3f74b.fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_155, value_156, value_157)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l15032_c08db45d7c_142.get()
                            _stmt_stack[-1].append(value_159)
                            if value_159.tag != 7:
                                raise PortableFault(1, None)
                            value_160 = value_159._read(0)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell("DateTimeFormat")
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57(state)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(False)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(True)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(True)
                            _stmt_stack[-1].append(value_167)
                            value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_161, value_162, value_164, value_165, value_166, value_167)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_169 = [_Cell(item) for item in ("NumberFormat", "Collator", "PluralRules", "RelativeTimeFormat", "ListFormat", "Locale", "DisplayNames",)]
                                    value_170 = _Vector(value_169, 7)
                                    local_t2p_l15033_57b457a82c_170 = _roots.bind(_Cell(value_170))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_172 = _roots.keep(local_t2p_l15033_57b457a82c_170)
                                value_173 = value_172
                            local_t2p_l15034_8256bd4750_173 = _roots.bind(_Cell(value_173))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                local_t2p_l15035_02ee97a991_174 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_176 = local_t2p_l15035_02ee97a991_174
                                        value_177 = local_t2p_l15034_8256bd4750_173.get()
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        value_179 = len(value_178.cells)
                                        value_180 = int(value_179) & ((1 << 64) - 1)
                                        value_181 = float(value_180)
                                        value_182 = value_176 < value_181
                                        value_183 = value_182
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_183:
                                        break
                                    try:
                                        def value_184():
                                            nonlocal local_t2p_l15035_02ee97a991_174
                                            with _roots.heap.statement_context:
                                                value_185 = local_t2p_l15032_c08db45d7c_142.get()
                                                _stmt_stack[-1].append(value_185)
                                                if value_185.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_186 = value_185._read(0)
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = _Cell(value_186)
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = local_t2p_l15034_8256bd4750_173.get()
                                                _stmt_stack[-1].append(value_188)
                                                if value_188 is None:
                                                    raise PortableFault(1, None)
                                                value_189 = value_188.get()
                                                _stmt_stack[-1].append(value_189)
                                                value_190 = local_t2p_l15035_02ee97a991_174
                                                value_191 = value_190
                                                if math.isnan(value_191):
                                                    value_191 = 0
                                                elif math.isinf(value_191):
                                                    value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                                else:
                                                    value_191 = int(value_191)
                                                value_192 = int(value_191) & ((1 << 64) - 1)
                                                if value_192 < 0 or value_192 >= len(value_189.cells):
                                                    raise PortableFault(1, None)
                                                value_193 = value_189.cells[value_192].get()
                                                value_194 = _Cell(value_193)
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = local_t2p_l15034_8256bd4750_173.get()
                                                _stmt_stack[-1].append(value_195)
                                                if value_195 is None:
                                                    raise PortableFault(1, None)
                                                value_196 = value_195.get()
                                                _stmt_stack[-1].append(value_196)
                                                value_197 = local_t2p_l15035_02ee97a991_174
                                                value_198 = value_197
                                                if math.isnan(value_198):
                                                    value_198 = 0
                                                elif math.isinf(value_198):
                                                    value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                                else:
                                                    value_198 = int(value_198)
                                                value_199 = int(value_198) & ((1 << 64) - 1)
                                                if value_199 < 0 or value_199 >= len(value_196.cells):
                                                    raise PortableFault(1, None)
                                                value_200 = value_196.cells[value_199].get()
                                                value_201 = "Intl." + value_200
                                                value_202 = _Cell(value_201)
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = unit_bff6aad3f74b.fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_187, value_194, value_202)
                                        value_184()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_204():
                                            nonlocal local_t2p_l15035_02ee97a991_174
                                            try:
                                                value_205 = local_t2p_l15035_02ee97a991_174
                                                value_206 = value_205 + 1.0
                                                local_t2p_l15035_02ee97a991_174 = value_206
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_204()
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
                            value_207 = local_t2p_l15032_c08db45d7c_142.get()
                            _stmt_stack[-1].append(value_207)
                            if value_207.tag != 7:
                                raise PortableFault(1, None)
                            value_208 = value_207._read(0)
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell("Segmenter")
                            _stmt_stack[-1].append(value_210)
                            value_211 = local_t2p_l15030_977d684b77_70
                            value_212 = _storage._copy_722c8d56560652(value_211, False)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(False)
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(True)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(True)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_209, value_210, value_213, value_214, value_215, value_216)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_218 = local_t2p_l15032_c08db45d7c_142.get()
                            _stmt_stack[-1].append(value_218)
                            if value_218.tag != 7:
                                raise PortableFault(1, None)
                            value_219 = value_218._read(0)
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell("DurationFormat")
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c(state)
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = _Cell(False)
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(True)
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(True)
                            _stmt_stack[-1].append(value_226)
                            value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_220, value_221, value_223, value_224, value_225, value_226)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_228 = local_t2p_l15032_c08db45d7c_142.get()
                            _stmt_stack[-1].append(value_228)
                            if value_228.tag != 7:
                                raise PortableFault(1, None)
                            value_229 = value_228._read(0)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_231)
                            value_232 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = "Intl"
                            value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
                            _stmt_stack[-1].append(value_235)
                            state._heap.poll()
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(False)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(False)
                            _stmt_stack[-1].append(value_238)
                            value_239 = _Cell(True)
                            _stmt_stack[-1].append(value_239)
                            value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_230, value_233, value_236, value_237, value_238, value_239)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_241 = local_t2p_l15032_c08db45d7c_142.get()
                value_242 = _storage._copy_722c8d56560652(value_241, False)
                state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.value = _storage._store_722c8d56560652(state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.value, value_242)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_243 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.get()
                value_244 = _storage._copy_722c8d56560652(value_243, False)
                _roots.operands[0].append(value_244)
                return value_244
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_fef8c31e07 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_fef8c31e07(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_fef8c31e07"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_fef8c31e07, unit_88de740a6397
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_fef8c31e07:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_f as unit_88de740a6397
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_fef8c31e07 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_88de740a6397.fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d(state)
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
