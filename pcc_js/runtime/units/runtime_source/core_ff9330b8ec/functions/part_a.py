# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _descriptor_index
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc(state, local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1):
    "Generated function: fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc"
    with state._heap.frame(state, (local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l877_419d30831f_1.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l878_8a378dbd45_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l878_8a378dbd45_6)
                    value_9 = value_8
                local_t2p_l879_00509f165a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l879_00509f165a_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l879_00509f165a_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l880_52670afae0_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l880_52670afae0_15
                local_t2p_l881_b4a7eb71be_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_19 = local_t2p_l880_52670afae0_15
                    value_20 = value_19 - 1.0
                    local_t2p_l882_9d551eadc5_20 = value_20
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l882_9d551eadc5_20
                            value_23 = value_22 >= 0.0
                            value_24 = value_23
                            if value_23:
                                value_25 = local_t2p_l882_9d551eadc5_20
                                value_26 = local_t2p_l880_52670afae0_15
                                value_27 = value_26 - 4.0
                                value_28 = value_25 >= value_27
                                value_24 = value_28
                            value_29 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l881_b4a7eb71be_17
                                value_31 = value_30 * 31.0
                                value_32 = local_t2p_l879_00509f165a_9
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                value_34 = local_t2p_l882_9d551eadc5_20
                                value_35 = value_34
                                if math.isnan(value_35):
                                    value_35 = 0
                                elif math.isinf(value_35):
                                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                else:
                                    value_35 = int(value_35)
                                value_36 = int(value_35) & ((1 << 64) - 1)
                                if value_36 < 0 or value_36 >= len(value_33.cells):
                                    raise PortableFault(1, None)
                                value_37 = value_33.cells[value_36].get()
                                value_38 = value_31 + value_37
                                local_t2p_l881_b4a7eb71be_17 = value_38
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
                                value_39 = local_t2p_l882_9d551eadc5_20
                                value_40 = value_39 - 1.0
                                local_t2p_l882_9d551eadc5_20 = value_40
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
                value_41 = local_t2p_l876_47a0f54ff9_0.get()
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = local_t2p_l881_b4a7eb71be_17
                value_46 = local_t2p_l876_47a0f54ff9_0.get()
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                if value_52 == 0.0:
                    value_53 = float('nan')
                else:
                    try:
                        value_53 = math.fmod(value_45, value_52)
                    except ValueError:
                        value_53 = float('nan')
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_44.cells):
                    raise PortableFault(1, None)
                value_56 = value_44.cells[value_55].get()
                _roots.operands[0].append(value_56)
                return value_56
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

_linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3 = False
def fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3(state, local_t2p_l904_e7b9d7ae21_0, local_t2p_l905_9650a0a178_1, local_t2p_l906_90092b2cc7_2):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3"
    global _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_2bc1a158a3 = True
    with state._heap.frame(state, (local_t2p_l904_e7b9d7ae21_0, local_t2p_l905_9650a0a178_1, local_t2p_l906_90092b2cc7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l904_e7b9d7ae21_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l904_e7b9d7ae21_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_722c8d56560652(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_10)
                    value_12 = not (value_11)
                    value_7 = value_12
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: native callable property boundary needs a function")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l904_e7b9d7ae21_0.get()
                    if value_17.tag != 7:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_16 = value_19
                except PortableFault as value_20:
                    value_15 = value_20
                    value_16 = None
                value_21 = local_t2p_l905_9650a0a178_1.get()
                if value_15 is not None:
                    raise value_15
                value_16._cell(11).value = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l904_e7b9d7ae21_0.get()
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_23 = value_26
                except PortableFault as value_27:
                    value_22 = value_27
                    value_23 = None
                value_28 = local_t2p_l906_90092b2cc7_2.get()
                if value_22 is not None:
                    raise value_22
                value_23._cell(12).value = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = local_t2p_l904_e7b9d7ae21_0.get()
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64 = False
def fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1):
    "Generated function: fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64"
    global _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64 = True
    with state._heap.frame(state, (local_t2p_l914_cc39e8f058_0, local_t2p_l915_8f4ac80bf9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l914_cc39e8f058_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: symbol property inventory needs an object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                value_8 = local_t2p_l914_cc39e8f058_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[13].get() if value_10._addressed & (1 << 13) else value_10._fields[13])
                local_t2p_l916_39a91f0ae6_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l914_cc39e8f058_0.get()
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                value_17 = _storage._copy_bd2038ed2e069f(value_16, False)
                local_t2p_l917_2f1829726b_17 = value_17
                _roots.scopes[-1].append(local_t2p_l917_2f1829726b_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l917_2f1829726b_17
                value_20 = _storage._read_tag_bd2038ed2e069f(value_19, _roots.operands[-1])
                value_21 = value_20 == 32
                if value_21:
                    try:
                        value_22 = local_t2p_l917_2f1829726b_17
                        if value_22.tag != 32:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(5)
                        local_t2p_l916_39a91f0ae6_11.value = value_23
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l914_cc39e8f058_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[11].get() if value_26._addressed & (1 << 11) else value_26._fields[11])
                        value_28 = value_27 == ""
                        if value_28:
                            _stmt_stack.append([])
                            try:
                                value_29 = _Cell("t2p: symbol property inventory needs an explicit native boundary")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_29)
                                _stmt_stack[-1].append(value_30)
                                _roots.operands[0].append(value_30)
                                return value_30
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l918_0317907e44_30 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l918_0317907e44_30
                            value_33 = local_t2p_l915_8f4ac80bf9_1.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = len(value_34.cells)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            value_37 = float(value_36)
                            value_38 = value_32 < value_37
                            value_39 = value_38
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_39:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_40 = local_t2p_l915_8f4ac80bf9_1.get()
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = local_t2p_l918_0317907e44_30
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_41.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_41.cells[value_44].get()
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    local_t2p_l919_656cf0cafa_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l919_656cf0cafa_46.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                                    value_50 = value_49 != 6
                                    if value_50:
                                        def value_51():
                                            nonlocal local_t2p_l918_0317907e44_30
                                            _stmt_stack.append([])
                                            try:
                                                value_52 = _Cell("t2p: native symbol inventory needs Symbol identities")
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
                                                _stmt_stack[-1].append(value_53)
                                                _roots.operands[0].append(value_53)
                                                return (value_53,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_51()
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
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l916_39a91f0ae6_11.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l919_656cf0cafa_46.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _storage._copy_722c8d56560652(value_56, False)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_73e301235121.fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, value_55, value_58)
                                    value_60 = not (value_59)
                                    if value_60:
                                        def value_61():
                                            nonlocal local_t2p_l918_0317907e44_30
                                            with _roots.heap.statement_context:
                                                value_62 = local_t2p_l916_39a91f0ae6_11.get()
                                                _stmt_stack[-1].append(value_62)
                                                if value_62 is None:
                                                    raise PortableFault(1, None)
                                                value_63 = value_62.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = local_t2p_l919_656cf0cafa_46.get()
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _storage._copy_722c8d56560652(value_64, False)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = value_63.capacity
                                                try:
                                                    value_63.cells.append(_Cell(value_65))
                                                    value_67 = len(value_63.cells)
                                                    value_63.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                                                    if value_63.capacity != value_66:
                                                        value_63.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_61()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_68 = local_t2p_l918_0317907e44_30
                                value_69 = value_68 + 1.0
                                local_t2p_l918_0317907e44_30 = value_69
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
                value_70 = local_t2p_l914_cc39e8f058_0.get()
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _roots.operands[0].append(value_71)
                return value_71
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

_linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70 = False
def fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70"
    global _linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70 = True
    with state._heap.frame(state, (local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.find_slot(local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l960_822107ecc4_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_bd2038ed2e069f(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l960_822107ecc4_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[11].get() if value_10._addressed & (1 << 11) else value_10._fields[11])
                    value_12 = value_11 == ""
                    value_8 = value_12
                value_13 = value_8
                if value_8:
                    value_14 = local_t2p_l961_2d46d8b4ae_1.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                    value_16 = value_15 == 4
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l961_2d46d8b4ae_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                        value_20 = value_19 == 6
                        value_17 = value_20
                    value_13 = value_17
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l960_822107ecc4_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l961_2d46d8b4ae_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110(state, value_22, value_25)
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
            try:
                value_27 = local_t2p_l960_822107ecc4_0.get()
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = (value_28._fields[6].get() if value_28._addressed & (1 << 6) else value_28._fields[6])
                value_30 = _storage._copy_bd2038ed2e069f(value_29, False)
                local_t2p_l962_0bd80b9ec5_30 = _roots.bind(_Cell(value_30))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l962_0bd80b9ec5_30.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._read_tag_bd2038ed2e069f(value_32, _roots.operands[-1])
                value_34 = value_33 == 16
                if value_34:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l962_0bd80b9ec5_30.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35.tag != 16:
                                raise PortableFault(1, None)
                            value_36 = value_35._read(0)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l961_2d46d8b4ae_1.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_39 = value_36.invoke(value_38)
                            _stmt_stack[-1].append(value_39)
                            local_t2p_l963_56f6105e34_39 = value_39
                            _roots.scopes[-1].append(local_t2p_l963_56f6105e34_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l963_56f6105e34_39
                            value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                            value_43 = value_42 == 0
                            if value_43:
                                _stmt_stack.append([])
                                try:
                                    value_44 = None
                                    try:
                                        value_46 = local_t2p_l960_822107ecc4_0.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_49 = _Vector([], 0)
                                            local_t2p_l964_7a71a6f838_49 = _roots.bind(_Cell(value_49))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_51 = _roots.keep(local_t2p_l964_7a71a6f838_49)
                                        value_52 = value_51
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(3).value = value_52
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_53 = -(1.0)
                                    return value_53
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
                            value_54 = state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l960_822107ecc4_0.get()
                            _stmt_stack[-1].append(value_55)
                            if not isinstance(value_54, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_54.check(state._heap, value_55, 1, "t2p: invalid weak-table handle")
                            value_56 = _roots.keep(value_54.entries.get(id(value_55)))
                            if value_56 is None:
                                value_57 = False
                            else:
                                value_57 = value_56[1]
                            value_58 = _roots.keep(value_57)
                            local_t2p_l965_1be1a4cd78_58 = value_58
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l965_1be1a4cd78_58
                            value_61 = not (value_60)
                            value_62 = value_61
                            if not value_61:
                                value_63 = local_t2p_l961_2d46d8b4ae_1.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _storage._read_tag_722c8d56560652(value_63, _roots.operands[-1])
                                value_65 = value_64 == 4
                                value_66 = value_65
                                if value_65:
                                    value_67 = local_t2p_l961_2d46d8b4ae_1.get()
                                    _stmt_stack[-1].append(value_67)
                                    if value_67.tag != 4:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_69)
                                    value_71 = value_70 >= 0.0
                                    value_66 = value_71
                                value_62 = value_66
                            local_t2p_l966_8e3c83d514_71 = value_62
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_73 = local_t2p_l961_2d46d8b4ae_1.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _storage._copy_722c8d56560652(value_73, False)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l963_56f6105e34_39
                                    value_76 = _storage._copy_722c8d56560652(value_75, False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_77)
                                    state._heap.poll()
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_78)
                                    state._heap.poll()
                                    value_79 = local_t2p_l966_8e3c83d514_71
                                    value_80 = local_t2p_l965_1be1a4cd78_58
                                    value_81 = not (value_80)
                                    value_82 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_74, value_76, value_77, value_78, False, value_79, value_81, True, ""))
                                    local_t2p_l967_d5ebaad8cd_82 = _roots.bind(_Cell(value_82))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_84 = _roots.keep(local_t2p_l967_d5ebaad8cd_82)
                                value_85 = value_84
                            local_t2p_l968_65a52202e9_85 = value_85
                            _roots.scopes[-1].append(local_t2p_l968_65a52202e9_85)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_87 = None
                            try:
                                value_89 = local_t2p_l960_822107ecc4_0.get()
                                _stmt_stack[-1].append(value_89)
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_88 = value_90
                            except PortableFault as value_91:
                                value_87 = value_91
                                value_88 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = local_t2p_l968_65a52202e9_85
                                    value_93 = _Cell(value_92)
                                    value_94 = _Vector([value_93], 1)
                                    local_t2p_l969_1e297a988f_94 = _roots.bind(_Cell(value_94))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l969_1e297a988f_94)
                                value_97 = value_96
                            if value_87 is not None:
                                raise value_87
                            value_88._cell(3).value = value_97
                        except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l961_2d46d8b4ae_1.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _storage._read_tag_722c8d56560652(value_98, _roots.operands[-1])
                value_100 = value_99 != 4
                value_101 = value_100
                if value_100:
                    value_102 = local_t2p_l961_2d46d8b4ae_1.get()
                    _stmt_stack[-1].append(value_102)
                    value_103 = _storage._read_tag_722c8d56560652(value_102, _roots.operands[-1])
                    value_104 = value_103 != 6
                    value_101 = value_104
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_105 = _Cell("t2p: property key must be String or Symbol")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_105)
                        _stmt_stack[-1].append(value_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_107 = -(1.0)
                        return value_107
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
                value_108 = local_t2p_l960_822107ecc4_0.get()
                _stmt_stack[-1].append(value_108)
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _stmt_stack[-1].append(value_109)
                value_110 = (value_109._fields[11].get() if value_109._addressed & (1 << 11) else value_109._fields[11])
                value_111 = value_110 != ""
                if value_111:
                    with _roots.heap.statement_context:
                        value_112 = local_t2p_l961_2d46d8b4ae_1.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _storage._read_tag_722c8d56560652(value_112, _roots.operands[-1])
                        value_114 = value_113 == 6
                        if value_114:
                            _stmt_stack.append([])
                            try:
                                value_115 = local_t2p_l960_822107ecc4_0.get()
                                _stmt_stack[-1].append(value_115)
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = (value_116._fields[13].get() if value_116._addressed & (1 << 13) else value_116._fields[13])
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l961_2d46d8b4ae_1.get()
                                _stmt_stack[-1].append(value_119)
                                value_120 = _storage._copy_722c8d56560652(value_119, False)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_73e301235121.fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, value_118, value_121)
                                value_123 = not (value_122)
                                if value_123:
                                    _stmt_stack.append([])
                                    try:
                                        value_124 = local_t2p_l960_822107ecc4_0.get()
                                        _stmt_stack[-1].append(value_124)
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = (value_125._fields[11].get() if value_125._addressed & (1 << 11) else value_125._fields[11])
                                        value_127 = value_126 + " symbol properties are not translated yet"
                                        value_128 = "t2p: " + value_127
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_129)
                                        _stmt_stack[-1].append(value_130)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_131 = -(1.0)
                                        return value_131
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l970_28eefd140d_131 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_133 = local_t2p_l970_28eefd140d_131
                                            value_134 = local_t2p_l960_822107ecc4_0.get()
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            value_136 = (value_135._fields[12].get() if value_135._addressed & (1 << 12) else value_135._fields[12])
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            value_138 = len(value_137.cells)
                                            value_139 = int(value_138) & ((1 << 64) - 1)
                                            value_140 = float(value_139)
                                            value_141 = value_133 < value_140
                                            value_142 = value_141
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_142:
                                            break
                                        try:
                                            def value_143():
                                                nonlocal local_t2p_l970_28eefd140d_131
                                                with _roots.heap.statement_context:
                                                    value_144 = local_t2p_l960_822107ecc4_0.get()
                                                    _stmt_stack[-1].append(value_144)
                                                    if value_144 is None:
                                                        raise PortableFault(1, None)
                                                    value_145 = value_144.get()
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = (value_145._fields[12].get() if value_145._addressed & (1 << 12) else value_145._fields[12])
                                                    _stmt_stack[-1].append(value_146)
                                                    if value_146 is None:
                                                        raise PortableFault(1, None)
                                                    value_147 = value_146.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = local_t2p_l970_28eefd140d_131
                                                    value_149 = value_148
                                                    if math.isnan(value_149):
                                                        value_149 = 0
                                                    elif math.isinf(value_149):
                                                        value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                                    else:
                                                        value_149 = int(value_149)
                                                    value_150 = int(value_149) & ((1 << 64) - 1)
                                                    if value_150 < 0 or value_150 >= len(value_147.cells):
                                                        raise PortableFault(1, None)
                                                    value_151 = value_147.cells[value_150].get()
                                                    value_152 = local_t2p_l961_2d46d8b4ae_1.get()
                                                    _stmt_stack[-1].append(value_152)
                                                    if value_152.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_153 = value_152._read(0)
                                                    value_154 = value_151 == value_153
                                                    if value_154:
                                                        with _roots.heap.statement_context:
                                                            value_155 = local_t2p_l960_822107ecc4_0.get()
                                                            _stmt_stack[-1].append(value_155)
                                                            if value_155 is None:
                                                                raise PortableFault(1, None)
                                                            value_156 = value_155.get()
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = (value_156._fields[11].get() if value_156._addressed & (1 << 11) else value_156._fields[11])
                                                            value_158 = "t2p: " + value_157
                                                            value_159 = local_t2p_l961_2d46d8b4ae_1.get()
                                                            _stmt_stack[-1].append(value_159)
                                                            if value_159.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_160 = value_159._read(0)
                                                            value_161 = value_160 + " is not translated yet"
                                                            value_162 = "." + value_161
                                                            value_163 = value_158 + value_162
                                                            value_164 = _Cell(value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                        with _roots.heap.statement_context:
                                                            value_166 = -(1.0)
                                                            return (value_166,)
                                                    else:
                                                        pass
                                            _forwarded = value_143()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_167():
                                                nonlocal local_t2p_l970_28eefd140d_131
                                                try:
                                                    value_168 = local_t2p_l970_28eefd140d_131
                                                    value_169 = value_168 + 1.0
                                                    local_t2p_l970_28eefd140d_131 = value_169
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_167()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l962_0bd80b9ec5_30.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _storage._read_tag_bd2038ed2e069f(value_170, _roots.operands[-1])
                value_172 = value_171 == 32
                if value_172:
                    with _roots.heap.statement_context:
                        value_173 = local_t2p_l961_2d46d8b4ae_1.get()
                        _stmt_stack[-1].append(value_173)
                        value_174 = _storage._read_tag_722c8d56560652(value_173, _roots.operands[-1])
                        value_175 = value_174 == 6
                        if value_175:
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l962_0bd80b9ec5_30.get()
                                _stmt_stack[-1].append(value_176)
                                if value_176.tag != 32:
                                    raise PortableFault(1, None)
                                value_177 = value_176._read(5)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = local_t2p_l961_2d46d8b4ae_1.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _storage._copy_722c8d56560652(value_179, False)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_73e301235121.fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, value_178, value_181)
                                value_183 = not (value_182)
                                if value_183:
                                    _stmt_stack.append([])
                                    try:
                                        value_184 = local_t2p_l962_0bd80b9ec5_30.get()
                                        _stmt_stack[-1].append(value_184)
                                        if value_184.tag != 32:
                                            raise PortableFault(1, None)
                                        value_185 = value_184._read(0)
                                        value_186 = value_185 + " symbol properties are not translated yet"
                                        value_187 = "t2p: " + value_186
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_188)
                                        _stmt_stack[-1].append(value_189)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_190 = -(1.0)
                                        return value_190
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
                            try:
                                value_191 = local_t2p_l962_0bd80b9ec5_30.get()
                                if value_191.tag != 32:
                                    raise PortableFault(1, None)
                                value_192 = value_191._read(3)
                                local_t2p_l971_7d5ffef7e2_192 = value_192
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l972_aad8dd7193_193 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_195 = local_t2p_l972_aad8dd7193_193
                                            value_196 = local_t2p_l962_0bd80b9ec5_30.get()
                                            if value_196.tag != 32:
                                                raise PortableFault(1, None)
                                            value_197 = value_196._read(1)
                                            if value_197 is None:
                                                raise PortableFault(1, None)
                                            value_198 = value_197.get()
                                            value_199 = len(value_198.cells)
                                            value_200 = int(value_199) & ((1 << 64) - 1)
                                            value_201 = float(value_200)
                                            value_202 = value_195 < value_201
                                            value_203 = value_202
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_203:
                                            break
                                        try:
                                            def value_204():
                                                nonlocal local_t2p_l971_7d5ffef7e2_192, local_t2p_l972_aad8dd7193_193
                                                with _roots.heap.statement_context:
                                                    value_205 = local_t2p_l962_0bd80b9ec5_30.get()
                                                    _stmt_stack[-1].append(value_205)
                                                    if value_205.tag != 32:
                                                        raise PortableFault(1, None)
                                                    value_206 = value_205._read(1)
                                                    _stmt_stack[-1].append(value_206)
                                                    if value_206 is None:
                                                        raise PortableFault(1, None)
                                                    value_207 = value_206.get()
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = local_t2p_l972_aad8dd7193_193
                                                    value_209 = value_208
                                                    if math.isnan(value_209):
                                                        value_209 = 0
                                                    elif math.isinf(value_209):
                                                        value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                                    else:
                                                        value_209 = int(value_209)
                                                    value_210 = int(value_209) & ((1 << 64) - 1)
                                                    if value_210 < 0 or value_210 >= len(value_207.cells):
                                                        raise PortableFault(1, None)
                                                    value_211 = value_207.cells[value_210].get()
                                                    value_212 = local_t2p_l961_2d46d8b4ae_1.get()
                                                    _stmt_stack[-1].append(value_212)
                                                    if value_212.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_213 = value_212._read(0)
                                                    value_214 = value_211 == value_213
                                                    if value_214:
                                                        try:
                                                            local_t2p_l971_7d5ffef7e2_192 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_204()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_215():
                                                nonlocal local_t2p_l971_7d5ffef7e2_192, local_t2p_l972_aad8dd7193_193
                                                try:
                                                    value_216 = local_t2p_l972_aad8dd7193_193
                                                    value_217 = value_216 + 1.0
                                                    local_t2p_l972_aad8dd7193_193 = value_217
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_215()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l973_88efa1536a_217 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_219 = local_t2p_l973_88efa1536a_217
                                            value_220 = local_t2p_l962_0bd80b9ec5_30.get()
                                            if value_220.tag != 32:
                                                raise PortableFault(1, None)
                                            value_221 = value_220._read(4)
                                            if value_221 is None:
                                                raise PortableFault(1, None)
                                            value_222 = value_221.get()
                                            value_223 = len(value_222.cells)
                                            value_224 = int(value_223) & ((1 << 64) - 1)
                                            value_225 = float(value_224)
                                            value_226 = value_219 < value_225
                                            value_227 = value_226
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_227:
                                            break
                                        try:
                                            def value_228():
                                                nonlocal local_t2p_l971_7d5ffef7e2_192, local_t2p_l973_88efa1536a_217
                                                with _roots.heap.statement_context:
                                                    value_229 = local_t2p_l962_0bd80b9ec5_30.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    if value_229.tag != 32:
                                                        raise PortableFault(1, None)
                                                    value_230 = value_229._read(4)
                                                    _stmt_stack[-1].append(value_230)
                                                    if value_230 is None:
                                                        raise PortableFault(1, None)
                                                    value_231 = value_230.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = local_t2p_l973_88efa1536a_217
                                                    value_233 = value_232
                                                    if math.isnan(value_233):
                                                        value_233 = 0
                                                    elif math.isinf(value_233):
                                                        value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                                                    else:
                                                        value_233 = int(value_233)
                                                    value_234 = int(value_233) & ((1 << 64) - 1)
                                                    if value_234 < 0 or value_234 >= len(value_231.cells):
                                                        raise PortableFault(1, None)
                                                    value_235 = value_231.cells[value_234].get()
                                                    value_236 = local_t2p_l961_2d46d8b4ae_1.get()
                                                    _stmt_stack[-1].append(value_236)
                                                    if value_236.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_237 = value_236._read(0)
                                                    value_238 = value_235 == value_237
                                                    if value_238:
                                                        try:
                                                            local_t2p_l971_7d5ffef7e2_192 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_228()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_239():
                                                nonlocal local_t2p_l971_7d5ffef7e2_192, local_t2p_l973_88efa1536a_217
                                                try:
                                                    value_240 = local_t2p_l973_88efa1536a_217
                                                    value_241 = value_240 + 1.0
                                                    local_t2p_l973_88efa1536a_217 = value_241
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_239()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_242 = local_t2p_l971_7d5ffef7e2_192
                                value_243 = not (value_242)
                                if value_243:
                                    _stmt_stack.append([])
                                    try:
                                        value_244 = local_t2p_l962_0bd80b9ec5_30.get()
                                        _stmt_stack[-1].append(value_244)
                                        if value_244.tag != 32:
                                            raise PortableFault(1, None)
                                        value_245 = value_244._read(0)
                                        value_246 = "t2p: " + value_245
                                        value_247 = local_t2p_l961_2d46d8b4ae_1.get()
                                        _stmt_stack[-1].append(value_247)
                                        if value_247.tag != 4:
                                            raise PortableFault(1, None)
                                        value_248 = value_247._read(0)
                                        value_249 = value_248 + " is not translated yet"
                                        value_250 = "." + value_249
                                        value_251 = value_246 + value_250
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_252)
                                        _stmt_stack[-1].append(value_253)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_254 = -(1.0)
                                        return value_254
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
            _stmt_stack.append([])
            try:
                value_255 = local_t2p_l960_822107ecc4_0.get()
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = local_t2p_l961_2d46d8b4ae_1.get()
                _stmt_stack[-1].append(value_257)
                value_258 = _storage._copy_722c8d56560652(value_257, False)
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_scanOwnKey_27225____ff7ab02110(state, value_256, value_259)
                return value_260
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, local_t2p_l974_6c445a6902_0, local_t2p_l975_343ca477a0_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6"
    with state._heap.frame(state, (local_t2p_l974_6c445a6902_0, local_t2p_l975_343ca477a0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l974_6c445a6902_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                value_6 = _storage._copy_bd2038ed2e069f(value_5, False)
                local_t2p_l976_f1addb610b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l976_f1addb610b_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_8 = local_t2p_l976_f1addb610b_6
                value_9 = _storage._read_tag_bd2038ed2e069f(value_8, _roots.operands[-1])
                value_10 = value_9 == 31
                if value_10:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l977_5ddcbbd744_10 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_12 = local_t2p_l977_5ddcbbd744_10
                                    value_13 = local_t2p_l976_f1addb610b_6
                                    if value_13.tag != 31:
                                        raise PortableFault(1, None)
                                    value_14 = value_13._read(0)
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = len(value_15.cells)
                                    value_17 = int(value_16) & ((1 << 64) - 1)
                                    value_18 = float(value_17)
                                    value_19 = value_12 < value_18
                                    value_20 = value_19
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_20:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_21 = local_t2p_l976_f1addb610b_6
                                            if value_21.tag != 31:
                                                raise PortableFault(1, None)
                                            value_22 = value_21._read(0)
                                            if value_22 is None:
                                                raise PortableFault(1, None)
                                            value_23 = value_22.get()
                                            value_24 = local_t2p_l977_5ddcbbd744_10
                                            value_25 = value_24
                                            if math.isnan(value_25):
                                                value_25 = 0
                                            elif math.isinf(value_25):
                                                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                            else:
                                                value_25 = int(value_25)
                                            value_26 = int(value_25) & ((1 << 64) - 1)
                                            if value_26 < 0 or value_26 >= len(value_23.cells):
                                                raise PortableFault(1, None)
                                            value_27 = value_23.cells[value_26].get()
                                            local_t2p_l978_83591d0c96_27 = value_27
                                            _roots.scopes[-1].append(local_t2p_l978_83591d0c96_27)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_29 = local_t2p_l978_83591d0c96_27
                                            if value_29 is None:
                                                raise PortableFault(1, None)
                                            value_30 = value_29.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                                            value_32 = value_31
                                            if value_31:
                                                value_33 = local_t2p_l978_83591d0c96_27
                                                if value_33 is None:
                                                    raise PortableFault(1, None)
                                                value_34 = value_33.get()
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                                value_36 = local_t2p_l975_343ca477a0_1.get()
                                                value_37 = value_35 == value_36
                                                value_32 = value_37
                                            if value_32:
                                                def value_38():
                                                    nonlocal local_t2p_l977_5ddcbbd744_10
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l977_5ddcbbd744_10
                                                        return (value_39,)
                                                _forwarded = value_38()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_40 = local_t2p_l977_5ddcbbd744_10
                                        value_41 = value_40 + 1.0
                                        local_t2p_l977_5ddcbbd744_10 = value_41
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_42 = -(1.0)
                return value_42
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

_linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395 = False
def fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1, local_t2p_l1039_1785849b0e_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefine_36480____826aa52395"
    global _linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsDefine_36480____826aa52395 = True
    with state._heap.frame(state, (local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1, local_t2p_l1039_1785849b0e_2,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.define_string(local_t2p_l1037_810c09e7d3_0, local_t2p_l1038_e517f62b16_1, local_t2p_l1039_1785849b0e_2)
            if _bound_result is True:
                _roots.heap.poll((None,))
                return None
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1037_810c09e7d3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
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
                value_7 = local_t2p_l1037_810c09e7d3_0.get()
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                value_11 = _storage._copy_bd2038ed2e069f(value_10, False)
                local_t2p_l1040_4a3a623d6b_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1040_4a3a623d6b_11
                value_14 = _storage._read_tag_bd2038ed2e069f(value_13, _roots.operands[-1])
                value_15 = value_14 == 3
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1038_e517f62b16_1.get()
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_17)
                        local_t2p_l1041_ac7d1b4b58_18 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1041_ac7d1b4b58_18
                        value_21 = value_20 >= 0.0
                        if value_21:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l1037_810c09e7d3_0.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22.tag != 7:
                                    raise PortableFault(1, None)
                                value_23 = value_22._read(0)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1041_ac7d1b4b58_18
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1039_1785849b0e_2.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayDefineData_56705____c2d54ae514(state, value_24, value_26, value_29)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l1037_810c09e7d3_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1038_e517f62b16_1.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1039_1785849b0e_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, value_35, value_38, value_39, value_40, value_41)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be = False
def fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be(state, local_t2p_l1220_2a7be5cfb2_0, local_t2p_l1221_e72ebc42ad_1, local_t2p_l1222_94c6521933_2, local_t2p_l1223_4ef665522d_3, local_t2p_l1224_64b0c2da61_4, local_t2p_l1225_5f46dc2204_5, local_t2p_l1226_e7e65226d2_6, local_t2p_l1227_ef2c531b43_7):
    "Generated function: fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be"
    global _linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be = True
    with state._heap.frame(state, (local_t2p_l1220_2a7be5cfb2_0, local_t2p_l1221_e72ebc42ad_1, local_t2p_l1222_94c6521933_2, local_t2p_l1223_4ef665522d_3, local_t2p_l1224_64b0c2da61_4, local_t2p_l1225_5f46dc2204_5, local_t2p_l1226_e7e65226d2_6, local_t2p_l1227_ef2c531b43_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1220_2a7be5cfb2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 != 7
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l1220_2a7be5cfb2_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._read_tag_bd2038ed2e069f(value_16, _roots.operands[-1])
                    value_18 = value_17 != 3
                    value_12 = value_18
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: missing array length descriptor")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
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
            try:
                value_21 = local_t2p_l1220_2a7be5cfb2_0.get()
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = value_21._read(0)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
                if value_24.tag != 3:
                    raise PortableFault(1, None)
                value_25 = value_24._read(2)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                local_t2p_l1228_8a8582b8d4_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1221_e72ebc42ad_1.get()
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l1222_94c6521933_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_32)
                        local_t2p_l1228_8a8582b8d4_27 = value_33
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1228_8a8582b8d4_27
                        value_35 = local_t2p_l1222_94c6521933_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_37)
                        value_39 = value_34 != value_38
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("Invalid array length")
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_41, value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_44)
                                _stmt_stack[-1].append(value_45)
                                _roots.operands[0].append(value_45)
                                return value_45
                            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l1220_2a7be5cfb2_0.get()
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = value_46._read(0)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                if value_49.tag != 3:
                    raise PortableFault(1, None)
                value_50 = value_49._read(2)
                local_t2p_l1229_d26f282504_50 = value_50
                _roots.scopes[-1].append(local_t2p_l1229_d26f282504_50)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1227_ef2c531b43_7.get()
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l1225_5f46dc2204_5.get()
                    value_53 = value_54
                value_55 = value_53
                if not value_53:
                    value_56 = local_t2p_l1226_e7e65226d2_6.get()
                    value_55 = value_56
                value_57 = value_55
                if not value_55:
                    value_58 = local_t2p_l1229_d26f282504_50
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58.get()
                    _stmt_stack[-1].append(value_59)
                    value_60 = (value_59._fields[4].get() if value_59._addressed & (1 << 4) else value_59._fields[4])
                    value_61 = not (value_60)
                    value_62 = value_61
                    if value_61:
                        value_63 = local_t2p_l1223_4ef665522d_3.get()
                        value_64 = value_63
                        if value_63:
                            value_65 = local_t2p_l1224_64b0c2da61_4.get()
                            value_64 = value_65
                        value_66 = value_64
                        if not value_64:
                            value_67 = local_t2p_l1221_e72ebc42ad_1.get()
                            value_68 = value_67
                            if value_67:
                                value_69 = local_t2p_l1228_8a8582b8d4_27
                                value_70 = local_t2p_l1229_d26f282504_50
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                value_73 = value_69 != value_72
                                value_68 = value_73
                            value_66 = value_68
                        value_62 = value_66
                    value_57 = value_62
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_74 = _Cell("Cannot redefine property: length")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        _roots.operands[0].append(value_75)
                        return value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l1221_e72ebc42ad_1.get()
                if value_76:
                    value_78 = local_t2p_l1220_2a7be5cfb2_0.get()
                    _stmt_stack[-1].append(value_78)
                    if value_78.tag != 7:
                        raise PortableFault(1, None)
                    value_79 = value_78._read(0)
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l1228_8a8582b8d4_27
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e(state, value_80, value_82)
                    value_77 = value_83
                else:
                    value_84 = -(1.0)
                    value_77 = value_84
                local_t2p_l1230_61b738fa33_84 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l1223_4ef665522d_3.get()
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l1224_64b0c2da61_4.get()
                    value_89 = not (value_88)
                    value_87 = value_89
                if value_87:
                    try:
                        value_90 = None
                        try:
                            value_92 = local_t2p_l1229_d26f282504_50
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            value_91 = value_93
                        except PortableFault as value_94:
                            value_90 = value_94
                            value_91 = None
                        if value_90 is not None:
                            raise value_90
                        value_91._cell(4).value = False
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
                value_95 = local_t2p_l1230_61b738fa33_84
                value_96 = value_95 >= 0.0
                if value_96:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_97 = local_t2p_l1230_61b738fa33_84
                                local_t2p_l1231_ab187d4a51_97 = value_97
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_99 = local_t2p_l1231_ab187d4a51_97
                            value_100 = value_99 == 0.0
                            if value_100:
                                value_101 = "0"
                            else:
                                value_102 = local_t2p_l1231_ab187d4a51_97
                                value_103 = _roots.keep(_t2p_float_text(value_102, 64, "Decimal"))
                                value_101 = value_103
                            value_104 = _roots.keep(value_101)
                        value_105 = value_104 + "' of [object Array]"
                        value_106 = "Cannot delete property '" + value_105
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        _roots.operands[0].append(value_108)
                        return value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l1220_2a7be5cfb2_0.get()
                value_110 = _storage._copy_722c8d56560652(value_109, False)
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

_linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15 = False
def fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15(state, local_t2p_l1274_8901729a71_0, local_t2p_l1275_9115866005_1):
    "Generated function: fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15"
    global _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6766_da88831c15 = True
    with state._heap.frame(state, (local_t2p_l1274_8901729a71_0, local_t2p_l1275_9115866005_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1274_8901729a71_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("constructor")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1276_43936b19d9_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1276_43936b19d9_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1276_43936b19d9_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    try:
                        value_12 = local_t2p_l1275_9115866005_1.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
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
                value_14 = local_t2p_l1276_43936b19d9_7
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 != 7
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("The .constructor property is not an object")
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
                value_19 = local_t2p_l1276_43936b19d9_7
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("species")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1277_94638e1996_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1277_94638e1996_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1277_94638e1996_25
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 == 0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l1277_94638e1996_25
                    value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                    value_33 = value_32 == 1
                    value_30 = value_33
                if value_30:
                    try:
                        value_34 = local_t2p_l1275_9115866005_1.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _roots.operands[0].append(value_35)
                        return value_35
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
                value_36 = local_t2p_l1277_94638e1996_25
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_38)
                if value_39:
                    try:
                        value_40 = local_t2p_l1277_94638e1996_25
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l1277_94638e1996_25
                value_43 = _storage._read_tag_722c8d56560652(value_42, _roots.operands[-1])
                value_44 = value_43 == 7
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l1277_94638e1996_25
                    if value_46.tag != 7:
                        raise PortableFault(1, None)
                    value_47 = value_46._read(0)
                    _stmt_stack[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                    _stmt_stack[-1].append(value_49)
                    value_50 = _storage._read_tag_bd2038ed2e069f(value_49, _roots.operands[-1])
                    value_51 = value_50 == 4
                    value_45 = value_51
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("t2p: species selection needs the source function constructor protocol")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = _Cell("object.constructor[Symbol.species] is not a constructor")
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

_linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8 = False
def fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8"
    global _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52.get()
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
                            value_8 = "Function"
                            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (value_8,))
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = value_11
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l1379_4a04cc4616_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l1379_4a04cc4616_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l1379_4a04cc4616_13
                            if value_15.tag != 7:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell("Function")
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(1.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_17, value_18, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l1379_4a04cc4616_13
                            if value_21.tag != 7:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("prototype")
                            _stmt_stack[-1].append(value_24)
                            value_25 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = value_25
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_23, value_24, value_28, value_29, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1379_4a04cc4616_13
                            value_34 = _storage._read_tag_722c8d56560652(value_33, _roots.operands[-1])
                            value_35 = value_34 == 7
                            if value_35:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l1379_4a04cc4616_13
                                    if value_36.tag != 7:
                                        raise PortableFault(1, None)
                                    value_37 = value_36._read(0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("Function")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_38, value_39)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_41 = local_t2p_l1379_4a04cc4616_13
                            value_42 = _storage._copy_722c8d56560652(value_41, False)
                            state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52.value, value_42)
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
                value_43 = state.global_t2p_rt_core_ts_functionConstructorCache__a3803c8b52.get()
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _roots.operands[0].append(value_44)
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

_linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042 = False
def fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042(state, local_t2p_l1390_68d6b882e2_0, local_t2p_l1391_81777cf70c_1, local_t2p_l1392_2607ed0ebc_2):
    "Generated function: fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042"
    global _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__d8b0eed042 = True
    with state._heap.frame(state, (local_t2p_l1390_68d6b882e2_0, local_t2p_l1391_81777cf70c_1, local_t2p_l1392_2607ed0ebc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1392_2607ed0ebc_2.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1390_68d6b882e2_0.get()
                value_9 = value_8
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = value_11
                _stmt_stack[-1].append(value_12)
                value_13 = False
                value_14 = local_t2p_l1391_81777cf70c_1.get()
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(5, (value_9, value_12, value_13, value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = value_18
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                _stmt_stack[-1].append(value_20)
                local_t2p_l1393_f40d76a80a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1393_f40d76a80a_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("source generator instance")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
                _stmt_stack[-1].append(value_27)
                local_t2p_l1394_5457be2611_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1394_5457be2611_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1393_f40d76a80a_20
                value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                value_31 = value_30 != 7
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_32)
                        state._heap.poll()
                        _roots.operands[0].append(value_32)
                        return value_32
                    except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l1393_f40d76a80a_20
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1390_68d6b882e2_0.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_35, value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l1393_f40d76a80a_20
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1394_5457be2611_27
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_42, value_43, value_46, value_47, value_48, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1393_f40d76a80a_20
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1392_2607ed0ebc_2.get()
                if value_54:
                    value_55 = "AsyncGeneratorFunction.instance"
                else:
                    value_55 = "GeneratorFunction.instance"
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_53, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l1393_f40d76a80a_20
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _roots.operands[0].append(value_59)
                return value_59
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

_linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b = False
def fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, local_t2p_l1407_8ae3dcc2cb_0, local_t2p_l1408_9f7670c680_1, local_t2p_l1409_8ad94046d1_2, local_t2p_l1410_94bf5acd57_3):
    "Generated function: fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b"
    global _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b = True
    with state._heap.frame(state, (local_t2p_l1407_8ae3dcc2cb_0, local_t2p_l1408_9f7670c680_1, local_t2p_l1409_8ad94046d1_2, local_t2p_l1410_94bf5acd57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1407_8ae3dcc2cb_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1408_9f7670c680_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1409_8ad94046d1_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1411_4909ad9f3c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1411_4909ad9f3c_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1411_4909ad9f3c_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 7
                if value_15:
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l1411_4909ad9f3c_11
                            if value_18.tag != 7:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_17 = value_20
                        except PortableFault as value_21:
                            value_16 = value_21
                            value_17 = None
                        value_22 = local_t2p_l1407_8ae3dcc2cb_0.get()
                        value_23 = value_22
                        value_24 = local_t2p_l1409_8ad94046d1_2.get()
                        value_25 = value_24
                        value_26 = local_t2p_l1410_94bf5acd57_3.get()
                        value_27 = value_26
                        value_28 = ""
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_23, value_25, value_27, value_28,))
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(6).value = _storage._store_bd2038ed2e069f(value_17._cell(6).value, value_29)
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
                value_30 = local_t2p_l1411_4909ad9f3c_11
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3 = False
def fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3(state, local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3"
    global _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsPlainGlobalSlot_115726__6e787ac2a3 = True
    with state._heap.frame(state, (local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1649_35b3f8847f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1649_35b3f8847f_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_bd2038ed2e069f(value_10, _roots.operands[-1])
                    value_12 = value_11 != 14
                    value_6 = value_12
                if value_6:
                    try:
                        value_13 = -(1.0)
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
                value_14 = local_t2p_l1649_35b3f8847f_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14.tag != 7:
                    raise PortableFault(1, None)
                value_15 = value_14._read(0)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1650_2056037574_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_16, value_18)
                local_t2p_l1651_c6cff4643a_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1651_c6cff4643a_19
                value_22 = value_21 >= 0.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l1649_35b3f8847f_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1651_c6cff4643a_19
                    value_30 = value_29
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_28.cells):
                        raise PortableFault(1, None)
                    value_32 = value_28.cells[value_31].get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[8].get() if value_33._addressed & (1 << 8) else value_33._fields[8])
                    value_35 = value_34 == ""
                    value_23 = value_35
                value_36 = value_23
                if value_23:
                    value_37 = local_t2p_l1649_35b3f8847f_0.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37.tag != 7:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(0)
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l1651_c6cff4643a_19
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_45 = value_41.cells[value_44].get()
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                    value_48 = not (value_47)
                    value_36 = value_48
                if value_36:
                    value_50 = local_t2p_l1651_c6cff4643a_19
                    value_49 = value_50
                else:
                    value_51 = -(1.0)
                    value_49 = value_51
                return value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b = False
def fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b"
    global _linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b = True
    with state._heap.frame(state, (local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.has_property(local_t2p_l1652_9702237bc9_0, local_t2p_l1653_8a65f493a7_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1652_9702237bc9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1653_8a65f493a7_1.get()
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_5, value_9)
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

def fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, local_t2p_l1656_22616d5f26_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1656_22616d5f26_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            value_5 = "Symbol(" + value_4
            value_6 = value_5 + ")"
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1656_22616d5f26_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc = False
def fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc(state, local_t2p_l1668_37c393edcf_0):
    "Generated function: fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc"
    global _linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc = True
    with state._heap.frame(state, (local_t2p_l1668_37c393edcf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1669_9d7e7266e5_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l1669_9d7e7266e5_1
                            value_4 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l1669_9d7e7266e5_1
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                value_19 = local_t2p_l1668_37c393edcf_0.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l1669_9d7e7266e5_1
                                        value_24 = value_23
                                        if math.isnan(value_24):
                                            value_24 = 0
                                        elif math.isinf(value_24):
                                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                        else:
                                            value_24 = int(value_24)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        if value_25 < 0 or value_25 >= len(value_22.cells):
                                            raise PortableFault(1, None)
                                        value_26 = value_22.cells[value_25].get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                                        _roots.operands[0].append(value_29)
                                        return value_29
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
                                value_30 = local_t2p_l1669_9d7e7266e5_1
                                value_31 = value_30 + 1.0
                                local_t2p_l1669_9d7e7266e5_1 = value_31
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
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1668_37c393edcf_0.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, value_32, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l1670_d1f716a6cc_36 = value_36
                _roots.scopes[-1].append(local_t2p_l1670_d1f716a6cc_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l1668_37c393edcf_0.get()
                        value_41 = local_t2p_l1670_d1f716a6cc_36
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(value_40, value_42)
                        local_t2p_l1671_6371ac42f6_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1671_6371ac42f6_43)
                    value_46 = value_45
                value_47 = value_39.capacity
                try:
                    value_39.cells.append(_Cell(value_46))
                    value_48 = len(value_39.cells)
                    value_39.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                    if value_39.capacity != value_47:
                        value_39.owner = object()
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
            try:
                value_49 = local_t2p_l1670_d1f716a6cc_36
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _roots.operands[0].append(value_50)
                return value_50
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

_linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5 = False
def fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, local_t2p_l1722_6f7e1af8a8_0):
    "Generated function: fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5"
    global _linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5 = True
    with state._heap.frame(state, (local_t2p_l1722_6f7e1af8a8_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.own_key(local_t2p_l1722_6f7e1af8a8_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1722_6f7e1af8a8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l1722_6f7e1af8a8_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                    value_8 = value_7 == 6
                    value_5 = value_8
                if value_5:
                    try:
                        value_9 = local_t2p_l1722_6f7e1af8a8_0.get()
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l1722_6f7e1af8a8_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("string")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1723_8c3b309948_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1723_8c3b309948_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1723_8c3b309948_15
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 6
                if value_19:
                    value_21 = local_t2p_l1723_8c3b309948_15
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_20 = value_22
                else:
                    value_23 = local_t2p_l1723_8c3b309948_15
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_25)
                    value_27 = value_26
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                    _stmt_stack[-1].append(value_28)
                    state._heap.poll()
                    value_20 = value_28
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

_linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c = False
def fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, local_t2p_l1724_6f8d172757_0, local_t2p_l1725_8f6917fb6b_1):
    "Generated function: fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c"
    global _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c = True
    with state._heap.frame(state, (local_t2p_l1724_6f8d172757_0, local_t2p_l1725_8f6917fb6b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1724_6f8d172757_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1725_8f6917fb6b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requirePropertyBase_35526_ee468a67d3(state, value_5, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1725_8f6917fb6b_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1 = False
def fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1(state, local_t2p_l1726_00abcf0e1f_0, local_t2p_l1727_5c9ab8bba3_1, local_t2p_l1728_bc9a76fea5_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1"
    global _linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1 = True
    with state._heap.frame(state, (local_t2p_l1726_00abcf0e1f_0, local_t2p_l1727_5c9ab8bba3_1, local_t2p_l1728_bc9a76fea5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1726_00abcf0e1f_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = _storage._copy_bd2038ed2e069f(value_6, False)
                local_t2p_l1729_d5fb8267a7_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1729_d5fb8267a7_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1726_00abcf0e1f_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[9].get() if value_10._addressed & (1 << 9) else value_10._fields[9])
                value_12 = not (value_11)
                if value_12:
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
                value_13 = local_t2p_l1729_d5fb8267a7_7
                value_14 = _storage._read_tag_bd2038ed2e069f(value_13, _roots.operands[-1])
                value_15 = value_14 == 3
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l1729_d5fb8267a7_7
                            if value_16.tag != 3:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(2)
                            local_t2p_l1730_05bb28ad5a_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l1730_05bb28ad5a_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_19 = local_t2p_l1730_05bb28ad5a_17
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            local_t2p_l1731_c24e0893ea_21 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l1727_5c9ab8bba3_1.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                            value_25 = value_24 != 4
                            value_26 = value_25
                            if not value_25:
                                value_27 = local_t2p_l1730_05bb28ad5a_17
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                value_26 = value_29
                            value_30 = value_26
                            if not value_26:
                                value_31 = local_t2p_l1730_05bb28ad5a_17
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                                value_30 = value_33
                            value_34 = value_30
                            if not value_30:
                                value_35 = local_t2p_l1730_05bb28ad5a_17
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                                value_38 = not (value_37)
                                value_34 = value_38
                            value_39 = value_34
                            if not value_34:
                                value_40 = local_t2p_l1729_d5fb8267a7_7
                                if value_40.tag != 3:
                                    raise PortableFault(1, None)
                                value_41 = value_40._read(0)
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = len(value_42.cells)
                                value_44 = int(value_43) & ((1 << 64) - 1)
                                value_45 = float(value_44)
                                value_46 = local_t2p_l1731_c24e0893ea_21
                                value_47 = value_45 != value_46
                                value_39 = value_47
                            value_48 = value_39
                            if not value_39:
                                value_49 = local_t2p_l1729_d5fb8267a7_7
                                if value_49.tag != 3:
                                    raise PortableFault(1, None)
                                value_50 = value_49._read(1)
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = len(value_51.cells)
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                value_54 = float(value_53)
                                value_55 = local_t2p_l1731_c24e0893ea_21
                                value_56 = value_54 != value_55
                                value_48 = value_56
                            value_57 = value_48
                            if not value_48:
                                value_58 = local_t2p_l1727_5c9ab8bba3_1.get()
                                _stmt_stack[-1].append(value_58)
                                if value_58.tag != 4:
                                    raise PortableFault(1, None)
                                value_59 = value_58._read(0)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_60)
                                value_62 = local_t2p_l1731_c24e0893ea_21
                                value_63 = value_61 != value_62
                                value_57 = value_63
                            if value_57:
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
                            value_64 = local_t2p_l1729_d5fb8267a7_7
                            if value_64.tag != 3:
                                raise PortableFault(1, None)
                            value_65 = value_64._read(0)
                            _stmt_stack[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l1728_bc9a76fea5_2.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _storage._copy_722c8d56560652(value_67, False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = value_66.capacity
                            try:
                                value_66.cells.append(_Cell(value_68))
                                value_70 = len(value_66.cells)
                                value_66.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                                if value_66.capacity != value_69:
                                    value_66.owner = object()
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
                            value_71 = local_t2p_l1729_d5fb8267a7_7
                            if value_71.tag != 3:
                                raise PortableFault(1, None)
                            value_72 = value_71._read(1)
                            _stmt_stack[-1].append(value_72)
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = value_73.capacity
                            try:
                                value_73.cells.append(_Cell(True))
                                value_75 = len(value_73.cells)
                                value_73.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                if value_73.capacity != value_74:
                                    value_73.owner = object()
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
                        try:
                            value_76 = None
                            try:
                                value_78 = local_t2p_l1730_05bb28ad5a_17
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                value_77 = value_79
                            except PortableFault as value_80:
                                value_76 = value_80
                                value_77 = None
                            value_81 = local_t2p_l1731_c24e0893ea_21
                            value_82 = value_81 + 1.0
                            if value_76 is not None:
                                raise value_76
                            value_77._cell(0).value = value_82
                        finally:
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
                value_83 = local_t2p_l1729_d5fb8267a7_7
                value_84 = _storage._read_tag_bd2038ed2e069f(value_83, _roots.operands[-1])
                value_85 = value_84 != 0
                value_86 = value_85
                if not value_85:
                    value_87 = local_t2p_l1726_00abcf0e1f_0.get()
                    _stmt_stack[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l1727_5c9ab8bba3_1.get()
                    _stmt_stack[-1].append(value_89)
                    value_90 = _storage._copy_722c8d56560652(value_89, False)
                    _stmt_stack[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_88, value_91)
                    value_93 = value_92 >= 0.0
                    value_86 = value_93
                if value_86:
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
                value_94 = local_t2p_l1726_00abcf0e1f_0.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l1727_5c9ab8bba3_1.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _storage._copy_722c8d56560652(value_96, False)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l1728_bc9a76fea5_2.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _storage._copy_722c8d56560652(value_99, False)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_95, value_98, value_101, value_102, value_103, value_104)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56 = False
def fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56(state, local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1):
    "Generated function: fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56"
    global _linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanConstruct_135086___e297701f56 = True
    with state._heap.frame(state, (local_t2p_l1799_9a9d270da1_0, local_t2p_l1800_9f6d11f8b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1799_9a9d270da1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Boolean construction needs an allocated receiver")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                value_8 = None
                try:
                    value_10 = local_t2p_l1799_9a9d270da1_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_9 = value_12
                except PortableFault as value_13:
                    value_8 = value_13
                    value_9 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                state._heap.poll()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1800_9f6d11f8b0_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_booleanCall_134974____e5c2ce11e0(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_19])
                _stmt_stack[-1].append(value_20)
                if value_8 is not None:
                    raise value_8
                value_9._cell(6).value = _storage._store_bd2038ed2e069f(value_9._cell(6).value, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f = False
def fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f(state, local_t2p_l1975_bfdb10d27a_0):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f"
    global _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155896____7e0902af3f = True
    with state._heap.frame(state, (local_t2p_l1975_bfdb10d27a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1975_bfdb10d27a_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1976_c970d5e38d_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1976_c970d5e38d_5)
                    value_8 = value_7
                local_t2p_l1977_65456ad143_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1977_65456ad143_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l1978_833417d2ba_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1978_833417d2ba_10)
                    value_13 = value_12
                local_t2p_l1979_35e71cff7b_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1979_35e71cff7b_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1980_83959ea4b5_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l1980_83959ea4b5_14
                            value_17 = local_t2p_l1977_65456ad143_8
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_21 - 1.0
                            value_23 = value_16 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1977_65456ad143_8
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1980_83959ea4b5_14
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
                                value_31 = value_30 != 95.0
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l1979_35e71cff7b_13
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l1977_65456ad143_8
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l1980_83959ea4b5_14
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
                                        value_40 = value_33.capacity
                                        try:
                                            value_33.cells.append(_Cell(value_39))
                                            value_41 = len(value_33.cells)
                                            value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_33.capacity != value_40:
                                                value_33.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_42 = local_t2p_l1980_83959ea4b5_14
                                value_43 = value_42 + 1.0
                                local_t2p_l1980_83959ea4b5_14 = value_43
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
                value_44 = local_t2p_l1979_35e71cff7b_13
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = local_t2p_l1979_35e71cff7b_13
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_47 < 0 or value_54 < value_47 or value_54 > len(value_45.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_55 = _roots.keep(bytearray())
                for value_56 in range(value_47, value_54):
                    value_57 = _roots.keep(value_45.cells[value_56].get())
                    if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_58 = int(value_57)
                    value_55.append(value_58 & 255)
                    value_55.append(value_58 >> 8)
                try:
                    value_59 = value_55.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l1981_c0379a5fc1_61 = value_61
                _roots.scopes[-1].append(local_t2p_l1981_c0379a5fc1_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1981_c0379a5fc1_61
                value_64 = _storage._read_tag_722c8d56560652(value_63, _roots.operands[-1])
                value_65 = value_64 != 8
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l1975_bfdb10d27a_0.get()
                        value_67 = "t2p: malformed BigInt literal " + value_66
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l1981_c0379a5fc1_61
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _roots.operands[0].append(value_71)
                return value_71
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

_linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e = False
def fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, local_t2p_l1984_2b51bcf4b0_0, local_t2p_l1985_5cf8a280ac_1, local_t2p_l1986_f10bbc911d_2):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e"
    global _linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e, unit_3d0c4d3b503e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e = True
    with state._heap.frame(state, (local_t2p_l1984_2b51bcf4b0_0, local_t2p_l1985_5cf8a280ac_1, local_t2p_l1986_f10bbc911d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1985_5cf8a280ac_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 8
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l1986_f10bbc911d_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                    value_10 = value_9 == 8
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1984_2b51bcf4b0_0.get()
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1985_5cf8a280ac_1.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13.tag != 8:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1986_f10bbc911d_2.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16.tag != 8:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781(state, value_12, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("Cannot mix BigInt and other types, use explicit conversions")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20)
                _stmt_stack[-1].append(value_21)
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

_linked_fn_t2p_rt_core_ts_num_163234____603da529ec = False
def fn_t2p_rt_core_ts_num_163234____603da529ec(state, local_t2p_l2048_d7dbde51e2_0):
    "Generated function: fn_t2p_rt_core_ts_num_163234____603da529ec"
    global _linked_fn_t2p_rt_core_ts_num_163234____603da529ec, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_num_163234____603da529ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_num_163234____603da529ec = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l2048_d7dbde51e2_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2048_d7dbde51e2_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6 = False
def fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, local_t2p_l2064_4787004fb5_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6"
    global _linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6 = True
    with state._heap.frame(state, (local_t2p_l2064_4787004fb5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2064_4787004fb5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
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
                value_5 = local_t2p_l2064_4787004fb5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("match")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2065_f818bd569b_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2065_f818bd569b_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2065_f818bd569b_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l2065_f818bd569b_11
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l2064_4787004fb5_0.get()
                if value_20.tag != 7:
                    raise PortableFault(1, None)
                value_21 = value_20._read(0)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                value_24 = _storage._read_tag_bd2038ed2e069f(value_23, None)
                value_25 = value_24 == 22
                return value_25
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

_linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0 = False
def fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0(state, local_t2p_l2186_5ac137252b_0, local_t2p_l2187_98a3ab2c70_1):
    "Generated function: fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0"
    global _linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringRepeat_172925____2620d7dff0 = True
    with state._heap.frame(state, (local_t2p_l2186_5ac137252b_0, local_t2p_l2187_98a3ab2c70_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2186_5ac137252b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("repeat")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_5, value_6)
                local_t2p_l2188_503b36c4b5_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2187_98a3ab2c70_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13)
                local_t2p_l2189_c95ce782d4_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2189_c95ce782d4_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l2189_c95ce782d4_14
                    if 0.0 == 0.0:
                        value_20 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_20 = 1.0 / 0.0
                    value_21 = value_19 == value_20
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l2189_c95ce782d4_14
                                local_t2p_l2190_68946f6079_24 = value_24
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l2190_68946f6079_24
                            value_27 = value_26 == 0.0
                            if value_27:
                                value_28 = "0"
                            else:
                                value_29 = local_t2p_l2190_68946f6079_24
                                value_30 = _roots.keep(_t2p_float_text(value_29, 64, "Decimal"))
                                value_28 = value_30
                            value_31 = _roots.keep(value_28)
                        value_32 = value_31 + ""
                        value_33 = "Invalid count value: " + value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_23, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l2189_c95ce782d4_14
                value_39 = local_t2p_l2188_503b36c4b5_7
                value_40 = _roots.keep(len(value_39.encode('utf-16-le')) // 2)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_38 * value_42
                value_44 = value_43 > 536870888.0
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("Invalid string length")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2191_fdd3f9dae6_50 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_52 = local_t2p_l2188_503b36c4b5_7
                local_t2p_l2192_5d1ef80db9_52 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = local_t2p_l2189_c95ce782d4_14
                local_t2p_l2193_ac1846a32d_54 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_56 = local_t2p_l2193_ac1846a32d_54
                        value_57 = value_56 > 0.0
                        value_58 = value_57
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_58:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l2193_ac1846a32d_54
                            if 2.0 == 0.0:
                                value_60 = float('nan')
                            else:
                                try:
                                    value_60 = math.fmod(value_59, 2.0)
                                except ValueError:
                                    value_60 = float('nan')
                            value_61 = value_60 == 1.0
                            if value_61:
                                try:
                                    value_62 = local_t2p_l2191_fdd3f9dae6_50
                                    value_63 = local_t2p_l2192_5d1ef80db9_52
                                    value_64 = value_62 + value_63
                                    local_t2p_l2191_fdd3f9dae6_50 = value_64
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
                            value_65 = local_t2p_l2193_ac1846a32d_54
                            value_66 = local_t2p_l2193_ac1846a32d_54
                            if 2.0 == 0.0:
                                value_67 = float('nan')
                            else:
                                try:
                                    value_67 = math.fmod(value_66, 2.0)
                                except ValueError:
                                    value_67 = float('nan')
                            value_68 = value_65 - value_67
                            if 2.0 == 0.0:
                                value_69 = float('nan') if value_68 == 0.0 or math.isnan(value_68) else math.copysign(float('inf'), value_68 * math.copysign(1.0, 2.0))
                            else:
                                value_69 = value_68 / 2.0
                            local_t2p_l2193_ac1846a32d_54 = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l2193_ac1846a32d_54
                            value_71 = value_70 > 0.0
                            if value_71:
                                try:
                                    value_72 = local_t2p_l2192_5d1ef80db9_52
                                    value_73 = local_t2p_l2192_5d1ef80db9_52
                                    value_74 = value_72 + value_73
                                    local_t2p_l2192_5d1ef80db9_52 = value_74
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
                value_75 = local_t2p_l2191_fdd3f9dae6_50
                value_76 = value_75
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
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

def fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, local_t2p_l2340_8fa05b7b78_0, local_t2p_l2341_083491e715_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f"
    with state._heap.frame(state, (local_t2p_l2340_8fa05b7b78_0, local_t2p_l2341_083491e715_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2341_083491e715_1.get()
                value_4 = value_3 >= 65536.0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2340_8fa05b7b78_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l2341_083491e715_1.get()
                        value_8 = value_7 - 65536.0
                        value_9 = local_t2p_l2341_083491e715_1.get()
                        value_10 = value_9 - 65536.0
                        if 1024.0 == 0.0:
                            value_11 = float('nan')
                        else:
                            try:
                                value_11 = math.fmod(value_10, 1024.0)
                            except ValueError:
                                value_11 = float('nan')
                        value_12 = value_8 - value_11
                        if 1024.0 == 0.0:
                            value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 1024.0))
                        else:
                            value_13 = value_12 / 1024.0
                        value_14 = 55296.0 + value_13
                        value_15 = value_6.capacity
                        try:
                            value_6.cells.append(_Cell(value_14))
                            value_16 = len(value_6.cells)
                            value_6.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                            if value_6.capacity != value_15:
                                value_6.owner = object()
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
                        value_17 = local_t2p_l2340_8fa05b7b78_0.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2341_083491e715_1.get()
                        value_20 = value_19 - 65536.0
                        if 1024.0 == 0.0:
                            value_21 = float('nan')
                        else:
                            try:
                                value_21 = math.fmod(value_20, 1024.0)
                            except ValueError:
                                value_21 = float('nan')
                        value_22 = 56320.0 + value_21
                        value_23 = value_18.capacity
                        try:
                            value_18.cells.append(_Cell(value_22))
                            value_24 = len(value_18.cells)
                            value_18.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                            if value_18.capacity != value_23:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2340_8fa05b7b78_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l2341_083491e715_1.get()
                        value_28 = value_26.capacity
                        try:
                            value_26.cells.append(_Cell(value_27))
                            value_29 = len(value_26.cells)
                            value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                            if value_26.capacity != value_28:
                                value_26.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de = False
def fn_t2p_rt_core_ts_arraySome_204465____a05551b1de(state, local_t2p_l2556_2afbeb431a_0, local_t2p_l2557_445ce459ce_1):
    "Generated function: fn_t2p_rt_core_ts_arraySome_204465____a05551b1de"
    global _linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arraySome_204465____a05551b1de = True
    with state._heap.frame(state, (local_t2p_l2556_2afbeb431a_0, local_t2p_l2557_445ce459ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2556_2afbeb431a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2558_a8d147778b_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2557_445ce459ce_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2559_02f5992d46_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2559_02f5992d46_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2559_02f5992d46_11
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
                value_17 = local_t2p_l2557_445ce459ce_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2560_5c25be2b10_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2560_5c25be2b10_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2561_a57989ca00_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2561_a57989ca00_21
                            value_24 = local_t2p_l2558_a8d147778b_6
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
                                value_27 = local_t2p_l2556_2afbeb431a_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l2561_a57989ca00_21
                                        local_t2p_l2562_38437dc815_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l2562_38437dc815_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l2562_38437dc815_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_29, value_39)
                                value_41 = value_40
                                if value_40:
                                    value_42 = local_t2p_l2559_02f5992d46_11
                                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l2560_5c25be2b10_20
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l2556_2afbeb431a_0.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = local_t2p_l2561_a57989ca00_21
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_50, value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l2561_a57989ca00_21
                                            value_56 = value_55
                                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                            _stmt_stack[-1].append(value_57)
                                            state._heap.poll()
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l2556_2afbeb431a_0.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _roots.keep(_Vector([value_54, value_58, value_61], 3))
                                            local_t2p_l2563_945700f8cb_62 = _roots.bind(_Cell(value_62))
                                        value_64 = _roots.keep(local_t2p_l2563_945700f8cb_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_47, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68)
                                    value_41 = value_69
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_70 = True
                                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                                        _stmt_stack[-1].append(value_71)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_71)
                                        return value_71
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
                                value_72 = local_t2p_l2561_a57989ca00_21
                                value_73 = value_72 + 1.0
                                local_t2p_l2561_a57989ca00_21 = value_73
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
                value_74 = False
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                _stmt_stack[-1].append(value_75)
                state._heap.poll()
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2 = False
def fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2(state, local_t2p_l2773_6a20345c5f_0, local_t2p_l2774_9c6f0d3278_1, local_t2p_l2775_f58ca8aef3_2, local_t2p_l2776_5b73c7619d_3, local_t2p_l2777_fe9804094c_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2"
    global _linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2, unit_4d89f1d7a209, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2 = True
    with state._heap.frame(state, (local_t2p_l2773_6a20345c5f_0, local_t2p_l2774_9c6f0d3278_1, local_t2p_l2775_f58ca8aef3_2, local_t2p_l2776_5b73c7619d_3, local_t2p_l2777_fe9804094c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l2773_6a20345c5f_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l2778_f72c3ae2ed_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l2775_f58ca8aef3_2.get()
                local_t2p_l2779_f1688a00a4_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2777_fe9804094c_4.get()
                local_t2p_l2780_f94fce7664_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2778_f72c3ae2ed_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2774_9c6f0d3278_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2779_f1688a00a4_10
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d(state, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2781_9e59dacc4d_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l2774_9c6f0d3278_1.get()
                local_t2p_l2782_f8b153b9a7_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2783_ca3cacd1eb_23 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l2776_5b73c7619d_3.get()
                local_t2p_l2784_ded9404392_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = None
                try:
                    value_29 = local_t2p_l2778_f72c3ae2ed_8.get()
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                value_32 = local_t2p_l2782_f8b153b9a7_22
                value_33 = value_32
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = local_t2p_l2778_f72c3ae2ed_8.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = local_t2p_l2784_ded9404392_25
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
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                if value_27 is not None:
                    raise value_27
                if value_34 < 0 or value_34 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_28.cells[value_34].value = _storage._store_722c8d56560652(value_28.cells[value_34].value, value_41)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_42 = local_t2p_l2782_f8b153b9a7_22
                value_43 = value_42 + 1.0
                local_t2p_l2782_f8b153b9a7_22 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_44 = local_t2p_l2784_ded9404392_25
                value_45 = value_44 + 1.0
                local_t2p_l2784_ded9404392_25 = value_45
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_46 = local_t2p_l2780_f94fce7664_12
                value_47 = value_46 - 1.0
                local_t2p_l2780_f94fce7664_12 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2785_fac439e9ff_47 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l2780_f94fce7664_12
                value_50 = value_49 == 0.0
                if value_50:
                    try:
                        local_t2p_l2785_fac439e9ff_47 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l2779_f1688a00a4_10
                        value_52 = value_51 == 1.0
                        if value_52:
                            try:
                                local_t2p_l2785_fac439e9ff_47 = 2.0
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l2773_6a20345c5f_0.get()
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                value_55 = (value_54._fields[7].get() if value_54._addressed & (1 << 7) else value_54._fields[7])
                local_t2p_l2786_55dffeaa26_55 = value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_57 = local_t2p_l2785_fac439e9ff_47
                        value_58 = value_57 == 0.0
                        value_59 = value_58
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_59:
                        break
                    try:
                        try:
                            local_t2p_l2787_f079a6e465_59 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2788_78c6117885_60 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_62 = local_t2p_l2785_fac439e9ff_47
                                    value_63 = value_62 == 0.0
                                    value_64 = value_63
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_64:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_65 = local_t2p_l2773_6a20345c5f_0.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l2778_f72c3ae2ed_8.get()
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l2784_ded9404392_25
                                        value_70 = value_69
                                        if math.isnan(value_70):
                                            value_70 = 0
                                        elif math.isinf(value_70):
                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                        else:
                                            value_70 = int(value_70)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        if value_71 < 0 or value_71 >= len(value_68.cells):
                                            raise PortableFault(1, None)
                                        value_72 = value_68.cells[value_71].get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _storage._copy_722c8d56560652(value_72, False)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l2781_9e59dacc4d_20.get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l2783_ca3cacd1eb_23
                                        value_78 = value_77
                                        if math.isnan(value_78):
                                            value_78 = 0
                                        elif math.isinf(value_78):
                                            value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                        else:
                                            value_78 = int(value_78)
                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                        if value_79 < 0 or value_79 >= len(value_76.cells):
                                            raise PortableFault(1, None)
                                        value_80 = value_76.cells[value_79].get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _storage._copy_722c8d56560652(value_80, False)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_66, value_74, value_82)
                                        value_84 = value_83 < 0.0
                                        if value_84:
                                            def value_85():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60
                                                try:
                                                    value_86 = None
                                                    try:
                                                        value_88 = local_t2p_l2778_f72c3ae2ed_8.get()
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        value_87 = value_89
                                                    except PortableFault as value_90:
                                                        value_86 = value_90
                                                        value_87 = None
                                                    value_91 = local_t2p_l2782_f8b153b9a7_22
                                                    value_92 = value_91
                                                    if math.isnan(value_92):
                                                        value_92 = 0
                                                    elif math.isinf(value_92):
                                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                    else:
                                                        value_92 = int(value_92)
                                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                                    value_94 = local_t2p_l2778_f72c3ae2ed_8.get()
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    value_96 = local_t2p_l2784_ded9404392_25
                                                    value_97 = value_96
                                                    if math.isnan(value_97):
                                                        value_97 = 0
                                                    elif math.isinf(value_97):
                                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                    else:
                                                        value_97 = int(value_97)
                                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                                    if value_98 < 0 or value_98 >= len(value_95.cells):
                                                        raise PortableFault(1, None)
                                                    value_99 = value_95.cells[value_98].get()
                                                    value_100 = _storage._copy_722c8d56560652(value_99, False)
                                                    if value_86 is not None:
                                                        raise value_86
                                                    if value_93 < 0 or value_93 >= len(value_87.cells):
                                                        raise PortableFault(1, None)
                                                    value_87.cells[value_93].value = _storage._store_722c8d56560652(value_87.cells[value_93].value, value_100)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_101 = local_t2p_l2782_f8b153b9a7_22
                                                    value_102 = value_101 + 1.0
                                                    local_t2p_l2782_f8b153b9a7_22 = value_102
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_103 = local_t2p_l2784_ded9404392_25
                                                    value_104 = value_103 + 1.0
                                                    local_t2p_l2784_ded9404392_25 = value_104
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_105 = local_t2p_l2788_78c6117885_60
                                                    value_106 = value_105 + 1.0
                                                    local_t2p_l2788_78c6117885_60 = value_106
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_107 = local_t2p_l2780_f94fce7664_12
                                                    value_108 = value_107 - 1.0
                                                    local_t2p_l2780_f94fce7664_12 = value_108
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2787_f079a6e465_59 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_109 = local_t2p_l2780_f94fce7664_12
                                                    value_110 = value_109 == 0.0
                                                    if value_110:
                                                        try:
                                                            local_t2p_l2785_fac439e9ff_47 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_111 = local_t2p_l2788_78c6117885_60
                                                            value_112 = local_t2p_l2786_55dffeaa26_55
                                                            value_113 = value_111 >= value_112
                                                            if value_113:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_85()
                                        else:
                                            def value_114():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60
                                                try:
                                                    value_115 = None
                                                    try:
                                                        value_117 = local_t2p_l2778_f72c3ae2ed_8.get()
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        value_116 = value_118
                                                    except PortableFault as value_119:
                                                        value_115 = value_119
                                                        value_116 = None
                                                    value_120 = local_t2p_l2782_f8b153b9a7_22
                                                    value_121 = value_120
                                                    if math.isnan(value_121):
                                                        value_121 = 0
                                                    elif math.isinf(value_121):
                                                        value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                                                    else:
                                                        value_121 = int(value_121)
                                                    value_122 = int(value_121) & ((1 << 64) - 1)
                                                    value_123 = local_t2p_l2781_9e59dacc4d_20.get()
                                                    if value_123 is None:
                                                        raise PortableFault(1, None)
                                                    value_124 = value_123.get()
                                                    value_125 = local_t2p_l2783_ca3cacd1eb_23
                                                    value_126 = value_125
                                                    if math.isnan(value_126):
                                                        value_126 = 0
                                                    elif math.isinf(value_126):
                                                        value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                    else:
                                                        value_126 = int(value_126)
                                                    value_127 = int(value_126) & ((1 << 64) - 1)
                                                    if value_127 < 0 or value_127 >= len(value_124.cells):
                                                        raise PortableFault(1, None)
                                                    value_128 = value_124.cells[value_127].get()
                                                    value_129 = _storage._copy_722c8d56560652(value_128, False)
                                                    if value_115 is not None:
                                                        raise value_115
                                                    if value_122 < 0 or value_122 >= len(value_116.cells):
                                                        raise PortableFault(1, None)
                                                    value_116.cells[value_122].value = _storage._store_722c8d56560652(value_116.cells[value_122].value, value_129)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_130 = local_t2p_l2782_f8b153b9a7_22
                                                    value_131 = value_130 + 1.0
                                                    local_t2p_l2782_f8b153b9a7_22 = value_131
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_132 = local_t2p_l2783_ca3cacd1eb_23
                                                    value_133 = value_132 + 1.0
                                                    local_t2p_l2783_ca3cacd1eb_23 = value_133
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_134 = local_t2p_l2787_f079a6e465_59
                                                    value_135 = value_134 + 1.0
                                                    local_t2p_l2787_f079a6e465_59 = value_135
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_136 = local_t2p_l2779_f1688a00a4_10
                                                    value_137 = value_136 - 1.0
                                                    local_t2p_l2779_f1688a00a4_10 = value_137
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2788_78c6117885_60 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_138 = local_t2p_l2779_f1688a00a4_10
                                                    value_139 = value_138 == 1.0
                                                    if value_139:
                                                        try:
                                                            local_t2p_l2785_fac439e9ff_47 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_140 = local_t2p_l2787_f079a6e465_59
                                                            value_141 = local_t2p_l2786_55dffeaa26_55
                                                            value_142 = value_140 >= value_141
                                                            if value_142:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_114()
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
                            value_143 = local_t2p_l2785_fac439e9ff_47
                            value_144 = value_143 != 0.0
                            if value_144:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_145 = local_t2p_l2786_55dffeaa26_55
                            value_146 = value_145 + 1.0
                            local_t2p_l2786_55dffeaa26_55 = value_146
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2789_79f1c14a75_146 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_148 = local_t2p_l2785_fac439e9ff_47
                                    value_149 = value_148 == 0.0
                                    value_150 = value_149
                                    if value_149:
                                        value_151 = local_t2p_l2789_79f1c14a75_146
                                        value_152 = value_151
                                        if not value_151:
                                            value_153 = local_t2p_l2787_f079a6e465_59
                                            value_154 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015.get()
                                            value_155 = value_153 >= value_154
                                            value_152 = value_155
                                        value_156 = value_152
                                        if not value_152:
                                            value_157 = local_t2p_l2788_78c6117885_60
                                            value_158 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015.get()
                                            value_159 = value_157 >= value_158
                                            value_156 = value_159
                                        value_150 = value_156
                                    value_160 = value_150
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_160:
                                    break
                                try:
                                    try:
                                        local_t2p_l2789_79f1c14a75_146 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_161 = local_t2p_l2786_55dffeaa26_55
                                        value_162 = value_161 - 1.0
                                        local_t2p_l2786_55dffeaa26_55 = value_162
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_163 = local_t2p_l2786_55dffeaa26_55
                                        value_164 = value_163 < 1.0
                                        if value_164:
                                            def value_165():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60, local_t2p_l2789_79f1c14a75_146
                                                try:
                                                    local_t2p_l2786_55dffeaa26_55 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_165()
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
                                        value_166 = None
                                        try:
                                            value_168 = local_t2p_l2773_6a20345c5f_0.get()
                                            if value_168 is None:
                                                raise PortableFault(1, None)
                                            value_169 = value_168.get()
                                            value_167 = value_169
                                        except PortableFault as value_170:
                                            value_166 = value_170
                                            value_167 = None
                                        value_171 = local_t2p_l2786_55dffeaa26_55
                                        if value_166 is not None:
                                            raise value_166
                                        value_167._cell(7).value = value_171
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_172 = local_t2p_l2773_6a20345c5f_0.get()
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = local_t2p_l2781_9e59dacc4d_20.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = local_t2p_l2778_f72c3ae2ed_8.get()
                                        _stmt_stack[-1].append(value_176)
                                        if value_176 is None:
                                            raise PortableFault(1, None)
                                        value_177 = value_176.get()
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = local_t2p_l2784_ded9404392_25
                                        value_179 = value_178
                                        if math.isnan(value_179):
                                            value_179 = 0
                                        elif math.isinf(value_179):
                                            value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                        else:
                                            value_179 = int(value_179)
                                        value_180 = int(value_179) & ((1 << 64) - 1)
                                        if value_180 < 0 or value_180 >= len(value_177.cells):
                                            raise PortableFault(1, None)
                                        value_181 = value_177.cells[value_180].get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _storage._copy_722c8d56560652(value_181, False)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = _Cell(value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = local_t2p_l2783_ca3cacd1eb_23
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = local_t2p_l2779_f1688a00a4_10
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, value_173, value_175, value_183, value_185, value_187, value_188)
                                        local_t2p_l2787_f079a6e465_59 = value_189
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_190 = local_t2p_l2787_f079a6e465_59
                                        value_191 = value_190 > 0.0
                                        if value_191:
                                            def value_192():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60, local_t2p_l2789_79f1c14a75_146
                                                _stmt_stack.append([])
                                                try:
                                                    value_193 = local_t2p_l2781_9e59dacc4d_20.get()
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = _Cell(value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = local_t2p_l2783_ca3cacd1eb_23
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = local_t2p_l2778_f72c3ae2ed_8.get()
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = local_t2p_l2782_f8b153b9a7_22
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l2787_f079a6e465_59
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_194, value_196, value_198, value_200, value_202)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_204 = local_t2p_l2782_f8b153b9a7_22
                                                    value_205 = local_t2p_l2787_f079a6e465_59
                                                    value_206 = value_204 + value_205
                                                    local_t2p_l2782_f8b153b9a7_22 = value_206
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_207 = local_t2p_l2783_ca3cacd1eb_23
                                                    value_208 = local_t2p_l2787_f079a6e465_59
                                                    value_209 = value_207 + value_208
                                                    local_t2p_l2783_ca3cacd1eb_23 = value_209
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_210 = local_t2p_l2779_f1688a00a4_10
                                                    value_211 = local_t2p_l2787_f079a6e465_59
                                                    value_212 = value_210 - value_211
                                                    local_t2p_l2779_f1688a00a4_10 = value_212
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_213 = local_t2p_l2779_f1688a00a4_10
                                                    value_214 = value_213 == 1.0
                                                    if value_214:
                                                        try:
                                                            local_t2p_l2785_fac439e9ff_47 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_215 = local_t2p_l2779_f1688a00a4_10
                                                    value_216 = value_215 == 0.0
                                                    if value_216:
                                                        try:
                                                            local_t2p_l2785_fac439e9ff_47 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_192()
                                        else:
                                            pass
                                    try:
                                        value_217 = None
                                        try:
                                            value_219 = local_t2p_l2778_f72c3ae2ed_8.get()
                                            if value_219 is None:
                                                raise PortableFault(1, None)
                                            value_220 = value_219.get()
                                            value_218 = value_220
                                        except PortableFault as value_221:
                                            value_217 = value_221
                                            value_218 = None
                                        value_222 = local_t2p_l2782_f8b153b9a7_22
                                        value_223 = value_222
                                        if math.isnan(value_223):
                                            value_223 = 0
                                        elif math.isinf(value_223):
                                            value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                                        else:
                                            value_223 = int(value_223)
                                        value_224 = int(value_223) & ((1 << 64) - 1)
                                        value_225 = local_t2p_l2778_f72c3ae2ed_8.get()
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        value_227 = local_t2p_l2784_ded9404392_25
                                        value_228 = value_227
                                        if math.isnan(value_228):
                                            value_228 = 0
                                        elif math.isinf(value_228):
                                            value_228 = ((1 << 64) - 1) if value_228 > 0 else 0
                                        else:
                                            value_228 = int(value_228)
                                        value_229 = int(value_228) & ((1 << 64) - 1)
                                        if value_229 < 0 or value_229 >= len(value_226.cells):
                                            raise PortableFault(1, None)
                                        value_230 = value_226.cells[value_229].get()
                                        value_231 = _storage._copy_722c8d56560652(value_230, False)
                                        if value_217 is not None:
                                            raise value_217
                                        if value_224 < 0 or value_224 >= len(value_218.cells):
                                            raise PortableFault(1, None)
                                        value_218.cells[value_224].value = _storage._store_722c8d56560652(value_218.cells[value_224].value, value_231)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_232 = local_t2p_l2782_f8b153b9a7_22
                                        value_233 = value_232 + 1.0
                                        local_t2p_l2782_f8b153b9a7_22 = value_233
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_234 = local_t2p_l2784_ded9404392_25
                                        value_235 = value_234 + 1.0
                                        local_t2p_l2784_ded9404392_25 = value_235
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_236 = local_t2p_l2780_f94fce7664_12
                                        value_237 = value_236 - 1.0
                                        local_t2p_l2780_f94fce7664_12 = value_237
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_238 = local_t2p_l2780_f94fce7664_12
                                        value_239 = value_238 == 0.0
                                        if value_239:
                                            def value_240():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60, local_t2p_l2789_79f1c14a75_146
                                                try:
                                                    local_t2p_l2785_fac439e9ff_47 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_240()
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
                                        value_241 = local_t2p_l2773_6a20345c5f_0.get()
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = local_t2p_l2778_f72c3ae2ed_8.get()
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = local_t2p_l2781_9e59dacc4d_20.get()
                                        _stmt_stack[-1].append(value_245)
                                        if value_245 is None:
                                            raise PortableFault(1, None)
                                        value_246 = value_245.get()
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = local_t2p_l2783_ca3cacd1eb_23
                                        value_248 = value_247
                                        if math.isnan(value_248):
                                            value_248 = 0
                                        elif math.isinf(value_248):
                                            value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                                        else:
                                            value_248 = int(value_248)
                                        value_249 = int(value_248) & ((1 << 64) - 1)
                                        if value_249 < 0 or value_249 >= len(value_246.cells):
                                            raise PortableFault(1, None)
                                        value_250 = value_246.cells[value_249].get()
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = _storage._copy_722c8d56560652(value_250, False)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = local_t2p_l2784_ded9404392_25
                                        value_254 = _Cell(value_253)
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = local_t2p_l2780_f94fce7664_12
                                        value_256 = _Cell(value_255)
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, value_242, value_244, value_252, value_254, value_256, value_257)
                                        local_t2p_l2788_78c6117885_60 = value_258
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_259 = local_t2p_l2788_78c6117885_60
                                        value_260 = value_259 > 0.0
                                        if value_260:
                                            def value_261():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60, local_t2p_l2789_79f1c14a75_146
                                                _stmt_stack.append([])
                                                try:
                                                    value_262 = local_t2p_l2778_f72c3ae2ed_8.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l2784_ded9404392_25
                                                    value_265 = _Cell(value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = local_t2p_l2778_f72c3ae2ed_8.get()
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = _Cell(value_266)
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = local_t2p_l2782_f8b153b9a7_22
                                                    value_269 = _Cell(value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = local_t2p_l2788_78c6117885_60
                                                    value_271 = _Cell(value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_263, value_265, value_267, value_269, value_271)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_273 = local_t2p_l2782_f8b153b9a7_22
                                                    value_274 = local_t2p_l2788_78c6117885_60
                                                    value_275 = value_273 + value_274
                                                    local_t2p_l2782_f8b153b9a7_22 = value_275
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_276 = local_t2p_l2784_ded9404392_25
                                                    value_277 = local_t2p_l2788_78c6117885_60
                                                    value_278 = value_276 + value_277
                                                    local_t2p_l2784_ded9404392_25 = value_278
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_279 = local_t2p_l2780_f94fce7664_12
                                                    value_280 = local_t2p_l2788_78c6117885_60
                                                    value_281 = value_279 - value_280
                                                    local_t2p_l2780_f94fce7664_12 = value_281
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_282 = local_t2p_l2780_f94fce7664_12
                                                    value_283 = value_282 == 0.0
                                                    if value_283:
                                                        try:
                                                            local_t2p_l2785_fac439e9ff_47 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_261()
                                        else:
                                            pass
                                    try:
                                        value_284 = None
                                        try:
                                            value_286 = local_t2p_l2778_f72c3ae2ed_8.get()
                                            if value_286 is None:
                                                raise PortableFault(1, None)
                                            value_287 = value_286.get()
                                            value_285 = value_287
                                        except PortableFault as value_288:
                                            value_284 = value_288
                                            value_285 = None
                                        value_289 = local_t2p_l2782_f8b153b9a7_22
                                        value_290 = value_289
                                        if math.isnan(value_290):
                                            value_290 = 0
                                        elif math.isinf(value_290):
                                            value_290 = ((1 << 64) - 1) if value_290 > 0 else 0
                                        else:
                                            value_290 = int(value_290)
                                        value_291 = int(value_290) & ((1 << 64) - 1)
                                        value_292 = local_t2p_l2781_9e59dacc4d_20.get()
                                        if value_292 is None:
                                            raise PortableFault(1, None)
                                        value_293 = value_292.get()
                                        value_294 = local_t2p_l2783_ca3cacd1eb_23
                                        value_295 = value_294
                                        if math.isnan(value_295):
                                            value_295 = 0
                                        elif math.isinf(value_295):
                                            value_295 = ((1 << 64) - 1) if value_295 > 0 else 0
                                        else:
                                            value_295 = int(value_295)
                                        value_296 = int(value_295) & ((1 << 64) - 1)
                                        if value_296 < 0 or value_296 >= len(value_293.cells):
                                            raise PortableFault(1, None)
                                        value_297 = value_293.cells[value_296].get()
                                        value_298 = _storage._copy_722c8d56560652(value_297, False)
                                        if value_284 is not None:
                                            raise value_284
                                        if value_291 < 0 or value_291 >= len(value_285.cells):
                                            raise PortableFault(1, None)
                                        value_285.cells[value_291].value = _storage._store_722c8d56560652(value_285.cells[value_291].value, value_298)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_299 = local_t2p_l2782_f8b153b9a7_22
                                        value_300 = value_299 + 1.0
                                        local_t2p_l2782_f8b153b9a7_22 = value_300
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_301 = local_t2p_l2783_ca3cacd1eb_23
                                        value_302 = value_301 + 1.0
                                        local_t2p_l2783_ca3cacd1eb_23 = value_302
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_303 = local_t2p_l2779_f1688a00a4_10
                                        value_304 = value_303 - 1.0
                                        local_t2p_l2779_f1688a00a4_10 = value_304
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_305 = local_t2p_l2779_f1688a00a4_10
                                        value_306 = value_305 == 1.0
                                        if value_306:
                                            def value_307():
                                                nonlocal local_t2p_l2779_f1688a00a4_10, local_t2p_l2780_f94fce7664_12, local_t2p_l2782_f8b153b9a7_22, local_t2p_l2783_ca3cacd1eb_23, local_t2p_l2784_ded9404392_25, local_t2p_l2785_fac439e9ff_47, local_t2p_l2786_55dffeaa26_55, local_t2p_l2787_f079a6e465_59, local_t2p_l2788_78c6117885_60, local_t2p_l2789_79f1c14a75_146
                                                try:
                                                    local_t2p_l2785_fac439e9ff_47 = 2.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_307()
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
                        _stmt_stack.append([])
                        try:
                            value_308 = local_t2p_l2785_fac439e9ff_47
                            value_309 = value_308 != 0.0
                            if value_309:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_310 = local_t2p_l2786_55dffeaa26_55
                            value_311 = value_310 + 1.0
                            local_t2p_l2786_55dffeaa26_55 = value_311
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_312 = None
                            try:
                                value_314 = local_t2p_l2773_6a20345c5f_0.get()
                                if value_314 is None:
                                    raise PortableFault(1, None)
                                value_315 = value_314.get()
                                value_313 = value_315
                            except PortableFault as value_316:
                                value_312 = value_316
                                value_313 = None
                            value_317 = local_t2p_l2786_55dffeaa26_55
                            if value_312 is not None:
                                raise value_312
                            value_313._cell(7).value = value_317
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
            _stmt_stack.append([])
            try:
                value_318 = local_t2p_l2785_fac439e9ff_47
                value_319 = value_318 == 1.0
                if value_319:
                    _stmt_stack.append([])
                    try:
                        value_320 = local_t2p_l2779_f1688a00a4_10
                        value_321 = value_320 > 0.0
                        if value_321:
                            _stmt_stack.append([])
                            try:
                                value_322 = local_t2p_l2781_9e59dacc4d_20.get()
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                value_324 = local_t2p_l2783_ca3cacd1eb_23
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = local_t2p_l2778_f72c3ae2ed_8.get()
                                _stmt_stack[-1].append(value_326)
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = local_t2p_l2782_f8b153b9a7_22
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = local_t2p_l2779_f1688a00a4_10
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_323, value_325, value_327, value_329, value_331)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_333 = local_t2p_l2778_f72c3ae2ed_8.get()
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = local_t2p_l2784_ded9404392_25
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = local_t2p_l2778_f72c3ae2ed_8.get()
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = local_t2p_l2782_f8b153b9a7_22
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = local_t2p_l2780_f94fce7664_12
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_334, value_336, value_338, value_340, value_342)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_344 = None
                        try:
                            value_346 = local_t2p_l2778_f72c3ae2ed_8.get()
                            if value_346 is None:
                                raise PortableFault(1, None)
                            value_347 = value_346.get()
                            value_345 = value_347
                        except PortableFault as value_348:
                            value_344 = value_348
                            value_345 = None
                        value_349 = local_t2p_l2782_f8b153b9a7_22
                        value_350 = local_t2p_l2780_f94fce7664_12
                        value_351 = value_349 + value_350
                        value_352 = value_351
                        if math.isnan(value_352):
                            value_352 = 0
                        elif math.isinf(value_352):
                            value_352 = ((1 << 64) - 1) if value_352 > 0 else 0
                        else:
                            value_352 = int(value_352)
                        value_353 = int(value_352) & ((1 << 64) - 1)
                        value_354 = local_t2p_l2781_9e59dacc4d_20.get()
                        if value_354 is None:
                            raise PortableFault(1, None)
                        value_355 = value_354.get()
                        value_356 = local_t2p_l2783_ca3cacd1eb_23
                        value_357 = value_356
                        if math.isnan(value_357):
                            value_357 = 0
                        elif math.isinf(value_357):
                            value_357 = ((1 << 64) - 1) if value_357 > 0 else 0
                        else:
                            value_357 = int(value_357)
                        value_358 = int(value_357) & ((1 << 64) - 1)
                        if value_358 < 0 or value_358 >= len(value_355.cells):
                            raise PortableFault(1, None)
                        value_359 = value_355.cells[value_358].get()
                        value_360 = _storage._copy_722c8d56560652(value_359, False)
                        if value_344 is not None:
                            raise value_344
                        if value_353 < 0 or value_353 >= len(value_345.cells):
                            raise PortableFault(1, None)
                        value_345.cells[value_353].value = _storage._store_722c8d56560652(value_345.cells[value_353].value, value_360)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9 = False
def fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9(state, local_t2p_l2790_2097b847f2_0, local_t2p_l2791_6cf931f913_1, local_t2p_l2792_6d9003f2f5_2, local_t2p_l2793_29f223a44c_3, local_t2p_l2794_0ab71f0033_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9"
    global _linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9, unit_4d89f1d7a209, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9 = True
    with state._heap.frame(state, (local_t2p_l2790_2097b847f2_0, local_t2p_l2791_6cf931f913_1, local_t2p_l2792_6d9003f2f5_2, local_t2p_l2793_29f223a44c_3, local_t2p_l2794_0ab71f0033_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l2790_2097b847f2_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l2795_9ff50ed9f5_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l2792_6d9003f2f5_2.get()
                local_t2p_l2796_53cb465322_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2794_0ab71f0033_4.get()
                local_t2p_l2797_785b1071ba_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2795_9ff50ed9f5_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2793_29f223a44c_3.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2797_785b1071ba_12
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sortSlice_217714____e81eb4a01d(state, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2798_e115780eee_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l2793_29f223a44c_3.get()
                value_23 = local_t2p_l2797_785b1071ba_12
                value_24 = value_22 + value_23
                value_25 = value_24 - 1.0
                local_t2p_l2799_5083a3a16b_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = local_t2p_l2797_785b1071ba_12
                value_28 = value_27 - 1.0
                local_t2p_l2800_89ff6f3a56_28 = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_30 = local_t2p_l2791_6cf931f913_1.get()
                value_31 = local_t2p_l2796_53cb465322_10
                value_32 = value_30 + value_31
                value_33 = value_32 - 1.0
                local_t2p_l2801_c641143c4d_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = None
                try:
                    value_37 = local_t2p_l2795_9ff50ed9f5_8.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = local_t2p_l2799_5083a3a16b_25
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = local_t2p_l2795_9ff50ed9f5_8.get()
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = local_t2p_l2801_c641143c4d_33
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
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                if value_35 is not None:
                    raise value_35
                if value_42 < 0 or value_42 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_36.cells[value_42].value = _storage._store_722c8d56560652(value_36.cells[value_42].value, value_49)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_50 = local_t2p_l2799_5083a3a16b_25
                value_51 = value_50 - 1.0
                local_t2p_l2799_5083a3a16b_25 = value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_52 = local_t2p_l2801_c641143c4d_33
                value_53 = value_52 - 1.0
                local_t2p_l2801_c641143c4d_33 = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = local_t2p_l2796_53cb465322_10
                value_55 = value_54 - 1.0
                local_t2p_l2796_53cb465322_10 = value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2802_7dd8cf4d89_55 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l2796_53cb465322_10
                value_58 = value_57 == 0.0
                if value_58:
                    try:
                        local_t2p_l2802_7dd8cf4d89_55 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l2797_785b1071ba_12
                        value_60 = value_59 == 1.0
                        if value_60:
                            try:
                                local_t2p_l2802_7dd8cf4d89_55 = 2.0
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l2790_2097b847f2_0.get()
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                value_63 = (value_62._fields[7].get() if value_62._addressed & (1 << 7) else value_62._fields[7])
                local_t2p_l2803_0569d49b4d_63 = value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_65 = local_t2p_l2802_7dd8cf4d89_55
                        value_66 = value_65 == 0.0
                        value_67 = value_66
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_67:
                        break
                    try:
                        try:
                            local_t2p_l2804_adede86484_67 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2805_e6992b8e8d_68 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_70 = local_t2p_l2802_7dd8cf4d89_55
                                    value_71 = value_70 == 0.0
                                    value_72 = value_71
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_72:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l2790_2097b847f2_0.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l2798_e115780eee_20.get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l2800_89ff6f3a56_28
                                        value_78 = value_77
                                        if math.isnan(value_78):
                                            value_78 = 0
                                        elif math.isinf(value_78):
                                            value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                        else:
                                            value_78 = int(value_78)
                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                        if value_79 < 0 or value_79 >= len(value_76.cells):
                                            raise PortableFault(1, None)
                                        value_80 = value_76.cells[value_79].get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _storage._copy_722c8d56560652(value_80, False)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l2795_9ff50ed9f5_8.get()
                                        _stmt_stack[-1].append(value_83)
                                        if value_83 is None:
                                            raise PortableFault(1, None)
                                        value_84 = value_83.get()
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = local_t2p_l2801_c641143c4d_33
                                        value_86 = value_85
                                        if math.isnan(value_86):
                                            value_86 = 0
                                        elif math.isinf(value_86):
                                            value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                        else:
                                            value_86 = int(value_86)
                                        value_87 = int(value_86) & ((1 << 64) - 1)
                                        if value_87 < 0 or value_87 >= len(value_84.cells):
                                            raise PortableFault(1, None)
                                        value_88 = value_84.cells[value_87].get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _storage._copy_722c8d56560652(value_88, False)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_74, value_82, value_90)
                                        value_92 = value_91 < 0.0
                                        if value_92:
                                            def value_93():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68
                                                try:
                                                    value_94 = None
                                                    try:
                                                        value_96 = local_t2p_l2795_9ff50ed9f5_8.get()
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        value_95 = value_97
                                                    except PortableFault as value_98:
                                                        value_94 = value_98
                                                        value_95 = None
                                                    value_99 = local_t2p_l2799_5083a3a16b_25
                                                    value_100 = value_99
                                                    if math.isnan(value_100):
                                                        value_100 = 0
                                                    elif math.isinf(value_100):
                                                        value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                                    else:
                                                        value_100 = int(value_100)
                                                    value_101 = int(value_100) & ((1 << 64) - 1)
                                                    value_102 = local_t2p_l2795_9ff50ed9f5_8.get()
                                                    if value_102 is None:
                                                        raise PortableFault(1, None)
                                                    value_103 = value_102.get()
                                                    value_104 = local_t2p_l2801_c641143c4d_33
                                                    value_105 = value_104
                                                    if math.isnan(value_105):
                                                        value_105 = 0
                                                    elif math.isinf(value_105):
                                                        value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                    else:
                                                        value_105 = int(value_105)
                                                    value_106 = int(value_105) & ((1 << 64) - 1)
                                                    if value_106 < 0 or value_106 >= len(value_103.cells):
                                                        raise PortableFault(1, None)
                                                    value_107 = value_103.cells[value_106].get()
                                                    value_108 = _storage._copy_722c8d56560652(value_107, False)
                                                    if value_94 is not None:
                                                        raise value_94
                                                    if value_101 < 0 or value_101 >= len(value_95.cells):
                                                        raise PortableFault(1, None)
                                                    value_95.cells[value_101].value = _storage._store_722c8d56560652(value_95.cells[value_101].value, value_108)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_109 = local_t2p_l2799_5083a3a16b_25
                                                    value_110 = value_109 - 1.0
                                                    local_t2p_l2799_5083a3a16b_25 = value_110
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_111 = local_t2p_l2801_c641143c4d_33
                                                    value_112 = value_111 - 1.0
                                                    local_t2p_l2801_c641143c4d_33 = value_112
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_113 = local_t2p_l2804_adede86484_67
                                                    value_114 = value_113 + 1.0
                                                    local_t2p_l2804_adede86484_67 = value_114
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_115 = local_t2p_l2796_53cb465322_10
                                                    value_116 = value_115 - 1.0
                                                    local_t2p_l2796_53cb465322_10 = value_116
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2805_e6992b8e8d_68 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_117 = local_t2p_l2796_53cb465322_10
                                                    value_118 = value_117 == 0.0
                                                    if value_118:
                                                        try:
                                                            local_t2p_l2802_7dd8cf4d89_55 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_119 = local_t2p_l2804_adede86484_67
                                                            value_120 = local_t2p_l2803_0569d49b4d_63
                                                            value_121 = value_119 >= value_120
                                                            if value_121:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_93()
                                        else:
                                            def value_122():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68
                                                try:
                                                    value_123 = None
                                                    try:
                                                        value_125 = local_t2p_l2795_9ff50ed9f5_8.get()
                                                        if value_125 is None:
                                                            raise PortableFault(1, None)
                                                        value_126 = value_125.get()
                                                        value_124 = value_126
                                                    except PortableFault as value_127:
                                                        value_123 = value_127
                                                        value_124 = None
                                                    value_128 = local_t2p_l2799_5083a3a16b_25
                                                    value_129 = value_128
                                                    if math.isnan(value_129):
                                                        value_129 = 0
                                                    elif math.isinf(value_129):
                                                        value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                                    else:
                                                        value_129 = int(value_129)
                                                    value_130 = int(value_129) & ((1 << 64) - 1)
                                                    value_131 = local_t2p_l2798_e115780eee_20.get()
                                                    if value_131 is None:
                                                        raise PortableFault(1, None)
                                                    value_132 = value_131.get()
                                                    value_133 = local_t2p_l2800_89ff6f3a56_28
                                                    value_134 = value_133
                                                    if math.isnan(value_134):
                                                        value_134 = 0
                                                    elif math.isinf(value_134):
                                                        value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                                    else:
                                                        value_134 = int(value_134)
                                                    value_135 = int(value_134) & ((1 << 64) - 1)
                                                    if value_135 < 0 or value_135 >= len(value_132.cells):
                                                        raise PortableFault(1, None)
                                                    value_136 = value_132.cells[value_135].get()
                                                    value_137 = _storage._copy_722c8d56560652(value_136, False)
                                                    if value_123 is not None:
                                                        raise value_123
                                                    if value_130 < 0 or value_130 >= len(value_124.cells):
                                                        raise PortableFault(1, None)
                                                    value_124.cells[value_130].value = _storage._store_722c8d56560652(value_124.cells[value_130].value, value_137)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_138 = local_t2p_l2799_5083a3a16b_25
                                                    value_139 = value_138 - 1.0
                                                    local_t2p_l2799_5083a3a16b_25 = value_139
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_140 = local_t2p_l2800_89ff6f3a56_28
                                                    value_141 = value_140 - 1.0
                                                    local_t2p_l2800_89ff6f3a56_28 = value_141
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_142 = local_t2p_l2805_e6992b8e8d_68
                                                    value_143 = value_142 + 1.0
                                                    local_t2p_l2805_e6992b8e8d_68 = value_143
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_144 = local_t2p_l2797_785b1071ba_12
                                                    value_145 = value_144 - 1.0
                                                    local_t2p_l2797_785b1071ba_12 = value_145
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l2804_adede86484_67 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_146 = local_t2p_l2797_785b1071ba_12
                                                    value_147 = value_146 == 1.0
                                                    if value_147:
                                                        try:
                                                            local_t2p_l2802_7dd8cf4d89_55 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_148 = local_t2p_l2805_e6992b8e8d_68
                                                            value_149 = local_t2p_l2803_0569d49b4d_63
                                                            value_150 = value_148 >= value_149
                                                            if value_150:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                            value_122()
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
                            value_151 = local_t2p_l2802_7dd8cf4d89_55
                            value_152 = value_151 != 0.0
                            if value_152:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_153 = local_t2p_l2803_0569d49b4d_63
                            value_154 = value_153 + 1.0
                            local_t2p_l2803_0569d49b4d_63 = value_154
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l2806_5ddb714e46_154 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_156 = local_t2p_l2802_7dd8cf4d89_55
                                    value_157 = value_156 == 0.0
                                    value_158 = value_157
                                    if value_157:
                                        value_159 = local_t2p_l2806_5ddb714e46_154
                                        value_160 = value_159
                                        if not value_159:
                                            value_161 = local_t2p_l2804_adede86484_67
                                            value_162 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015.get()
                                            value_163 = value_161 >= value_162
                                            value_160 = value_163
                                        value_164 = value_160
                                        if not value_160:
                                            value_165 = local_t2p_l2805_e6992b8e8d_68
                                            value_166 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015.get()
                                            value_167 = value_165 >= value_166
                                            value_164 = value_167
                                        value_158 = value_164
                                    value_168 = value_158
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_168:
                                    break
                                try:
                                    try:
                                        local_t2p_l2806_5ddb714e46_154 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_169 = local_t2p_l2803_0569d49b4d_63
                                        value_170 = value_169 - 1.0
                                        local_t2p_l2803_0569d49b4d_63 = value_170
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_171 = local_t2p_l2803_0569d49b4d_63
                                        value_172 = value_171 < 1.0
                                        if value_172:
                                            def value_173():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68, local_t2p_l2806_5ddb714e46_154
                                                try:
                                                    local_t2p_l2803_0569d49b4d_63 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_173()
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
                                        value_174 = None
                                        try:
                                            value_176 = local_t2p_l2790_2097b847f2_0.get()
                                            if value_176 is None:
                                                raise PortableFault(1, None)
                                            value_177 = value_176.get()
                                            value_175 = value_177
                                        except PortableFault as value_178:
                                            value_174 = value_178
                                            value_175 = None
                                        value_179 = local_t2p_l2803_0569d49b4d_63
                                        if value_174 is not None:
                                            raise value_174
                                        value_175._cell(7).value = value_179
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_180 = local_t2p_l2796_53cb465322_10
                                        value_181 = local_t2p_l2790_2097b847f2_0.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = local_t2p_l2795_9ff50ed9f5_8.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = local_t2p_l2798_e115780eee_20.get()
                                        _stmt_stack[-1].append(value_185)
                                        if value_185 is None:
                                            raise PortableFault(1, None)
                                        value_186 = value_185.get()
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = local_t2p_l2800_89ff6f3a56_28
                                        value_188 = value_187
                                        if math.isnan(value_188):
                                            value_188 = 0
                                        elif math.isinf(value_188):
                                            value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                                        else:
                                            value_188 = int(value_188)
                                        value_189 = int(value_188) & ((1 << 64) - 1)
                                        if value_189 < 0 or value_189 >= len(value_186.cells):
                                            raise PortableFault(1, None)
                                        value_190 = value_186.cells[value_189].get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = _storage._copy_722c8d56560652(value_190, False)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = local_t2p_l2791_6cf931f913_1.get()
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l2796_53cb465322_10
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = local_t2p_l2796_53cb465322_10
                                        value_198 = value_197 - 1.0
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, value_182, value_184, value_192, value_194, value_196, value_199)
                                        value_201 = value_180 - value_200
                                        local_t2p_l2804_adede86484_67 = value_201
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_202 = local_t2p_l2804_adede86484_67
                                        value_203 = value_202 > 0.0
                                        if value_203:
                                            def value_204():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68, local_t2p_l2806_5ddb714e46_154
                                                try:
                                                    value_205 = local_t2p_l2799_5083a3a16b_25
                                                    value_206 = local_t2p_l2804_adede86484_67
                                                    value_207 = value_205 - value_206
                                                    local_t2p_l2799_5083a3a16b_25 = value_207
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_208 = local_t2p_l2801_c641143c4d_33
                                                    value_209 = local_t2p_l2804_adede86484_67
                                                    value_210 = value_208 - value_209
                                                    local_t2p_l2801_c641143c4d_33 = value_210
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_211 = local_t2p_l2795_9ff50ed9f5_8.get()
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = local_t2p_l2801_c641143c4d_33
                                                    value_214 = value_213 + 1.0
                                                    value_215 = _Cell(value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = local_t2p_l2795_9ff50ed9f5_8.get()
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = local_t2p_l2799_5083a3a16b_25
                                                    value_219 = value_218 + 1.0
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = local_t2p_l2804_adede86484_67
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_212, value_215, value_217, value_220, value_222)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_224 = local_t2p_l2796_53cb465322_10
                                                    value_225 = local_t2p_l2804_adede86484_67
                                                    value_226 = value_224 - value_225
                                                    local_t2p_l2796_53cb465322_10 = value_226
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_227 = local_t2p_l2796_53cb465322_10
                                                    value_228 = value_227 == 0.0
                                                    if value_228:
                                                        try:
                                                            local_t2p_l2802_7dd8cf4d89_55 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_204()
                                        else:
                                            pass
                                    try:
                                        value_229 = None
                                        try:
                                            value_231 = local_t2p_l2795_9ff50ed9f5_8.get()
                                            if value_231 is None:
                                                raise PortableFault(1, None)
                                            value_232 = value_231.get()
                                            value_230 = value_232
                                        except PortableFault as value_233:
                                            value_229 = value_233
                                            value_230 = None
                                        value_234 = local_t2p_l2799_5083a3a16b_25
                                        value_235 = value_234
                                        if math.isnan(value_235):
                                            value_235 = 0
                                        elif math.isinf(value_235):
                                            value_235 = ((1 << 64) - 1) if value_235 > 0 else 0
                                        else:
                                            value_235 = int(value_235)
                                        value_236 = int(value_235) & ((1 << 64) - 1)
                                        value_237 = local_t2p_l2798_e115780eee_20.get()
                                        if value_237 is None:
                                            raise PortableFault(1, None)
                                        value_238 = value_237.get()
                                        value_239 = local_t2p_l2800_89ff6f3a56_28
                                        value_240 = value_239
                                        if math.isnan(value_240):
                                            value_240 = 0
                                        elif math.isinf(value_240):
                                            value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                                        else:
                                            value_240 = int(value_240)
                                        value_241 = int(value_240) & ((1 << 64) - 1)
                                        if value_241 < 0 or value_241 >= len(value_238.cells):
                                            raise PortableFault(1, None)
                                        value_242 = value_238.cells[value_241].get()
                                        value_243 = _storage._copy_722c8d56560652(value_242, False)
                                        if value_229 is not None:
                                            raise value_229
                                        if value_236 < 0 or value_236 >= len(value_230.cells):
                                            raise PortableFault(1, None)
                                        value_230.cells[value_236].value = _storage._store_722c8d56560652(value_230.cells[value_236].value, value_243)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_244 = local_t2p_l2799_5083a3a16b_25
                                        value_245 = value_244 - 1.0
                                        local_t2p_l2799_5083a3a16b_25 = value_245
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_246 = local_t2p_l2800_89ff6f3a56_28
                                        value_247 = value_246 - 1.0
                                        local_t2p_l2800_89ff6f3a56_28 = value_247
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_248 = local_t2p_l2797_785b1071ba_12
                                        value_249 = value_248 - 1.0
                                        local_t2p_l2797_785b1071ba_12 = value_249
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_250 = local_t2p_l2797_785b1071ba_12
                                        value_251 = value_250 == 1.0
                                        if value_251:
                                            def value_252():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68, local_t2p_l2806_5ddb714e46_154
                                                try:
                                                    local_t2p_l2802_7dd8cf4d89_55 = 2.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_252()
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
                                        value_253 = local_t2p_l2797_785b1071ba_12
                                        value_254 = local_t2p_l2790_2097b847f2_0.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = local_t2p_l2798_e115780eee_20.get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = local_t2p_l2795_9ff50ed9f5_8.get()
                                        _stmt_stack[-1].append(value_258)
                                        if value_258 is None:
                                            raise PortableFault(1, None)
                                        value_259 = value_258.get()
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = local_t2p_l2801_c641143c4d_33
                                        value_261 = value_260
                                        if math.isnan(value_261):
                                            value_261 = 0
                                        elif math.isinf(value_261):
                                            value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                        else:
                                            value_261 = int(value_261)
                                        value_262 = int(value_261) & ((1 << 64) - 1)
                                        if value_262 < 0 or value_262 >= len(value_259.cells):
                                            raise PortableFault(1, None)
                                        value_263 = value_259.cells[value_262].get()
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = _storage._copy_722c8d56560652(value_263, False)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = _Cell(value_264)
                                        _stmt_stack[-1].append(value_265)
                                        value_266 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = local_t2p_l2797_785b1071ba_12
                                        value_268 = _Cell(value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = local_t2p_l2797_785b1071ba_12
                                        value_270 = value_269 - 1.0
                                        value_271 = _Cell(value_270)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, value_255, value_257, value_265, value_266, value_268, value_271)
                                        value_273 = value_253 - value_272
                                        local_t2p_l2805_e6992b8e8d_68 = value_273
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_274 = local_t2p_l2805_e6992b8e8d_68
                                        value_275 = value_274 > 0.0
                                        if value_275:
                                            def value_276():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68, local_t2p_l2806_5ddb714e46_154
                                                try:
                                                    value_277 = local_t2p_l2799_5083a3a16b_25
                                                    value_278 = local_t2p_l2805_e6992b8e8d_68
                                                    value_279 = value_277 - value_278
                                                    local_t2p_l2799_5083a3a16b_25 = value_279
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_280 = local_t2p_l2800_89ff6f3a56_28
                                                    value_281 = local_t2p_l2805_e6992b8e8d_68
                                                    value_282 = value_280 - value_281
                                                    local_t2p_l2800_89ff6f3a56_28 = value_282
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_283 = local_t2p_l2798_e115780eee_20.get()
                                                    _stmt_stack[-1].append(value_283)
                                                    value_284 = _Cell(value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = local_t2p_l2800_89ff6f3a56_28
                                                    value_286 = value_285 + 1.0
                                                    value_287 = _Cell(value_286)
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = local_t2p_l2795_9ff50ed9f5_8.get()
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = local_t2p_l2799_5083a3a16b_25
                                                    value_291 = value_290 + 1.0
                                                    value_292 = _Cell(value_291)
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = local_t2p_l2805_e6992b8e8d_68
                                                    value_294 = _Cell(value_293)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_284, value_287, value_289, value_292, value_294)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_296 = local_t2p_l2797_785b1071ba_12
                                                    value_297 = local_t2p_l2805_e6992b8e8d_68
                                                    value_298 = value_296 - value_297
                                                    local_t2p_l2797_785b1071ba_12 = value_298
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_299 = local_t2p_l2797_785b1071ba_12
                                                    value_300 = value_299 == 1.0
                                                    if value_300:
                                                        try:
                                                            local_t2p_l2802_7dd8cf4d89_55 = 2.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_301 = local_t2p_l2797_785b1071ba_12
                                                    value_302 = value_301 == 0.0
                                                    if value_302:
                                                        try:
                                                            local_t2p_l2802_7dd8cf4d89_55 = 1.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_276()
                                        else:
                                            pass
                                    try:
                                        value_303 = None
                                        try:
                                            value_305 = local_t2p_l2795_9ff50ed9f5_8.get()
                                            if value_305 is None:
                                                raise PortableFault(1, None)
                                            value_306 = value_305.get()
                                            value_304 = value_306
                                        except PortableFault as value_307:
                                            value_303 = value_307
                                            value_304 = None
                                        value_308 = local_t2p_l2799_5083a3a16b_25
                                        value_309 = value_308
                                        if math.isnan(value_309):
                                            value_309 = 0
                                        elif math.isinf(value_309):
                                            value_309 = ((1 << 64) - 1) if value_309 > 0 else 0
                                        else:
                                            value_309 = int(value_309)
                                        value_310 = int(value_309) & ((1 << 64) - 1)
                                        value_311 = local_t2p_l2795_9ff50ed9f5_8.get()
                                        if value_311 is None:
                                            raise PortableFault(1, None)
                                        value_312 = value_311.get()
                                        value_313 = local_t2p_l2801_c641143c4d_33
                                        value_314 = value_313
                                        if math.isnan(value_314):
                                            value_314 = 0
                                        elif math.isinf(value_314):
                                            value_314 = ((1 << 64) - 1) if value_314 > 0 else 0
                                        else:
                                            value_314 = int(value_314)
                                        value_315 = int(value_314) & ((1 << 64) - 1)
                                        if value_315 < 0 or value_315 >= len(value_312.cells):
                                            raise PortableFault(1, None)
                                        value_316 = value_312.cells[value_315].get()
                                        value_317 = _storage._copy_722c8d56560652(value_316, False)
                                        if value_303 is not None:
                                            raise value_303
                                        if value_310 < 0 or value_310 >= len(value_304.cells):
                                            raise PortableFault(1, None)
                                        value_304.cells[value_310].value = _storage._store_722c8d56560652(value_304.cells[value_310].value, value_317)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_318 = local_t2p_l2799_5083a3a16b_25
                                        value_319 = value_318 - 1.0
                                        local_t2p_l2799_5083a3a16b_25 = value_319
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_320 = local_t2p_l2801_c641143c4d_33
                                        value_321 = value_320 - 1.0
                                        local_t2p_l2801_c641143c4d_33 = value_321
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_322 = local_t2p_l2796_53cb465322_10
                                        value_323 = value_322 - 1.0
                                        local_t2p_l2796_53cb465322_10 = value_323
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_324 = local_t2p_l2796_53cb465322_10
                                        value_325 = value_324 == 0.0
                                        if value_325:
                                            def value_326():
                                                nonlocal local_t2p_l2796_53cb465322_10, local_t2p_l2797_785b1071ba_12, local_t2p_l2799_5083a3a16b_25, local_t2p_l2800_89ff6f3a56_28, local_t2p_l2801_c641143c4d_33, local_t2p_l2802_7dd8cf4d89_55, local_t2p_l2803_0569d49b4d_63, local_t2p_l2804_adede86484_67, local_t2p_l2805_e6992b8e8d_68, local_t2p_l2806_5ddb714e46_154
                                                try:
                                                    local_t2p_l2802_7dd8cf4d89_55 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_326()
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
                        _stmt_stack.append([])
                        try:
                            value_327 = local_t2p_l2802_7dd8cf4d89_55
                            value_328 = value_327 != 0.0
                            if value_328:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_329 = local_t2p_l2803_0569d49b4d_63
                            value_330 = value_329 + 1.0
                            local_t2p_l2803_0569d49b4d_63 = value_330
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_331 = None
                            try:
                                value_333 = local_t2p_l2790_2097b847f2_0.get()
                                if value_333 is None:
                                    raise PortableFault(1, None)
                                value_334 = value_333.get()
                                value_332 = value_334
                            except PortableFault as value_335:
                                value_331 = value_335
                                value_332 = None
                            value_336 = local_t2p_l2803_0569d49b4d_63
                            if value_331 is not None:
                                raise value_331
                            value_332._cell(7).value = value_336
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
            _stmt_stack.append([])
            try:
                value_337 = local_t2p_l2802_7dd8cf4d89_55
                value_338 = value_337 == 1.0
                if value_338:
                    _stmt_stack.append([])
                    try:
                        value_339 = local_t2p_l2797_785b1071ba_12
                        value_340 = value_339 > 0.0
                        if value_340:
                            _stmt_stack.append([])
                            try:
                                value_341 = local_t2p_l2798_e115780eee_20.get()
                                _stmt_stack[-1].append(value_341)
                                value_342 = _Cell(value_341)
                                _stmt_stack[-1].append(value_342)
                                value_343 = _Cell(0.0)
                                _stmt_stack[-1].append(value_343)
                                value_344 = local_t2p_l2795_9ff50ed9f5_8.get()
                                _stmt_stack[-1].append(value_344)
                                value_345 = _Cell(value_344)
                                _stmt_stack[-1].append(value_345)
                                value_346 = local_t2p_l2799_5083a3a16b_25
                                value_347 = local_t2p_l2797_785b1071ba_12
                                value_348 = value_347 - 1.0
                                value_349 = value_346 - value_348
                                value_350 = _Cell(value_349)
                                _stmt_stack[-1].append(value_350)
                                value_351 = local_t2p_l2797_785b1071ba_12
                                value_352 = _Cell(value_351)
                                _stmt_stack[-1].append(value_352)
                                value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_342, value_343, value_345, value_350, value_352)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    try:
                        value_354 = local_t2p_l2799_5083a3a16b_25
                        value_355 = local_t2p_l2796_53cb465322_10
                        value_356 = value_354 - value_355
                        local_t2p_l2799_5083a3a16b_25 = value_356
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_357 = local_t2p_l2801_c641143c4d_33
                        value_358 = local_t2p_l2796_53cb465322_10
                        value_359 = value_357 - value_358
                        local_t2p_l2801_c641143c4d_33 = value_359
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_360 = local_t2p_l2795_9ff50ed9f5_8.get()
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = local_t2p_l2801_c641143c4d_33
                        value_363 = value_362 + 1.0
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = local_t2p_l2795_9ff50ed9f5_8.get()
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = local_t2p_l2799_5083a3a16b_25
                        value_368 = value_367 + 1.0
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = local_t2p_l2796_53cb465322_10
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, value_361, value_364, value_366, value_369, value_371)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_373 = None
                        try:
                            value_375 = local_t2p_l2795_9ff50ed9f5_8.get()
                            if value_375 is None:
                                raise PortableFault(1, None)
                            value_376 = value_375.get()
                            value_374 = value_376
                        except PortableFault as value_377:
                            value_373 = value_377
                            value_374 = None
                        value_378 = local_t2p_l2799_5083a3a16b_25
                        value_379 = value_378
                        if math.isnan(value_379):
                            value_379 = 0
                        elif math.isinf(value_379):
                            value_379 = ((1 << 64) - 1) if value_379 > 0 else 0
                        else:
                            value_379 = int(value_379)
                        value_380 = int(value_379) & ((1 << 64) - 1)
                        value_381 = local_t2p_l2798_e115780eee_20.get()
                        if value_381 is None:
                            raise PortableFault(1, None)
                        value_382 = value_381.get()
                        value_383 = local_t2p_l2800_89ff6f3a56_28
                        value_384 = value_383
                        if math.isnan(value_384):
                            value_384 = 0
                        elif math.isinf(value_384):
                            value_384 = ((1 << 64) - 1) if value_384 > 0 else 0
                        else:
                            value_384 = int(value_384)
                        value_385 = int(value_384) & ((1 << 64) - 1)
                        if value_385 < 0 or value_385 >= len(value_382.cells):
                            raise PortableFault(1, None)
                        value_386 = value_382.cells[value_385].get()
                        value_387 = _storage._copy_722c8d56560652(value_386, False)
                        if value_373 is not None:
                            raise value_373
                        if value_380 < 0 or value_380 >= len(value_374.cells):
                            raise PortableFault(1, None)
                        value_374.cells[value_380].value = _storage._store_722c8d56560652(value_374.cells[value_380].value, value_387)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360 = False
def fn_t2p_rt_core_ts_sortWork_228014____a0c8607360(state, local_t2p_l2826_4d5ee6d41e_0, local_t2p_l2827_437ffdb266_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortWork_228014____a0c8607360"
    global _linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360, unit_51fda80c043a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_sortWork_228014____a0c8607360 = True
    with state._heap.frame(state, (local_t2p_l2826_4d5ee6d41e_0, local_t2p_l2827_437ffdb266_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2826_4d5ee6d41e_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                local_t2p_l2828_43e9d7cc39_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2828_43e9d7cc39_7
                value_10 = value_9 < 2.0
                if value_10:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2826_4d5ee6d41e_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l2827_437ffdb266_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2828_43e9d7cc39_7
                        with _roots.heap.scope_context:
                            try:
                                value_15 = _Vector([], 0)
                                local_t2p_l2829_46c3f3d9ea_15 = _roots.bind(_Cell(value_15))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_17 = _roots.keep(local_t2p_l2829_46c3f3d9ea_15)
                            value_18 = value_17
                        with _roots.heap.scope_context:
                            try:
                                value_19 = _Vector([], 0)
                                local_t2p_l2830_06e9b8a91d_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l2830_06e9b8a91d_19)
                            value_22 = value_21
                        with _roots.heap.scope_context:
                            try:
                                value_23 = _Vector([], 0)
                                local_t2p_l2831_ff698e289d_23 = _roots.bind(_Cell(value_23))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = _roots.keep(local_t2p_l2831_ff698e289d_23)
                            value_26 = value_25
                        value_27 = state.global_t2p_rt_core_ts_sortMinGallop_215422____6b4c42a015.get()
                        value_28 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SortState_215174____0a05f87d1b(value_11, value_13, value_14, value_18, value_22, value_26, 0.0, value_27))
                        local_t2p_l2832_bc805943a5_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l2832_bc805943a5_28)
                    value_31 = value_30
                local_t2p_l2833_48273588a6_31 = _roots.bind(_Cell(value_31))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l2828_43e9d7cc39_7
                value_34 = value_33 <= 15.0
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2833_48273588a6_31.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(0.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(0.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2828_43e9d7cc39_7
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5(state, value_36, value_37, value_38, value_40)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                local_t2p_l2834_9e271826bf_41 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l2828_43e9d7cc39_7
                        value_44 = local_t2p_l2834_9e271826bf_41
                        if value_44 == 0.0:
                            value_45 = float('nan') if value_43 == 0.0 or math.isnan(value_43) else math.copysign(float('inf'), value_43 * math.copysign(1.0, value_44))
                        else:
                            value_45 = value_43 / value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_46)
                        value_48 = value_47 >= 64.0
                        value_49 = value_48
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_49:
                        break
                    try:
                        try:
                            value_50 = local_t2p_l2834_9e271826bf_41
                            value_51 = value_50 * 2.0
                            local_t2p_l2834_9e271826bf_41 = value_51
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
            try:
                local_t2p_l2835_b54cb63013_51 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2836_8b350e58bf_52 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = local_t2p_l2828_43e9d7cc39_7
                local_t2p_l2837_08f82a80b7_54 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_56 = local_t2p_l2837_08f82a80b7_54
                        value_57 = value_56 != 0.0
                        value_58 = value_57
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_58:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l2833_48273588a6_31.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l2836_8b350e58bf_52
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l2836_8b350e58bf_52
                            value_64 = local_t2p_l2837_08f82a80b7_54
                            value_65 = value_63 + value_64
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3(state, value_60, value_62, value_66)
                            local_t2p_l2838_670635f262_67 = value_67
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_69 = local_t2p_l2835_b54cb63013_51
                            value_70 = local_t2p_l2828_43e9d7cc39_7
                            value_71 = value_69 + value_70
                            local_t2p_l2835_b54cb63013_51 = value_71
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_72 = local_t2p_l2835_b54cb63013_51
                            value_73 = local_t2p_l2834_9e271826bf_41
                            if value_73 == 0.0:
                                value_74 = float('nan') if value_72 == 0.0 or math.isnan(value_72) else math.copysign(float('inf'), value_72 * math.copysign(1.0, value_73))
                            else:
                                value_74 = value_72 / value_73
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_75)
                            local_t2p_l2839_c79ffa820d_76 = value_76
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_78 = local_t2p_l2835_b54cb63013_51
                            value_79 = local_t2p_l2839_c79ffa820d_76
                            value_80 = local_t2p_l2834_9e271826bf_41
                            value_81 = value_79 * value_80
                            value_82 = value_78 - value_81
                            local_t2p_l2835_b54cb63013_51 = value_82
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l2838_670635f262_67
                            value_84 = local_t2p_l2839_c79ffa820d_76
                            value_85 = value_83 < value_84
                            if value_85:
                                try:
                                    value_86 = local_t2p_l2839_c79ffa820d_76
                                    local_t2p_l2840_81ff64ef66_86 = value_86
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l2837_08f82a80b7_54
                                    value_89 = local_t2p_l2840_81ff64ef66_86
                                    value_90 = value_88 < value_89
                                    if value_90:
                                        def value_91():
                                            nonlocal local_t2p_l2828_43e9d7cc39_7, local_t2p_l2834_9e271826bf_41, local_t2p_l2835_b54cb63013_51, local_t2p_l2836_8b350e58bf_52, local_t2p_l2837_08f82a80b7_54, local_t2p_l2838_670635f262_67, local_t2p_l2839_c79ffa820d_76, local_t2p_l2840_81ff64ef66_86
                                            try:
                                                value_92 = local_t2p_l2837_08f82a80b7_54
                                                local_t2p_l2840_81ff64ef66_86 = value_92
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_91()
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
                                    value_93 = local_t2p_l2833_48273588a6_31.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l2836_8b350e58bf_52
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l2836_8b350e58bf_52
                                    value_98 = local_t2p_l2838_670635f262_67
                                    value_99 = value_97 + value_98
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l2836_8b350e58bf_52
                                    value_102 = local_t2p_l2840_81ff64ef66_86
                                    value_103 = value_101 + value_102
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5(state, value_94, value_96, value_100, value_104)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_106 = local_t2p_l2840_81ff64ef66_86
                                    local_t2p_l2838_670635f262_67 = value_106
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
                            value_107 = local_t2p_l2833_48273588a6_31.get()
                            _stmt_stack[-1].append(value_107)
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = (value_108._fields[6].get() if value_108._addressed & (1 << 6) else value_108._fields[6])
                            value_110 = value_109 > 0.0
                            if value_110:
                                try:
                                    value_111 = local_t2p_l2833_48273588a6_31.get()
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    value_113 = (value_112._fields[6].get() if value_112._addressed & (1 << 6) else value_112._fields[6])
                                    value_114 = value_113 - 1.0
                                    local_t2p_l2841_db0f8ef34d_114 = value_114
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l2833_48273588a6_31.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l2833_48273588a6_31.get()
                                    _stmt_stack[-1].append(value_118)
                                    if value_118 is None:
                                        raise PortableFault(1, None)
                                    value_119 = value_118.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = (value_119._fields[3].get() if value_119._addressed & (1 << 3) else value_119._fields[3])
                                    _stmt_stack[-1].append(value_120)
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = local_t2p_l2841_db0f8ef34d_114
                                    value_123 = value_122
                                    if math.isnan(value_123):
                                        value_123 = 0
                                    elif math.isinf(value_123):
                                        value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                    else:
                                        value_123 = int(value_123)
                                    value_124 = int(value_123) & ((1 << 64) - 1)
                                    if value_124 < 0 or value_124 >= len(value_121.cells):
                                        raise PortableFault(1, None)
                                    value_125 = value_121.cells[value_124].get()
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l2833_48273588a6_31.get()
                                    _stmt_stack[-1].append(value_127)
                                    if value_127 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_127.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = (value_128._fields[4].get() if value_128._addressed & (1 << 4) else value_128._fields[4])
                                    _stmt_stack[-1].append(value_129)
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = local_t2p_l2841_db0f8ef34d_114
                                    value_132 = value_131
                                    if math.isnan(value_132):
                                        value_132 = 0
                                    elif math.isinf(value_132):
                                        value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                    else:
                                        value_132 = int(value_132)
                                    value_133 = int(value_132) & ((1 << 64) - 1)
                                    if value_133 < 0 or value_133 >= len(value_130.cells):
                                        raise PortableFault(1, None)
                                    value_134 = value_130.cells[value_133].get()
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l2838_670635f262_67
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sortPower_227664____e7c1627241(state, value_117, value_126, value_135, value_137)
                                    local_t2p_l2842_8fdfd07cf8_138 = value_138
                                except (_Return, _Thrown) as _stmt_error:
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
                                    while True:
                                        try:
                                            value_140 = local_t2p_l2833_48273588a6_31.get()
                                            if value_140 is None:
                                                raise PortableFault(1, None)
                                            value_141 = value_140.get()
                                            value_142 = (value_141._fields[6].get() if value_141._addressed & (1 << 6) else value_141._fields[6])
                                            value_143 = value_142 > 1.0
                                            value_144 = value_143
                                            if value_143:
                                                value_145 = local_t2p_l2833_48273588a6_31.get()
                                                if value_145 is None:
                                                    raise PortableFault(1, None)
                                                value_146 = value_145.get()
                                                value_147 = (value_146._fields[5].get() if value_146._addressed & (1 << 5) else value_146._fields[5])
                                                if value_147 is None:
                                                    raise PortableFault(1, None)
                                                value_148 = value_147.get()
                                                value_149 = local_t2p_l2833_48273588a6_31.get()
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                value_151 = (value_150._fields[6].get() if value_150._addressed & (1 << 6) else value_150._fields[6])
                                                value_152 = value_151 - 2.0
                                                value_153 = value_152
                                                if math.isnan(value_153):
                                                    value_153 = 0
                                                elif math.isinf(value_153):
                                                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                                else:
                                                    value_153 = int(value_153)
                                                value_154 = int(value_153) & ((1 << 64) - 1)
                                                if value_154 < 0 or value_154 >= len(value_148.cells):
                                                    raise PortableFault(1, None)
                                                value_155 = value_148.cells[value_154].get()
                                                value_156 = local_t2p_l2842_8fdfd07cf8_138
                                                value_157 = value_155 > value_156
                                                value_144 = value_157
                                            value_158 = value_144
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_158:
                                            break
                                        try:
                                            def value_159():
                                                nonlocal local_t2p_l2828_43e9d7cc39_7, local_t2p_l2834_9e271826bf_41, local_t2p_l2835_b54cb63013_51, local_t2p_l2836_8b350e58bf_52, local_t2p_l2837_08f82a80b7_54, local_t2p_l2838_670635f262_67, local_t2p_l2839_c79ffa820d_76, local_t2p_l2841_db0f8ef34d_114, local_t2p_l2842_8fdfd07cf8_138
                                                with _roots.heap.statement_context:
                                                    value_160 = local_t2p_l2833_48273588a6_31.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = local_t2p_l2833_48273588a6_31.get()
                                                    _stmt_stack[-1].append(value_162)
                                                    if value_162 is None:
                                                        raise PortableFault(1, None)
                                                    value_163 = value_162.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = (value_163._fields[6].get() if value_163._addressed & (1 << 6) else value_163._fields[6])
                                                    value_165 = value_164 - 2.0
                                                    value_166 = _Cell(value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = unit_de618a50001c.fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7(state, value_161, value_166)
                                            value_159()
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
                                    value_168 = None
                                    try:
                                        value_170 = local_t2p_l2833_48273588a6_31.get()
                                        if value_170 is None:
                                            raise PortableFault(1, None)
                                        value_171 = value_170.get()
                                        value_172 = (value_171._fields[5].get() if value_171._addressed & (1 << 5) else value_171._fields[5])
                                        if value_172 is None:
                                            raise PortableFault(1, None)
                                        value_173 = value_172.get()
                                        value_169 = value_173
                                    except PortableFault as value_174:
                                        value_168 = value_174
                                        value_169 = None
                                    value_175 = local_t2p_l2833_48273588a6_31.get()
                                    if value_175 is None:
                                        raise PortableFault(1, None)
                                    value_176 = value_175.get()
                                    value_177 = (value_176._fields[6].get() if value_176._addressed & (1 << 6) else value_176._fields[6])
                                    value_178 = value_177 - 1.0
                                    value_179 = value_178
                                    if math.isnan(value_179):
                                        value_179 = 0
                                    elif math.isinf(value_179):
                                        value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                    else:
                                        value_179 = int(value_179)
                                    value_180 = int(value_179) & ((1 << 64) - 1)
                                    value_181 = local_t2p_l2842_8fdfd07cf8_138
                                    if value_168 is not None:
                                        raise value_168
                                    if value_180 < 0 or value_180 >= len(value_169.cells):
                                        raise PortableFault(1, None)
                                    value_169.cells[value_180].value = value_181
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_182 = local_t2p_l2833_48273588a6_31.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l2836_8b350e58bf_52
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l2838_670635f262_67
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_sortPushRun_227285____e2d51e46dd(state, value_183, value_185, value_187)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_189 = local_t2p_l2836_8b350e58bf_52
                            value_190 = local_t2p_l2838_670635f262_67
                            value_191 = value_189 + value_190
                            local_t2p_l2836_8b350e58bf_52 = value_191
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_192 = local_t2p_l2837_08f82a80b7_54
                            value_193 = local_t2p_l2838_670635f262_67
                            value_194 = value_192 - value_193
                            local_t2p_l2837_08f82a80b7_54 = value_194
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
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_195 = local_t2p_l2833_48273588a6_31.get()
                        if value_195 is None:
                            raise PortableFault(1, None)
                        value_196 = value_195.get()
                        value_197 = (value_196._fields[6].get() if value_196._addressed & (1 << 6) else value_196._fields[6])
                        value_198 = value_197 > 1.0
                        value_199 = value_198
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_199:
                        break
                    try:
                        try:
                            value_200 = local_t2p_l2833_48273588a6_31.get()
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            value_202 = (value_201._fields[6].get() if value_201._addressed & (1 << 6) else value_201._fields[6])
                            value_203 = value_202 - 2.0
                            local_t2p_l2843_3e13e3fdcc_203 = value_203
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_205 = local_t2p_l2843_3e13e3fdcc_203
                            value_206 = value_205 > 0.0
                            value_207 = value_206
                            if value_206:
                                value_208 = local_t2p_l2833_48273588a6_31.get()
                                _stmt_stack[-1].append(value_208)
                                if value_208 is None:
                                    raise PortableFault(1, None)
                                value_209 = value_208.get()
                                _stmt_stack[-1].append(value_209)
                                value_210 = (value_209._fields[4].get() if value_209._addressed & (1 << 4) else value_209._fields[4])
                                _stmt_stack[-1].append(value_210)
                                if value_210 is None:
                                    raise PortableFault(1, None)
                                value_211 = value_210.get()
                                _stmt_stack[-1].append(value_211)
                                value_212 = local_t2p_l2843_3e13e3fdcc_203
                                value_213 = value_212 - 1.0
                                value_214 = value_213
                                if math.isnan(value_214):
                                    value_214 = 0
                                elif math.isinf(value_214):
                                    value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                                else:
                                    value_214 = int(value_214)
                                value_215 = int(value_214) & ((1 << 64) - 1)
                                if value_215 < 0 or value_215 >= len(value_211.cells):
                                    raise PortableFault(1, None)
                                value_216 = value_211.cells[value_215].get()
                                value_217 = local_t2p_l2833_48273588a6_31.get()
                                _stmt_stack[-1].append(value_217)
                                if value_217 is None:
                                    raise PortableFault(1, None)
                                value_218 = value_217.get()
                                _stmt_stack[-1].append(value_218)
                                value_219 = (value_218._fields[4].get() if value_218._addressed & (1 << 4) else value_218._fields[4])
                                _stmt_stack[-1].append(value_219)
                                if value_219 is None:
                                    raise PortableFault(1, None)
                                value_220 = value_219.get()
                                _stmt_stack[-1].append(value_220)
                                value_221 = local_t2p_l2843_3e13e3fdcc_203
                                value_222 = value_221 + 1.0
                                value_223 = value_222
                                if math.isnan(value_223):
                                    value_223 = 0
                                elif math.isinf(value_223):
                                    value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                                else:
                                    value_223 = int(value_223)
                                value_224 = int(value_223) & ((1 << 64) - 1)
                                if value_224 < 0 or value_224 >= len(value_220.cells):
                                    raise PortableFault(1, None)
                                value_225 = value_220.cells[value_224].get()
                                value_226 = value_216 < value_225
                                value_207 = value_226
                            if value_207:
                                try:
                                    value_227 = local_t2p_l2843_3e13e3fdcc_203
                                    value_228 = value_227 - 1.0
                                    local_t2p_l2843_3e13e3fdcc_203 = value_228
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
                            value_229 = local_t2p_l2833_48273588a6_31.get()
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l2843_3e13e3fdcc_203
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_de618a50001c.fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7(state, value_230, value_232)
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0 = False
def fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0(state):
    "Generated function: fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0"
    global _linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsProxyGlobal_264741____1bfdf9f2a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 != 0
                if value_3:
                    try:
                        value_4 = state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74.get()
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
                value_6 = _Cell("Proxy")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(2.0)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyCallWithoutNew_26445_94046516c2), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_proxyCreateWithTarget_264_969960b02d), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6(state, value_6, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3194_6a413ece88_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3194_6a413ece88_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3194_6a413ece88_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l3194_6a413ece88_14
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("revocable")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("revocable")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(2.0)
                        _stmt_stack[-1].append(value_24)
                        def value_25():
                            def invoke(argument0, argument1):
                                return unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_25()
                            return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyRevocable_263819____0aa41cbf3a), (state, ))
                        value_26 = _roots.keep(value_25())
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_23, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_21, value_22, value_29, value_30, value_31, value_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l3194_6a413ece88_14
                        if value_34.tag != 7:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("Proxy")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_36, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l3194_6a413ece88_14
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_proxyGlobalCache_264680___cceee3ca74.value, value_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l3194_6a413ece88_14
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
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

_linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66 = False
def fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, local_t2p_l3210_afda40da82_0, local_t2p_l3211_90eb69b7e1_1, local_t2p_l3212_dd6f0d125a_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_install_271002____d5b91c5c66"
    global _linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_install_271002____d5b91c5c66 = True
    with state._heap.frame(state, (local_t2p_l3210_afda40da82_0, local_t2p_l3211_90eb69b7e1_1, local_t2p_l3212_dd6f0d125a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3210_afda40da82_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3211_90eb69b7e1_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3211_90eb69b7e1_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3212_dd6f0d125a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_5, value_7, value_13, value_14, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451 = False
def fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451 = True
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
                value_3 = _Cell("length")
                _stmt_stack[-1].append(value_3)
                value_4 = 0.0
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff = False
def fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272295____e2572fa8ff = True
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
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e = False
def fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e = True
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
                value_3 = _Cell("unshift")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e = False
def fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e = True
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
                value_3 = _Cell("includes")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba = False
def fn_t2p_rt_core_ts_t2p_top_275265____039f034eba(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275265____039f034eba"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275265____039f034eba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("replaceAll")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringReplaceAll_178189___2b294500af), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16 = False
def fn_t2p_rt_core_ts_t2p_top_275322____b484626a16(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275322____b484626a16"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275322____b484626a16 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("match")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringMatch_178797____c10615c959(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringMatch_178797____c10615c959, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringMatch_178797____c10615c959), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d = False
def fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_276336____6a22954c4d = True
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
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386 = False
def fn_t2p_rt_core_ts_t2p_top_276416____a65b513386(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276416____a65b513386"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_276416____a65b513386 = True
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
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56 = False
def fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56(state, local_t2p_l3261_f34926ec41_0, local_t2p_l3262_f0e64142cb_1):
    "Generated function: fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56"
    global _linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_mapIteratorNext_282015____c5f43add56 = True
    with state._heap.frame(state, (local_t2p_l3261_f34926ec41_0, local_t2p_l3262_f0e64142cb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3261_f34926ec41_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Map")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b = False
def fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b(state, local_t2p_l3263_280108fc7f_0, local_t2p_l3264_8a226ad5bb_1):
    "Generated function: fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b"
    global _linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setIteratorNext_282117____2096ebc18b = True
    with state._heap.frame(state, (local_t2p_l3263_280108fc7f_0, local_t2p_l3264_8a226ad5bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3263_280108fc7f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Set")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da = False
def fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, local_t2p_l3302_0fb35d07b8_0, local_t2p_l3303_ce5fb1c96b_1):
    "Generated function: fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da"
    global _linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da = True
    with state._heap.frame(state, (local_t2p_l3302_0fb35d07b8_0, local_t2p_l3303_ce5fb1c96b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3302_0fb35d07b8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l3302_0fb35d07b8_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = local_t2p_l3303_ce5fb1c96b_1.get()
                        value_9 = value_8
                        if math.isnan(value_9):
                            value_9 = 0
                        elif math.isinf(value_9):
                            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                        else:
                            value_9 = int(value_9)
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        if value_10 < 0 or value_10 >= len(value_7):
                            raise PortableFault(1, None)
                        value_11 = value_7[value_10]
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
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
                value_14 = local_t2p_l3302_0fb35d07b8_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 7
                if value_16:
                    with _roots.heap.scope_context:
                        try:
                            value_17 = local_t2p_l3302_0fb35d07b8_0.get()
                            if value_17.tag != 7:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
                            value_21 = _storage._copy_bd2038ed2e069f(value_20, False)
                            local_t2p_l3304_8f1b7861fd_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l3304_8f1b7861fd_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l3304_8f1b7861fd_21
                            value_24 = _storage._read_tag_bd2038ed2e069f(value_23, _roots.operands[-1])
                            value_25 = value_24 == 26
                            if value_25:
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = local_t2p_l3304_8f1b7861fd_21
                                        if value_26.tag != 26:
                                            raise PortableFault(1, None)
                                        value_27 = value_26._read(0)
                                        local_t2p_l3305_ec3a25ea52_27 = value_27
                                        _roots.scopes[-1].append(local_t2p_l3305_ec3a25ea52_27)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_29 = None
                                        try:
                                            value_31 = local_t2p_l3305_ec3a25ea52_27
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_30 = value_32
                                        except PortableFault as value_33:
                                            value_29 = value_33
                                            value_30 = None
                                        if value_29 is not None:
                                            raise value_29
                                        value_30._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_34 = local_t2p_l3305_ec3a25ea52_27
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell("value")
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, value_39)
                                        _stmt_stack[-1].append(value_40)
                                        local_t2p_l3306_19165e2f02_40 = value_40
                                        _roots.scopes[-1].append(local_t2p_l3306_19165e2f02_40)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_42 = None
                                        try:
                                            value_44 = local_t2p_l3305_ec3a25ea52_27
                                            if value_44 is None:
                                                raise PortableFault(1, None)
                                            value_45 = value_44.get()
                                            value_43 = value_45
                                        except PortableFault as value_46:
                                            value_42 = value_46
                                            value_43 = None
                                        if value_42 is not None:
                                            raise value_42
                                        value_43._cell(3).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_47 = local_t2p_l3306_19165e2f02_40
                                        value_48 = _storage._copy_722c8d56560652(value_47, False)
                                        _roots.operands[0].append(value_48)
                                        return value_48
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
                            value_49 = local_t2p_l3304_8f1b7861fd_21
                            value_50 = _storage._read_tag_bd2038ed2e069f(value_49, _roots.operands[-1])
                            value_51 = value_50 == 3
                            if value_51:
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l3302_0fb35d07b8_0.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l3303_ce5fb1c96b_1.get()
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_54, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    _roots.operands[0].append(value_57)
                                    return value_57
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_58 = local_t2p_l3304_8f1b7861fd_21
                            value_59 = _storage._read_tag_bd2038ed2e069f(value_58, _roots.operands[-1])
                            value_60 = value_59 == 17
                            if value_60:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_61 = local_t2p_l3304_8f1b7861fd_21
                                            if value_61.tag != 17:
                                                raise PortableFault(1, None)
                                            value_62 = value_61._read(0)
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62.get()
                                            value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64.get()
                                            value_66 = local_t2p_l3303_ce5fb1c96b_1.get()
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
                                            value_70 = _storage._copy_722c8d56560652(value_69, False)
                                            value_71 = _Cell(value_70)
                                            value_72 = local_t2p_l3304_8f1b7861fd_21
                                            if value_72.tag != 17:
                                                raise PortableFault(1, None)
                                            value_73 = value_72._read(0)
                                            if value_73 is None:
                                                raise PortableFault(1, None)
                                            value_74 = value_73.get()
                                            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            value_77 = local_t2p_l3303_ce5fb1c96b_1.get()
                                            value_78 = value_77
                                            if math.isnan(value_78):
                                                value_78 = 0
                                            elif math.isinf(value_78):
                                                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                            else:
                                                value_78 = int(value_78)
                                            value_79 = int(value_78) & ((1 << 64) - 1)
                                            if value_79 < 0 or value_79 >= len(value_76.cells):
                                                raise PortableFault(1, None)
                                            value_80 = value_76.cells[value_79].get()
                                            value_81 = _storage._copy_722c8d56560652(value_80, False)
                                            value_82 = _Cell(value_81)
                                            value_83 = _Vector([value_71, value_82], 2)
                                            local_t2p_l3307_40083859ad_83 = _roots.bind(_Cell(value_83))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_85 = _roots.keep(local_t2p_l3307_40083859ad_83)
                                        value_86 = value_85
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    _roots.operands[0].append(value_88)
                                    return value_88
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_89 = local_t2p_l3304_8f1b7861fd_21
                            value_90 = _storage._read_tag_bd2038ed2e069f(value_89, _roots.operands[-1])
                            value_91 = value_90 == 18
                            if value_91:
                                try:
                                    value_92 = local_t2p_l3304_8f1b7861fd_21
                                    if value_92.tag != 18:
                                        raise PortableFault(1, None)
                                    value_93 = value_92._read(0)
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.get()
                                    value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_96 = value_95.get()
                                    value_97 = local_t2p_l3303_ce5fb1c96b_1.get()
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
                                    value_101 = _storage._copy_722c8d56560652(value_100, False)
                                    _roots.operands[0].append(value_101)
                                    return value_101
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
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_102)
                return value_102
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

_linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4 = False
def fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4(state, local_t2p_l3366_581440afe5_0):
    "Generated function: fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4"
    global _linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionIteration_29762_3d0a5832c4 = True
    with state._heap.frame(state, (local_t2p_l3366_581440afe5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3366_581440afe5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("iterator")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3367_be212fd8c5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3367_be212fd8c5_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3367_be212fd8c5_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l3366_581440afe5_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                        value_17 = value_16 == 3
                        value_18 = value_17
                        if not value_17:
                            value_19 = local_t2p_l3366_581440afe5_0.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                            value_21 = value_20 == 2
                            value_18 = value_21
                        if value_18:
                            value_23 = local_t2p_l3366_581440afe5_0.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_25)
                            value_27 = value_26 + " "
                            value_28 = local_t2p_l3366_581440afe5_0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_30)
                            value_32 = value_27 + value_31
                            value_22 = value_32
                        else:
                            value_33 = local_t2p_l3366_581440afe5_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _storage._copy_722c8d56560652(value_33, False)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_35)
                            value_22 = value_36
                        local_t2p_l3368_dc984f49db_36 = value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l3368_dc984f49db_36
                        value_39 = value_38 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_40 = "" + value_39
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        _roots.operands[0].append(value_42)
                        return value_42
                    except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l3366_581440afe5_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3367_be212fd8c5_8
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsIterationFromMethod_285_314fd1724c(state, value_45, value_48)
                _stmt_stack[-1].append(value_49)
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45 = False
def fn_t2p_rt_core_ts_weakClass_302007____59555e9e45(state, local_t2p_l3411_f8a4dfd30d_0):
    "Generated function: fn_t2p_rt_core_ts_weakClass_302007____59555e9e45"
    global _linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakClass_302007____59555e9e45 = True
    with state._heap.frame(state, (local_t2p_l3411_f8a4dfd30d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3411_f8a4dfd30d_0.get()
                if value_2:
                    value_3 = "WeakSet"
                else:
                    value_3 = "WeakMap"
                local_t2p_l3412_b398baef69_3 = value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3412_b398baef69_3
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3411_f8a4dfd30d_0.get()
                if value_8:
                    def value_10():
                        def invoke(argument0, argument1):
                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_10()
                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45), (state, ))
                    value_11 = _roots.keep(value_10())
                    value_9 = value_11
                else:
                    def value_12():
                        def invoke(argument0, argument1):
                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_12()
                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakMapCall_301750____40ab958d71), (state, ))
                    value_13 = _roots.keep(value_12())
                    value_9 = value_13
                value_14 = _Cell(value_9)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3411_f8a4dfd30d_0.get()
                if value_15:
                    def value_17():
                        def invoke(argument0, argument1):
                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_17()
                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetConstruct_301639___7a49f179b6), (state, ))
                    value_18 = _roots.keep(value_17())
                    value_16 = value_18
                else:
                    def value_19():
                        def invoke(argument0, argument1):
                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221(state, _Cell(argument0), _Cell(argument1))
                        def clone():
                            return value_19()
                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_weakMapConstruct_301527___878cbb5221), (state, ))
                    value_20 = _roots.keep(value_19())
                    value_16 = value_20
                value_21 = _Cell(value_16)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_6, value_7, value_14, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3413_019533262e_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3413_019533262e_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l3414_fd6500aaad_30 = value_30
                _roots.scopes[-1].append(local_t2p_l3414_fd6500aaad_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = None
                try:
                    value_34 = local_t2p_l3414_fd6500aaad_30
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = local_t2p_l3412_b398baef69_3
                if value_32 is not None:
                    raise value_32
                value_33._cell(8).value = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l3413_019533262e_22
                value_39 = _storage._read_tag_722c8d56560652(value_38, _roots.operands[-1])
                value_40 = value_39 == 7
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l3413_019533262e_22
                        if value_41.tag != 7:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("prototype")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l3414_fd6500aaad_30
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, value_44, value_48, value_49, value_50, value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l3414_fd6500aaad_30
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("constructor")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l3413_019533262e_22
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_54, value_55, value_58, value_59, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l3411_f8a4dfd30d_0.get()
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l3414_fd6500aaad_30
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("add")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("add")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(1.0)
                        _stmt_stack[-1].append(value_68)
                        def value_69():
                            def invoke(argument0, argument1):
                                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_69()
                            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakAdd_296500____803cd32dfd), (state, ))
                        value_70 = _roots.keep(value_69())
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_67, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(True)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(True)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_65, value_66, value_73, value_74, value_75, value_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l3414_fd6500aaad_30
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("delete")
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("delete")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(1.0)
                        _stmt_stack[-1].append(value_82)
                        def value_83():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_83()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakSetDelete_297515____e68f5144a3), (state, ))
                        value_84 = _roots.keep(value_83())
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_81, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(True)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(True)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_79, value_80, value_87, value_88, value_89, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l3414_fd6500aaad_30
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("has")
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("has")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(1.0)
                        _stmt_stack[-1].append(value_96)
                        def value_97():
                            def invoke(argument0, argument1):
                                return unit_8bbb157562b1.fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_97()
                            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_weakSetHas_297405____58514f14a0), (state, ))
                        value_98 = _roots.keep(value_97())
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_95, value_96, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(True)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_93, value_94, value_101, value_102, value_103, value_104)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_106 = local_t2p_l3414_fd6500aaad_30
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("delete")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("delete")
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(1.0)
                        _stmt_stack[-1].append(value_110)
                        def value_111():
                            def invoke(argument0, argument1):
                                return unit_de618a50001c.fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_111()
                            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5), (state, ))
                        value_112 = _roots.keep(value_111())
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_109, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(False)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(True)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(True)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_107, value_108, value_115, value_116, value_117, value_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l3414_fd6500aaad_30
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("get")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("get")
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(1.0)
                        _stmt_stack[-1].append(value_124)
                        def value_125():
                            def invoke(argument0, argument1):
                                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_295448____95b850950c(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_125()
                            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_295448____95b850950c, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_weakGet_295448____95b850950c), (state, ))
                        value_126 = _roots.keep(value_125())
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_123, value_124, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(False)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(True)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(True)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_121, value_122, value_129, value_130, value_131, value_132)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l3414_fd6500aaad_30
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell("set")
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("set")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(2.0)
                        _stmt_stack[-1].append(value_138)
                        def value_139():
                            def invoke(argument0, argument1):
                                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_139()
                            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_weakSet_296404____3e16f468ee), (state, ))
                        value_140 = _roots.keep(value_139())
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_137, value_138, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(False)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(True)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(True)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_135, value_136, value_143, value_144, value_145, value_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_148 = local_t2p_l3414_fd6500aaad_30
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("has")
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("has")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(1.0)
                        _stmt_stack[-1].append(value_152)
                        def value_153():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_153()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac), (state, ))
                        value_154 = _roots.keep(value_153())
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_151, value_152, value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(True)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(True)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_149, value_150, value_157, value_158, value_159, value_160)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_162 = local_t2p_l3414_fd6500aaad_30
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l3412_b398baef69_3
                value_165 = value_164 + ".prototype"
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_163, value_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l3413_019533262e_22
                value_169 = _storage._read_tag_722c8d56560652(value_168, _roots.operands[-1])
                value_170 = value_169 == 7
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_171 = local_t2p_l3413_019533262e_22
                        if value_171.tag != 7:
                            raise PortableFault(1, None)
                        value_172 = value_171._read(0)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l3412_b398baef69_3
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_173, value_175)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_177 = local_t2p_l3413_019533262e_22
                value_178 = _storage._copy_722c8d56560652(value_177, False)
                _roots.operands[0].append(value_178)
                return value_178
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

_linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e = False
def fn_t2p_rt_core_ts_setSize_312387____e055f6767e(state, local_t2p_l3512_a2e7c0e192_0, local_t2p_l3513_0910ba6052_1):
    "Generated function: fn_t2p_rt_core_ts_setSize_312387____e055f6767e"
    global _linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setSize_312387____e055f6767e = True
    with state._heap.frame(state, (local_t2p_l3512_a2e7c0e192_0, local_t2p_l3513_0910ba6052_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3512_a2e7c0e192_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("size")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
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

_linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8 = False
def fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8(state, local_t2p_l3655_68ca2845a2_0, local_t2p_l3656_2b9d6fabb8_1):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsPrimordialGetOwnPropert_fb3a24f8a8 = True
    with state._heap.frame(state, (local_t2p_l3655_68ca2845a2_0, local_t2p_l3656_2b9d6fabb8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l3655_68ca2845a2_0.get()
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = local_t2p_l3656_2b9d6fabb8_1.get()
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_7, value_10], 2)
                        local_t2p_l3657_ea21d5970f_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l3657_ea21d5970f_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_4, value_15)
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

_linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538 = False
def fn_t2p_rt_core_ts_objectCreate_332935____a413ade538(state, local_t2p_l3698_33bfa3e7a8_0, local_t2p_l3699_4656f2df03_1):
    "Generated function: fn_t2p_rt_core_ts_objectCreate_332935____a413ade538"
    global _linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538, unit_51fda80c043a, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectCreate_332935____a413ade538 = True
    with state._heap.frame(state, (local_t2p_l3698_33bfa3e7a8_0, local_t2p_l3699_4656f2df03_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3699_4656f2df03_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3700_01e24e11b6_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3700_01e24e11b6_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3700_01e24e11b6_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3700_01e24e11b6_6
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 1
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Object prototype may only be an Object or null")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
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
                value_17 = local_t2p_l3700_01e24e11b6_6
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = value_22
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_23,))
                _stmt_stack[-1].append(value_24)
                local_t2p_l3701_cec40bec24_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3701_cec40bec24_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3699_4656f2df03_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l3702_87766ec3db_29 = value_29
                _roots.scopes[-1].append(local_t2p_l3702_87766ec3db_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l3702_87766ec3db_29
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 == 0
                if value_33:
                    value_35 = local_t2p_l3701_cec40bec24_24
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_34 = value_36
                else:
                    value_37 = local_t2p_l3701_cec40bec24_24
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l3702_87766ec3db_29
                    value_41 = _storage._copy_722c8d56560652(value_40, False)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959(state, value_39, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_34 = value_43
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7 = False
def fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, local_t2p_l3786_8e961de0fb_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7"
    global _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7 = True
    with state._heap.frame(state, (local_t2p_l3786_8e961de0fb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3786_8e961de0fb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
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
            try:
                value_5 = local_t2p_l3786_8e961de0fb_0.get()
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                local_t2p_l3787_c7d69650d6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3787_c7d69650d6_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3787_c7d69650d6_9
                value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                value_13 = value_12 == 1
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l3786_8e961de0fb_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3(state, value_16)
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
                value_18 = local_t2p_l3787_c7d69650d6_9
                value_19 = _storage._read_tag_bd2038ed2e069f(value_18, _roots.operands[-1])
                value_20 = value_19 == 16
                if value_20:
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
                value_21 = local_t2p_l3787_c7d69650d6_9
                value_22 = _storage._read_tag_bd2038ed2e069f(value_21, _roots.operands[-1])
                value_23 = value_22 == 35
                if value_23:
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
                value_24 = local_t2p_l3787_c7d69650d6_9
                value_25 = _storage._read_tag_bd2038ed2e069f(value_24, _roots.operands[-1])
                value_26 = value_25 == 36
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("t2p: Window named-property integrity needs its document protocol")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l3787_c7d69650d6_9
                value_30 = _storage._read_tag_bd2038ed2e069f(value_29, _roots.operands[-1])
                value_31 = value_30 == 32
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("t2p: preventing extensions needs the original native host-object protocol")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_32)
                        _stmt_stack[-1].append(value_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l3787_c7d69650d6_9
                value_35 = _storage._read_tag_bd2038ed2e069f(value_34, _roots.operands[-1])
                value_36 = value_35 == 33
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = _Cell("t2p: preventing extensions of a byte view is not translated yet")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_37)
                        _stmt_stack[-1].append(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_39 = None
                try:
                    value_41 = local_t2p_l3786_8e961de0fb_0.get()
                    if value_41.tag != 7:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    value_40 = value_43
                except PortableFault as value_44:
                    value_39 = value_44
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(9).value = False
            finally:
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

_linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb = False
def fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb(state, local_t2p_l3815_061a7e1381_0, local_t2p_l3816_4c6bffbc8e_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb"
    global _linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb = True
    with state._heap.frame(state, (local_t2p_l3815_061a7e1381_0, local_t2p_l3816_4c6bffbc8e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3816_4c6bffbc8e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d(state, value_7, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698 = False
def fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, local_t2p_l3985_939d089c10_0, local_t2p_l3986_4c2f0f7598_1, local_t2p_l3987_2b3ccfb867_2):
    "Generated function: fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698"
    global _linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698 = True
    with state._heap.frame(state, (local_t2p_l3985_939d089c10_0, local_t2p_l3986_4c2f0f7598_1, local_t2p_l3987_2b3ccfb867_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3986_4c2f0f7598_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3988_cbc3aed77e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3988_cbc3aed77e_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3987_2b3ccfb867_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3989_04040d5027_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3989_04040d5027_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3988_cbc3aed77e_7
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 8
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l3989_04040d5027_12
                    value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                    value_20 = value_19 == 8
                    value_17 = value_20
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3985_939d089c10_0.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l3988_cbc3aed77e_7
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l3989_04040d5027_12
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, value_22, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l3988_cbc3aed77e_7
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_32)
                local_t2p_l3990_3d98eaecdf_33 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l3989_04040d5027_12
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_37)
                local_t2p_l3991_efba53eae9_38 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l3985_939d089c10_0.get()
                value_41 = value_40 == "Sub"
                if value_41:
                    try:
                        value_42 = local_t2p_l3990_3d98eaecdf_33
                        value_43 = local_t2p_l3991_efba53eae9_38
                        value_44 = value_42 - value_43
                        value_45 = value_44
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
                        _roots.operands[0].append(value_46)
                        return value_46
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
                value_47 = local_t2p_l3985_939d089c10_0.get()
                value_48 = value_47 == "Mul"
                if value_48:
                    try:
                        value_49 = local_t2p_l3990_3d98eaecdf_33
                        value_50 = local_t2p_l3991_efba53eae9_38
                        value_51 = value_49 * value_50
                        value_52 = value_51
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
                        _roots.operands[0].append(value_53)
                        return value_53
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
                value_54 = local_t2p_l3985_939d089c10_0.get()
                value_55 = value_54 == "Div"
                if value_55:
                    try:
                        value_56 = local_t2p_l3990_3d98eaecdf_33
                        value_57 = local_t2p_l3991_efba53eae9_38
                        if value_57 == 0.0:
                            value_58 = float('nan') if value_56 == 0.0 or math.isnan(value_56) else math.copysign(float('inf'), value_56 * math.copysign(1.0, value_57))
                        else:
                            value_58 = value_56 / value_57
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                        _roots.operands[0].append(value_60)
                        return value_60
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
                value_61 = local_t2p_l3990_3d98eaecdf_33
                value_62 = local_t2p_l3991_efba53eae9_38
                if value_62 == 0.0:
                    value_63 = float('nan')
                else:
                    try:
                        value_63 = math.fmod(value_61, value_62)
                    except ValueError:
                        value_63 = float('nan')
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                _roots.operands[0].append(value_65)
                return value_65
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

_linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3 = False
def fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3(state, local_t2p_l4059_9db3ad12ef_0, local_t2p_l4060_46f81bb8cd_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3"
    global _linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3 = True
    with state._heap.frame(state, (local_t2p_l4059_9db3ad12ef_0, local_t2p_l4060_46f81bb8cd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l4059_9db3ad12ef_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l4061_953f86cb60_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l4061_953f86cb60_6)
                    value_9 = value_8
                local_t2p_l4062_39dff84051_9 = value_9
                _roots.scopes[-1].append(local_t2p_l4062_39dff84051_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4063_58c8096e68_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l4063_58c8096e68_10
                        value_13 = local_t2p_l4062_39dff84051_9
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = len(value_14.cells)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = float(value_16)
                        value_18 = value_12 < value_17
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l4062_39dff84051_9
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l4063_58c8096e68_10
                            value_23 = value_22
                            if math.isnan(value_23):
                                value_23 = 0
                            elif math.isinf(value_23):
                                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                            else:
                                value_23 = int(value_23)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            if value_24 < 0 or value_24 >= len(value_21.cells):
                                raise PortableFault(1, None)
                            value_25 = value_21.cells[value_24].get()
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_26)
                            value_19 = value_27
                        value_28 = value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_28:
                        break
                    try:
                        try:
                            value_29 = local_t2p_l4063_58c8096e68_10
                            value_30 = value_29 + 1.0
                            local_t2p_l4063_58c8096e68_10 = value_30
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
            try:
                local_t2p_l4064_890c9803ea_30 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l4063_58c8096e68_10
                value_33 = local_t2p_l4062_39dff84051_9
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_32 < value_37
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l4062_39dff84051_9
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l4063_58c8096e68_10
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_45 = value_41.cells[value_44].get()
                    value_46 = value_45 == 43.0
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l4062_39dff84051_9
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l4063_58c8096e68_10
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
                        value_54 = value_53 == 45.0
                        value_47 = value_54
                    value_39 = value_47
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l4062_39dff84051_9
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l4063_58c8096e68_10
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
                        value_61 = value_60 == 45.0
                        if value_61:
                            try:
                                value_62 = -(1.0)
                                local_t2p_l4064_890c9803ea_30 = value_62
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
                        value_63 = local_t2p_l4063_58c8096e68_10
                        value_64 = value_63 + 1.0
                        local_t2p_l4063_58c8096e68_10 = value_64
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
                value_65 = local_t2p_l4060_46f81bb8cd_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, value_67)
                local_t2p_l4065_f99ebb45b4_68 = value_68
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4066_0900b02570_69 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l4065_f99ebb45b4_68
                value_72 = value_71 != 0.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l4065_f99ebb45b4_68
                        value_74 = value_73 < 2.0
                        value_75 = value_74
                        if not value_74:
                            value_76 = local_t2p_l4065_f99ebb45b4_68
                            value_77 = value_76 > 36.0
                            value_75 = value_77
                        if value_75:
                            try:
                                if 0.0 == 0.0:
                                    value_78 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_78 = 0.0 / 0.0
                                return value_78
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
                        value_79 = local_t2p_l4065_f99ebb45b4_68
                        value_80 = value_79 != 16.0
                        if value_80:
                            try:
                                local_t2p_l4066_0900b02570_69 = False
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
                    try:
                        local_t2p_l4065_f99ebb45b4_68 = 10.0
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
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l4066_0900b02570_69
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l4063_58c8096e68_10
                    value_84 = value_83 + 1.0
                    value_85 = local_t2p_l4062_39dff84051_9
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = len(value_86.cells)
                    value_88 = int(value_87) & ((1 << 64) - 1)
                    value_89 = float(value_88)
                    value_90 = value_84 < value_89
                    value_82 = value_90
                value_91 = value_82
                if value_82:
                    value_92 = local_t2p_l4062_39dff84051_9
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    _stmt_stack[-1].append(value_93)
                    value_94 = local_t2p_l4063_58c8096e68_10
                    value_95 = value_94
                    if math.isnan(value_95):
                        value_95 = 0
                    elif math.isinf(value_95):
                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                    else:
                        value_95 = int(value_95)
                    value_96 = int(value_95) & ((1 << 64) - 1)
                    if value_96 < 0 or value_96 >= len(value_93.cells):
                        raise PortableFault(1, None)
                    value_97 = value_93.cells[value_96].get()
                    value_98 = value_97 == 48.0
                    value_91 = value_98
                value_99 = value_91
                if value_91:
                    value_100 = local_t2p_l4062_39dff84051_9
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l4063_58c8096e68_10
                    value_103 = value_102 + 1.0
                    value_104 = value_103
                    if math.isnan(value_104):
                        value_104 = 0
                    elif math.isinf(value_104):
                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                    else:
                        value_104 = int(value_104)
                    value_105 = int(value_104) & ((1 << 64) - 1)
                    if value_105 < 0 or value_105 >= len(value_101.cells):
                        raise PortableFault(1, None)
                    value_106 = value_101.cells[value_105].get()
                    value_107 = value_106 == 120.0
                    value_108 = value_107
                    if not value_107:
                        value_109 = local_t2p_l4062_39dff84051_9
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l4063_58c8096e68_10
                        value_112 = value_111 + 1.0
                        value_113 = value_112
                        if math.isnan(value_113):
                            value_113 = 0
                        elif math.isinf(value_113):
                            value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                        else:
                            value_113 = int(value_113)
                        value_114 = int(value_113) & ((1 << 64) - 1)
                        if value_114 < 0 or value_114 >= len(value_110.cells):
                            raise PortableFault(1, None)
                        value_115 = value_110.cells[value_114].get()
                        value_116 = value_115 == 88.0
                        value_108 = value_116
                    value_99 = value_108
                if value_99:
                    try:
                        value_117 = local_t2p_l4063_58c8096e68_10
                        value_118 = value_117 + 2.0
                        local_t2p_l4063_58c8096e68_10 = value_118
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l4065_f99ebb45b4_68 = 16.0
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
                value_119 = local_t2p_l4063_58c8096e68_10
                local_t2p_l4067_3b73f62dc8_119 = value_119
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l4063_58c8096e68_10
                        value_122 = local_t2p_l4062_39dff84051_9
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = len(value_123.cells)
                        value_125 = int(value_124) & ((1 << 64) - 1)
                        value_126 = float(value_125)
                        value_127 = value_121 < value_126
                        value_128 = value_127
                        if value_127:
                            value_129 = local_t2p_l4062_39dff84051_9
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l4063_58c8096e68_10
                            value_132 = value_131
                            if math.isnan(value_132):
                                value_132 = 0
                            elif math.isinf(value_132):
                                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                            else:
                                value_132 = int(value_132)
                            value_133 = int(value_132) & ((1 << 64) - 1)
                            if value_133 < 0 or value_133 >= len(value_130.cells):
                                raise PortableFault(1, None)
                            value_134 = value_130.cells[value_133].get()
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l4065_f99ebb45b4_68
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_135, value_137)
                            value_139 = value_138 >= 0.0
                            value_128 = value_139
                        value_140 = value_128
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_140:
                        break
                    try:
                        try:
                            value_141 = local_t2p_l4063_58c8096e68_10
                            value_142 = value_141 + 1.0
                            local_t2p_l4063_58c8096e68_10 = value_142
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
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l4063_58c8096e68_10
                value_144 = local_t2p_l4067_3b73f62dc8_119
                value_145 = value_143 == value_144
                if value_145:
                    try:
                        if 0.0 == 0.0:
                            value_146 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_146 = 0.0 / 0.0
                        return value_146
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
                value_147 = local_t2p_l4065_f99ebb45b4_68
                value_148 = value_147 == 10.0
                if value_148:
                    value_150 = local_t2p_l4062_39dff84051_9
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150.get()
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l4067_3b73f62dc8_119
                    value_153 = value_152
                    if math.isnan(value_153):
                        value_153 = 0
                    elif math.isinf(value_153):
                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                    else:
                        value_153 = int(value_153)
                    value_154 = int(value_153) & ((1 << 64) - 1)
                    value_155 = local_t2p_l4063_58c8096e68_10
                    value_156 = value_155
                    if math.isnan(value_156):
                        value_156 = 0
                    elif math.isinf(value_156):
                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                    else:
                        value_156 = int(value_156)
                    value_157 = int(value_156) & ((1 << 64) - 1)
                    if value_154 < 0 or value_157 < value_154 or value_157 > len(value_151.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_158 = _roots.keep(bytearray())
                    for value_159 in range(value_154, value_157):
                        value_160 = _roots.keep(value_151.cells[value_159].get())
                        if not (0 <= value_160 <= 65535) or int(value_160) != value_160:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_161 = int(value_160)
                        value_158.append(value_161 & 255)
                        value_158.append(value_161 >> 8)
                    try:
                        value_162 = value_158.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    if not _t2p_decimal_literal(value_162):
                        raise PortableFault(1, "t2p: internal: not a decimal literal")
                    value_163 = float(value_162)
                    value_149 = value_163
                else:
                    value_164 = local_t2p_l4062_39dff84051_9
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l4067_3b73f62dc8_119
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l4063_58c8096e68_10
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l4065_f99ebb45b4_68
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, value_165, value_167, value_169, value_171)
                    value_149 = value_172
                local_t2p_l4068_ea3e576ffe_172 = value_149
            except (_Return, _Thrown) as _stmt_error:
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
                value_174 = local_t2p_l4064_890c9803ea_30
                value_175 = local_t2p_l4068_ea3e576ffe_172
                value_176 = value_174 * value_175
                return value_176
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

_linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a = False
def fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, local_t2p_l4074_2aca6689d0_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_floorNumber_378495____427df9161a"
    global _linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_floorNumber_378495____427df9161a = True
    with state._heap.frame(state, (local_t2p_l4074_2aca6689d0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4074_2aca6689d0_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_3)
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

_linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c = False
def fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c(state, local_t2p_l4092_187b056738_0, local_t2p_l4093_716d0c82fd_1):
    "Generated function: fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c"
    global _linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c = True
    with state._heap.frame(state, (local_t2p_l4092_187b056738_0, local_t2p_l4093_716d0c82fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4093_716d0c82fd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_4, value_5)
                local_t2p_l4094_fe32f84f97_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4094_fe32f84f97_6
                value_9 = value_8 > 0.0
                if value_9:
                    try:
                        value_10 = 1.0
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = local_t2p_l4094_fe32f84f97_6
                value_13 = value_12 < 0.0
                if value_13:
                    try:
                        value_14 = -(1.0)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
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
            try:
                value_17 = local_t2p_l4094_fe32f84f97_6
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96 = False
def fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, local_t2p_l4117_3188006b9f_0):
    "Generated function: fn_t2p_rt_core_ts_precise_382142____85d8747b96"
    global _linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_precise_382142____85d8747b96 = True
    with state._heap.frame(state, (local_t2p_l4117_3188006b9f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l4117_3188006b9f_0.get()
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_382091____516e031c32(value_2, 0.0)
                        local_t2p_l4118_82e8a6ae5a_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l4118_82e8a6ae5a_3)
                    value_6 = value_5
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e = False
def fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e(state, local_t2p_l4232_cbca53041f_0, local_t2p_l4233_c7cb9f66cb_1):
    "Generated function: fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e"
    global _linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseIntCall_392532____5adafd2d0e = True
    with state._heap.frame(state, (local_t2p_l4232_cbca53041f_0, local_t2p_l4233_c7cb9f66cb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4233_c7cb9f66cb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4233_c7cb9f66cb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_core_ts_jsParseInt_377066____129f4577d3(state, value_9, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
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

_linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2 = False
def fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2(state, local_t2p_l4239_e758695e12_0, local_t2p_l4240_45ee4ab1a3_1):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2"
    global _linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_isFiniteCall_392987____91155825a2 = True
    with state._heap.frame(state, (local_t2p_l4239_e758695e12_0, local_t2p_l4240_45ee4ab1a3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4240_45ee4ab1a3_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_7)
                local_t2p_l4241_2567d66000_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4241_2567d66000_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554 = False
def fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408919____3b9b4ce554 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toFixed")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toFixed")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_numberToFixed_390378____1d113d1053), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809 = False
def fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Boolean.prototype")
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

_linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1 = False
def fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1(state, local_t2p_l4336_ea826434d8_0, local_t2p_l4337_9eb41f09ce_1):
    "Generated function: fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1"
    global _linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayAt_409464____ea807516f1 = True
    with state._heap.frame(state, (local_t2p_l4336_ea826434d8_0, local_t2p_l4337_9eb41f09ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4336_ea826434d8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4338_d51f62dc48_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4338_d51f62dc48_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l4338_d51f62dc48_6.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 != 4
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4338_d51f62dc48_6.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_boxedPrimitive_363202____c8644fe4b1(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4338_d51f62dc48_6.value = _storage._store_722c8d56560652(local_t2p_l4338_d51f62dc48_6.value, value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l4338_d51f62dc48_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("length")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_24)
                local_t2p_l4339_a76bcf148f_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l4339_a76bcf148f_25
                value_28 = value_27 < 0.0
                if value_28:
                    try:
                        local_t2p_l4339_a76bcf148f_25 = 0.0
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
                value_29 = local_t2p_l4339_a76bcf148f_25
                value_30 = value_29 > 9007199254740991.0
                if value_30:
                    try:
                        local_t2p_l4339_a76bcf148f_25 = 9007199254740991.0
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
                value_31 = local_t2p_l4337_9eb41f09ce_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_35)
                local_t2p_l4340_f1f0a701ad_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l4340_f1f0a701ad_36
                value_39 = value_38 < 0.0
                if value_39:
                    value_41 = local_t2p_l4339_a76bcf148f_25
                    value_42 = local_t2p_l4340_f1f0a701ad_36
                    value_43 = value_41 + value_42
                    value_40 = value_43
                else:
                    value_44 = local_t2p_l4340_f1f0a701ad_36
                    value_40 = value_44
                local_t2p_l4341_10865d4261_44 = value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l4341_10865d4261_44
                value_47 = value_46 < 0.0
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l4341_10865d4261_44
                    value_50 = local_t2p_l4339_a76bcf148f_25
                    value_51 = value_49 >= value_50
                    value_48 = value_51
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_52)
                        state._heap.poll()
                        _roots.operands[0].append(value_52)
                        return value_52
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l4338_d51f62dc48_6.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l4341_10865d4261_44
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_55, value_57)
                _stmt_stack[-1].append(value_58)
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f(state, local_t2p_l4346_a752d5c676_0, local_t2p_l4347_62edc0081d_1, local_t2p_l4348_f56d93a151_2, local_t2p_l4349_47820b002c_3):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f"
    with state._heap.frame(state, (local_t2p_l4346_a752d5c676_0, local_t2p_l4347_62edc0081d_1, local_t2p_l4348_f56d93a151_2, local_t2p_l4349_47820b002c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4346_a752d5c676_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4347_62edc0081d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4348_f56d93a151_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4349_47820b002c_3.get()
                _stmt_stack[-1].append(value_10)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_11 = value_5.invoke(value_7, value_9, value_10)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2 = False
def fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2(state):
    "Generated function: fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2"
    global _linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_activeErrorFactory_3788___534618f2a2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1 = False
def fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1(state):
    "Generated function: fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1"
    global _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_syntaxErrorClassCache_147_ebd8d9bfb1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07 = False
def fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07(state):
    "Generated function: fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07"
    global _linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClassCache_14906___ini_bc6f6e9f07 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_nativeAllocators_83630____a0f1f33e64(state):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocators_83630____a0f1f33e64"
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

_linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3 = False
def fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3(state):
    "Generated function: fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3"
    global _linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_absentStack_106089___init_2f29015dc3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l71364_e7c1e2280f_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l71364_e7c1e2280f_3)
                            value_6 = value_5
                        value_7 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(False, value_1, value_2, value_6))
                        local_t2p_l71365_afdcb6e963_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l71365_afdcb6e963_7)
                    value_10 = value_9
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_casedRanges_189385___init_5173c48d1a(state):
    "Generated function: fn_t2p_rt_core_ts_casedRanges_189385___init_5173c48d1a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71373_40dde56e67_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71373_40dde56e67_1)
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

def fn_t2p_rt_core_ts_joiningArrays_198200___in_906370a133(state):
    "Generated function: fn_t2p_rt_core_ts_joiningArrays_198200___in_906370a133"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71375_c30c6bd3fe_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71375_c30c6bd3fe_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31 = False
def fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3(state)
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

_linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5 = False
def fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5(state):
    "Generated function: fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5"
    global _linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakMapClassCache_290971__c4ab40f3e5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_t2p_top_409112_done___ini_2fc1b179b0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409112_done___ini_2fc1b179b0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_409112____26ae2fe809(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fe26ba132 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fe26ba132(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fe26ba132"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fe26ba132, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fe26ba132:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fe26ba132 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97324ca949 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97324ca949(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97324ca949"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97324ca949, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97324ca949:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97324ca949 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e1b9c7181e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e1b9c7181e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e1b9c7181e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e1b9c7181e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e1b9c7181e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e1b9c7181e = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c503de59e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c503de59e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c503de59e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c503de59e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c503de59e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c503de59e = True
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e0099d8c8c(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e0099d8c8c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_nativeAllocators_83630____a0f1f33e64(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_73e5bf8bbd = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_73e5bf8bbd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_73e5bf8bbd"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_73e5bf8bbd, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_73e5bf8bbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_73e5bf8bbd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272612_done___ini_c16401bb13(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ed38811da4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ed38811da4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ed38811da4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ed38811da4, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ed38811da4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ed38811da4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_273119_done___ini_9448a5ac0a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_15272a51f6 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_15272a51f6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_15272a51f6"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_15272a51f6, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_15272a51f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_15272a51f6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee2361038e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee2361038e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee2361038e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee2361038e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee2361038e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ee2361038e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275422_done___ini_b8e065ee47(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b0fd6a713f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b0fd6a713f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b0fd6a713f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b0fd6a713f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b0fd6a713f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b0fd6a713f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIteratorPrototype_27_1c35b7ab0f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c0eba7f2f1 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c0eba7f2f1(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c0eba7f2f1"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c0eba7f2f1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c0eba7f2f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c0eba7f2f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_realmJobCursor_404596___i_e9a6de5430(state)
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
